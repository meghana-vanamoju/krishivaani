"""Inference runtime for the official Vachik Spanda Telugu ONNX model.

The `vachik` Python package advertised in the model cards is not published on
PyPI at the time of this build. This runtime drives the published ONNX graphs
directly with ONNX Runtime, following the public PiVo streaming architecture
(the architecture Vachik Spanda is based on). No other TTS engine is used.
"""
from __future__ import annotations

import json
import math
import os
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import onnxruntime as ort

from .. import config
from .phonemizer import phonemize


@dataclass(frozen=True)
class Speech:
    pcm: np.ndarray
    sample_rate: int
    duration_s: float
    peaks: list[float]
    frames: int
    generation_s: float
    model_id: str
    voice: str


class ModelUnavailableError(RuntimeError):
    pass


class AudioValidationError(RuntimeError):
    pass


class VachikRuntime:
    """Loads the four official ONNX graphs once and reuses them."""

    def __init__(self) -> None:
        self._sessions: dict[str, ort.InferenceSession] = {}
        self._config: dict[str, Any] = {}
        self._lock = threading.Lock()
        self._loaded_at: float | None = None
        self._load_s: float | None = None

    @property
    def ready(self) -> bool:
        return bool(self._sessions)

    @property
    def loaded_at(self) -> float | None:
        return self._loaded_at

    @property
    def load_seconds(self) -> float | None:
        return self._load_s

    @property
    def sample_rate(self) -> int:
        return int(self._config.get("sample_rate", 16000))

    @property
    def voice_name(self) -> str:
        voices = self._config.get("voices") or [config.VOICE]
        return str(voices[0])

    def ensure_loaded(self) -> None:
        if self.ready:
            return
        with self._lock:
            if self.ready:
                return
            started = time.perf_counter()
            self._download_model()
            model_dir = config.MODEL_DIR
            with (model_dir / "config.json").open(encoding="utf-8") as handle:
                self._config = json.load(handle)
            if self._config.get("model_type") != "vachik-spanda":
                raise ModelUnavailableError(
                    f"Unexpected model_type: {self._config.get('model_type')}"
                )
            options = ort.SessionOptions()
            options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
            options.intra_op_num_threads = max(1, min(4, os.cpu_count() or 1))
            options.inter_op_num_threads = 1
            for name in ("encoder", "decoder", "conditioning", "vocoder_step"):
                self._sessions[name] = ort.InferenceSession(
                    str(model_dir / f"{name}.onnx"),
                    sess_options=options,
                    providers=["CPUExecutionProvider"],
                )
            self._loaded_at = time.time()
            self._load_s = round(time.perf_counter() - started, 3)

    def _download_model(self) -> None:
        config.MODEL_DIR.mkdir(parents=True, exist_ok=True)
        missing = [f for f in config.MODEL_FILES if not (config.MODEL_DIR / f).exists()]
        if not missing:
            return
        try:
            from huggingface_hub import hf_hub_download
        except ImportError as exc:  # pragma: no cover - dependency is in requirements
            raise ModelUnavailableError(
                "huggingface_hub is required to download the official Vachik model."
            ) from exc
        for filename in missing:
            hf_hub_download(
                repo_id=config.MODEL_ID,
                filename=filename,
                local_dir=str(config.MODEL_DIR),
            )

    def describe(self) -> dict[str, Any]:
        arch = self._config.get("architecture", {})
        return {
            "id": config.MODEL_ID,
            "url": config.MODEL_URL,
            "family": "Vachik Spanda",
            "type": self._config.get("model_type"),
            "language": self._config.get("language"),
            "voices": self._config.get("voices", []),
            "sample_rate": self.sample_rate,
            "parameters": "5.27M",
            "license": "CC-BY-4.0",
            "int8": bool(self._config.get("int8")),
            "width": arch.get("width"),
            "attention_window": arch.get("attention_window"),
            "loaded": self.ready,
            "loaded_at": self._loaded_at,
            "load_seconds": self._load_s,
        }

    @staticmethod
    def _durations(log_durations: np.ndarray, tokens: np.ndarray, cfg: dict) -> np.ndarray:
        maximum = cfg["max_token_frames"]
        pause_floor = int(cfg.get("pause_floor", 5))
        max_log = math.log1p(maximum)
        durations = np.zeros(len(tokens), dtype=np.int64)
        for i, (raw, token) in enumerate(zip(log_durations, tokens)):
            value = float(np.clip(raw, 0.0, max_log))
            frames = int(round(math.expm1(value) / config.SPEED))
            frames = max(0, min(maximum, frames))
            if 1 <= int(token) <= 7:  # punctuation / word boundary
                frames = max(frames, pause_floor)
            if int(token) <= 2:  # bos / eos are not spoken
                frames = 0
            elif int(token) >= 8:
                frames = max(frames, 1)
            durations[i] = frames
        return durations

    @staticmethod
    def _phase_features(durations: np.ndarray, maximum: int) -> np.ndarray:
        total = int(durations.sum())
        starts = np.zeros(total, dtype=np.int32)
        counts = np.zeros(total, dtype=np.int32)
        index = 0
        for token_index, duration in enumerate(durations):
            for offset in range(int(duration)):
                starts[index] = index - offset
                counts[index] = duration
                index += 1
        if total == 0:
            return np.zeros((0, 4), dtype=np.float32)
        fraction = (np.arange(total) - starts + 0.5) / np.maximum(counts, 1)
        return np.stack(
            (
                2.0 * fraction - 1.0,
                np.sin(np.pi * fraction),
                np.cos(np.pi * fraction),
                np.log1p(counts) / math.log1p(maximum),
            ),
            axis=1,
        ).astype(np.float32)

    @staticmethod
    def _periods(features: np.ndarray) -> np.ndarray:
        log_pitch = np.clip(features[:, :, 18], -10.0, 10.0)
        period = 256.0 / np.power(2.0, log_pitch + 1.5)
        return np.clip(np.round(period), 32, 255).astype(np.int64)

    @staticmethod
    def _deemphasis(samples: np.ndarray, previous: float) -> tuple[np.ndarray, float]:
        out = np.empty_like(samples)
        state = previous
        for i, sample in enumerate(samples):
            state = float(sample) + config.DEEMPHASIS_COEF * state
            out[i] = state
        return out, state

    @staticmethod
    def _peaks(pcm: np.ndarray, buckets: int = 96) -> list[float]:
        if len(pcm) == 0:
            return []
        chunks = np.array_split(np.abs(pcm), min(buckets, len(pcm)))
        values = [float(np.sqrt(np.mean(np.square(chunk)))) for chunk in chunks]
        peak = max(values) or 1.0
        return [round(min(1.0, value / peak), 4) for value in values]

    def synthesize(self, text: str) -> Speech:
        self.ensure_loaded()
        with self._lock:
            started = time.perf_counter()
            arch = self._config["architecture"]
            sample_rate = self.sample_rate
            tokens = np.array(
                [phonemize(text, str(config.MODEL_DIR / "tokenizer.json"))],
                dtype=np.int64,
            )
            enc, log_durations = self._sessions["encoder"].run(
                None,
                {
                    "tokens": tokens,
                    "voice": np.array([config.VOICE_ID], dtype=np.int64),
                    "lengths": np.array([tokens.shape[1]], dtype=np.int64),
                },
            )
            durations = self._durations(log_durations[0], tokens[0], arch)
            frames = int(durations.sum())
            if frames == 0:
                raise AudioValidationError("The model produced no speech frames.")
            if frames > arch["max_utterance_frames"]:
                raise AudioValidationError(
                    f"Clue is too long ({frames} frames; limit {arch['max_utterance_frames']})."
                )

            width = int(arch["width"])
            expanded = np.zeros((1, frames, width + 4), dtype=np.float32)
            cursor = 0
            for i, duration in enumerate(durations):
                if duration:
                    expanded[0, cursor:cursor + duration, :width] = enc[0, i]
                    cursor += duration
            expanded[0, :, width:] = self._phase_features(
                durations, int(arch["max_token_frames"])
            )

            heads = int(arch["kv_heads"])
            head_dim = width // int(arch["heads"])
            layers = int(arch["decoder_layers"])
            empty = np.zeros((1, heads, 0, head_dim), dtype=np.float32)
            cache = {
                f"{kind}{layer}": empty
                for layer in range(layers)
                for kind in ("key", "value")
            }
            features = np.zeros((frames, int(arch["feature_dim"])), dtype=np.float32)
            chunk = 16
            for position in range(0, frames, chunk):
                size = min(chunk, frames - position)
                outputs = self._sessions["decoder"].run(
                    None,
                    {
                        "expanded": expanded[:, position:position + size],
                        "position": np.array(position, dtype=np.int64),
                        **cache,
                    },
                )
                features[position:position + size] = outputs[0][0]
                cache = {
                    f"{kind}{layer}": outputs[1 + 2 * layer + kind_index]
                    for layer in range(layers)
                    for kind_index, kind in enumerate(("key", "value"))
                }

            state = {
                name: np.zeros((1, size), dtype=np.float32)
                for name, size in (
                    ("memory", 256),
                    ("gru1", 160),
                    ("gru2", 128),
                    ("gru3", 128),
                    ("frame_state", 164),
                )
            }
            pcm = np.zeros(frames * 160, dtype=np.float32)
            de_state = 0.0
            for frame_index in range(frames):
                context = np.stack(
                    (
                        features[max(0, frame_index - 1)],
                        features[frame_index],
                        features[min(frames - 1, frame_index + 1)],
                    )
                )[None].astype(np.float32)
                periods = self._periods(context)
                conditioning = self._sessions["conditioning"].run(
                    None, {"features": context, "periods": periods}
                )[0]
                subframes = []
                for sub in range(4):
                    result = self._sessions["vocoder_step"].run(
                        None,
                        {
                            "conditioning": conditioning[
                                :, 0, sub * 80:(sub + 1) * 80
                            ],
                            "period": periods[:, 1],
                            **state,
                        },
                    )
                    state = dict(
                        zip(
                            ("memory", "gru1", "gru2", "gru3", "frame_state"),
                            result[1:],
                        )
                    )
                    subframes.append(result[0][0])
                output, de_state = self._deemphasis(np.concatenate(subframes), de_state)
                pcm[frame_index * 160:(frame_index + 1) * 160] = output

            peak = float(np.max(np.abs(pcm))) if len(pcm) else 0.0
            rms = float(np.sqrt(np.mean(np.square(pcm)))) if len(pcm) else 0.0
            if not np.isfinite(pcm).all() or peak < 1e-4 or rms < 1e-5:
                raise AudioValidationError("Generated audio is silent or invalid.")
            if peak > 20.0:
                raise AudioValidationError("Generated audio has an invalid amplitude.")

            elapsed = time.perf_counter() - started
            return Speech(
                pcm=pcm,
                sample_rate=sample_rate,
                duration_s=round(len(pcm) / sample_rate, 3),
                peaks=self._peaks(pcm),
                frames=frames,
                generation_s=round(elapsed, 3),
                model_id=config.MODEL_ID,
                voice=self.voice_name,
            )


runtime = VachikRuntime()
