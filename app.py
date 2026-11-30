import gradio as gr
from krishivaani.services.tts_service import get_service, VOICES
from krishivaani.templates.advisories import list_categories, list_languages, get_advisories
import numpy as np, soundfile as sf, tempfile, os

service = get_service()

def synthesize(text, language, voice, category):
    if not text or not text.strip():
        return None, "Please enter text."
    if len(text) > 5000:
        return None, "Text too long."
    if voice not in VOICES.get(language, []):
        return None, "Invalid voice for language."
    try:
        audio, sr = service.synthesize(text, voice)
        path = tempfile.mktemp(suffix=".wav")
        sf.write(path, audio, sr)
        return path, "Generated successfully."
    except Exception as e:
        return None, f"Error: {e}"

with gr.Blocks(title="KrishiVaani") as demo:
    gr.Markdown("# KrishiVaani — Multilingual Agricultural Voice Assistant")
    text = gr.Textbox(label="Text", lines=4)
    language = gr.Dropdown(list_languages(), value="Telugu", label="Language")
    voice = gr.Dropdown(VOICES["Telugu"], value=VOICES["Telugu"][0], label="Voice")
    category = gr.Dropdown(list_categories(), value="Irrigation", label="Category")
    btn = gr.Button("Generate Speech")
    audio = gr.Audio(label="Audio", type="filepath")
    status = gr.Textbox(label="Status")
    btn.click(synthesize, [text, language, voice, category], [audio, status])

if __name__ == "__main__":
    demo.launch()
