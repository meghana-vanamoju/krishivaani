"""Configuration for Vachik Voice Quest.

Only the official Vachik models published by VISWAM.AI are used. The selected
model is the Telugu Spanda call-centre voice: small int8 ONNX graphs that run
on a CPU without PyTorch.
"""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BACKEND_DIR = ROOT / "backend"
FRONTEND_DIST = ROOT / "frontend" / "dist"

MODEL_ID = os.getenv(
    "VACHIK_MODEL_ID", "viswamaicoe/vachik-spanda-telugu-callcentre-5M"
)
COLLECTION_URL = "https://huggingface.co/collections/viswamaicoe/vachik-tts"
MODEL_URL = f"https://huggingface.co/{MODEL_ID}"
MODEL_FILES = (
    "config.json",
    "tokenizer.json",
    "encoder.onnx",
    "decoder.onnx",
    "conditioning.onnx",
    "vocoder_step.onnx",
)

MODEL_DIR = Path(os.getenv("VACHIK_MODEL_DIR", BACKEND_DIR / ".cache" / "model"))
AUDIO_CACHE_DIR = Path(
    os.getenv("VACHIK_AUDIO_CACHE", BACKEND_DIR / ".cache" / "audio")
)

VOICE = os.getenv("VACHIK_VOICE", "synth_te_ccF")
VOICE_ID = 0
SPEED = float(os.getenv("VACHIK_SPEED", "1.0"))
DEEMPHASIS_COEF = float(os.getenv("VACHIK_DEEMPHASIS", "0.85"))
MAX_TEXT_CHARS = 500
MAX_INFERENCE_SECONDS = 60.0

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "VACHIK_CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173",
    ).split(",")
    if origin.strip()
]

MISSION_SECONDS = int(os.getenv("VACHIK_MISSION_SECONDS", "600"))
MAX_LIVES = 3
CORRECT_POINTS = 100
WRONG_PENALTY = 40
HINT_PENALTY = 25
COMPLETION_BONUS_PER_10S = 5
DUPLICATE_WINDOW_S = 1.5
