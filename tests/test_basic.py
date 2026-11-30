from krishivaani.templates.advisories import list_languages, list_categories
from krishivaani.services.tts_service import VOICES

def test_languages():
    langs = list_languages()
    assert len(langs) == 8

def test_voices_coverage():
    for l in list_languages():
        assert l in VOICES

def test_categories():
    assert len(list_categories()) == 6
