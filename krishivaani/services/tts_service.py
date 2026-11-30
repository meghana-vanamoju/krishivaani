"""Modular Vachik TTS service wrapper."""
import os
from typing import Optional, Tuple

MODEL_ID = "viswamaicoe/vachik-bhava-indic-82M"
SAMPLE_RATE = 24000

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

class VachikTTSService:
    def __init__(self):
        self._tts = None
        self._loaded = False
        self._available = None

    def is_available(self) -> bool:
        if self._available is not None:
            return self._available
        try:
            import vachik  # noqa
            self._available = True
        except Exception:
            self._available = False
        return self._available

    def load(self):
        if self._loaded:
            return self._tts
        if not self.is_available():
            raise TTSUnavailableError("vachik runtime not installed")
        import vachik
        self._tts = vachik.from_pretrained(MODEL_ID)
        self._loaded = True
        return self._tts

    def synthesize(self, text: str, voice: str) -> Tuple:
        tts = self.load()
        audio = tts(text, voice=voice)
        return audio, SAMPLE_RATE

_service = VachikTTSService()

def get_service():
    return _service
