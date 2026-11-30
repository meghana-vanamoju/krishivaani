from templates.advisories import list_languages, list_categories
from services.tts_service import VOICES

def test_languages():
    langs = list_languages()
    assert len(langs) == 8

def test_voices_coverage():
    for l in list_languages():
        assert l in VOICES

def test_categories():
    assert list_categories() == [
        "Irrigation",
        "Crop Care",
        "Weather Precautions",
        "Soil Health",
        "Pest Awareness",
        "Harvesting",
    ]
