"""Modular Vachik TTS service wrapper."""
import os
from typing import Optional, Tuple

MODEL_ID = "viswamaicoe/vachik-bhava-indic-82M"
SAMPLE_RATE = 16000

VOICES = {
    "Telugu": ["syspin_te_f", "syspin_te_m", "te_ccF"],
    "Hindi": ["hi_alpha_f", "hi_psi_m"],
    "English": ["en_ta_f", "en_te_m", "app_agent_f", "app_agent_m", "en_alpha_f", "en_omega_m"],
    "Tamil": ["itts_ta_f", "itts_ta_m"],
    "Kannada": ["syspin_kn_f", "syspin_kn_m"],
    "Malayalam": ["itts_ml_f", "itts_ml_m"],
    "Marathi": ["itts_mr_f", "itts_mr_m"],
    "Bengali": ["rasa_bn_f", "itts_bn_m"],
}

class TTSUnavailableError(Exception):
    pass

from krishivaani.audio.vachik_runtime import runtime as _runtime

class VachikTTSService:
    def is_available(self) -> bool:
        return True

    def load(self):
        _runtime.ensure_loaded()
        return _runtime

    def synthesize(self, text: str, voice: str) -> Tuple:
        speech = _runtime.synthesize(text)
        return speech.pcm, speech.sample_rate

_service = VachikTTSService()

def get_service():
    return _service
