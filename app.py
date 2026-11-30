import gradio as gr
import soundfile as sf
import tempfile
from services.tts_service import get_service

service = get_service()

TEMPLATES = {
 "Irrigation": "పంటలకు ఉదయం లేదా సాయంత్రం నీరు అందించడం మంచిది.",
 "Crop Care": "పంటలు ఆరోగ్యంగా ఉండాలంటే సరైన ఎరువులు వాడండి.",
 "Weather Precautions": "వర్షం ముందు పంటలను రక్షించండి.",
 "Soil Health": "మట్టి పరీక్ష చేయించి సరైన ఎరువులు వాడండి.",
 "Pest Awareness": "కీటకాలు కనిపిస్తే సేంద్రియ పరిష్కారాలు వాడండి.",
 "Harvesting": "పంట పక్వానికి వచ్చినప్పుడు సకాలంలో కోయండి.",
}

def synthesize(text):
    if not text or not text.strip():
        return None, "Please enter Telugu text.", ""
    try:
        audio, sr = service.synthesize(text, "synth_te_ccF")
        path = tempfile.mktemp(suffix=".wav")
        sf.write(path, audio, sr)
        return path, "Success", f"Generated {len(audio)/sr:.2f}s audio"
    except Exception as e:
        return None, f"Error: {e}", ""

with gr.Blocks(title="KrishiVaani") as demo:
    gr.Markdown("# KrishiVaani — కృషివాణి")
    gr.Markdown("Agricultural knowledge, spoken in your language.")
    with gr.Row():
        with gr.Column():
            text = gr.Textbox(label="Telugu Advisory", lines=6)
            count = gr.Markdown("0 characters")
            with gr.Row():
                for k,v in TEMPLATES.items():
                    gr.Button(k).click(lambda t=v: t, outputs=text)
            clear = gr.Button("Clear")
            gen = gr.Button("Generate Speech", variant="primary")
        with gr.Column():
            audio = gr.Audio(label="Generated Audio", type="filepath")
            status = gr.Textbox(label="Status")
            info = gr.Textbox(label="Info")
    text.change(lambda t: f"{len(t)} characters", text, count)
    clear.click(lambda: "", outputs=text)
    gen.click(synthesize, text, [audio, status, info])

if __name__ == "__main__":
    demo.launch()