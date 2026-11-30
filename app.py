from __future__ import annotations

from base64 import b64encode
import html
import tempfile
import time
from pathlib import Path

import gradio as gr
import numpy as np
import soundfile as sf

import config
from audio.vachik_runtime import runtime
from services.tts_service import get_service

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
CSS = (ASSETS / "krishivaani.css").read_text(encoding="utf-8")
LEAF_MARK = "data:image/svg+xml;base64," + b64encode(
    (ASSETS / "leaf-mark.svg").read_bytes()
).decode("ascii")
FIELD_ILLUSTRATION = "data:image/svg+xml;base64," + b64encode(
    (ASSETS / "field-illustration.svg").read_bytes()
).decode("ascii")
service = get_service()

TEMPLATES = {
    "Irrigation": {
        "icon": "💧",
        "subtitle": "నీటి నిర్వహణ",
        "text": "పంటకు తగినంత నీరు అందించండి. మట్టి తేమను తనిఖీ చేయండి.",
    },
    "Crop Care": {
        "icon": "🌱",
        "subtitle": "పంట సంరక్షణ",
        "text": "పంటను క్రమం తప్పకుండా పరిశీలించండి. అవసరమైనప్పుడు సమతుల్య ఎరువులు వాడండి.",
    },
    "Weather Precautions": {
        "icon": "🌦️",
        "subtitle": "వాతావరణ జాగ్రత్తలు",
        "text": "వాతావరణ సూచనలను గమనించండి. భారీ వర్షం లేదా గాలుల ముందు పంటను రక్షించండి.",
    },
    "Soil Health": {
        "icon": "🪴",
        "subtitle": "నేల ఆరోగ్యం",
        "text": "నేల పరీక్ష చేయించి, పంటకు సరిపోయే ఎరువులను సిఫారసు మేరకు వాడండి.",
    },
    "Pest Awareness": {
        "icon": "🐞",
        "subtitle": "చీడపీడల గుర్తింపు",
        "text": "ఆకులపై చీడపీడల లక్షణాలు కనిపిస్తే గుర్తించి, తగిన నియంత్రణ చర్యలు తీసుకోండి.",
    },
    "Harvesting": {
        "icon": "🌾",
        "subtitle": "పంట కోత",
        "text": "పంట పూర్తిగా పక్వానికి వచ్చినప్పుడు కోయండి. కోసిన ధాన్యాన్ని పొడిగా నిల్వ చేయండి.",
    },
}


def character_count(text: str | None) -> str:
    return f"{len(text or '')} / {config.MAX_TEXT_CHARS} characters"


def status_card(kind: str, title: str, detail: str) -> str:
    return (
        f'<div class="result-status {kind}"><span class="status-dot"></span>'
        f"<div><strong>{html.escape(title)}</strong>"
        f"<p>{html.escape(detail)}</p></div></div>"
    )


def model_status_markup(label: str, ready: bool) -> str:
    state_class = "is-ready" if ready else "is-idle"
    return (
        f'<span class="model-pill {state_class}"><span class="model-pulse"></span>'
        f"{html.escape(label)}</span>"
    )


def waveform_markup(samples: np.ndarray) -> str:
    buckets = np.array_split(np.abs(samples), min(56, len(samples)))
    levels = [float(np.sqrt(np.mean(np.square(bucket)))) for bucket in buckets]
    peak = max(levels, default=1.0) or 1.0
    bars = "".join(
        f'<span style="--level:{max(0.12, level / peak):.3f}"></span>'
        for level in levels
    )
    return f'<div class="kv-waveform" role="img" aria-label="Generated audio waveform">{bars}</div>'


def empty_waveform() -> str:
    return (
        '<div class="waveform-empty" aria-hidden="true">'
        + "".join(
            f'<span style="height:{18 + (index * 17 % 36)}px"></span>'
            for index in range(56)
        )
        + "</div>"
    )


def synthesize(text: str | None):
    cleaned = (text or "").strip()
    if not cleaned:
        yield (
            None,
            empty_waveform(),
            status_card("error", "Add your Telugu advisory", "Enter text before generating speech."),
            "Your audio details will appear here.",
            gr.update(value=None, visible=False),
            model_status_markup(
                "Vachik model ready" if runtime.ready else "Vachik not loaded",
                runtime.ready,
            ),
        )
        return

    started = time.perf_counter()
    yield (
        None,
        empty_waveform(),
        status_card("loading", "Preparing your voice", "Loading the Vachik Telugu model and generating speech."),
        "Speech generation is in progress…",
        gr.update(value=None, visible=False),
        model_status_markup(
            "Vachik model ready" if runtime.ready else "Loading Vachik model",
            runtime.ready,
        ),
    )
    try:
        samples, sample_rate = service.synthesize(cleaned, config.VOICE)
        with tempfile.NamedTemporaryFile(
            prefix="krishivaani-", suffix=".wav", delete=False
        ) as audio_file:
            audio_path = audio_file.name
        sf.write(audio_path, samples, sample_rate, format="WAV")

        elapsed = time.perf_counter() - started
        duration = len(samples) / sample_rate
        details = (
            f"{duration:.1f} sec audio &nbsp;·&nbsp; {sample_rate / 1000:g} kHz WAV"
            f"&nbsp;·&nbsp; Generated in {elapsed:.1f} sec"
        )
        yield (
            audio_path,
            waveform_markup(samples),
            status_card("success", "Your speech is ready", "Generated with Vachik Spanda Telugu."),
            details,
            gr.update(value=audio_path, visible=True),
            model_status_markup("Vachik model ready", runtime.ready),
        )
    except Exception as error:
        yield (
            None,
            empty_waveform(),
            status_card("error", "Speech generation failed", str(error)),
            "Please check the message above and try again.",
            gr.update(value=None, visible=False),
            model_status_markup(
                "Vachik model ready" if runtime.ready else "Model unavailable",
                runtime.ready,
            ),
        )


def populate_template(category: str) -> tuple[str, str]:
    text = TEMPLATES[category]["text"]
    return text, character_count(text)


with gr.Blocks(title="KrishiVaani — కృషివాణి") as demo:
    with gr.Row(elem_classes=["site-header"]):
        gr.HTML(
            f"""
          <a class="brand" href="#" aria-label="KrishiVaani home">
            <span class="brand-mark" aria-hidden="true">
              <img src="{LEAF_MARK}" alt="" />
            </span>
            <span class="brand-copy"><strong>KrishiVaani</strong><span>కృషివాణి</span></span>
          </a>
            """,
            elem_classes=["brand-wrap"],
        )
        model_status = gr.HTML(
            model_status_markup(
                "Vachik model ready" if runtime.ready else "Vachik not loaded",
                runtime.ready,
            ),
            elem_classes=["model-status"],
        )
        theme_toggle = gr.Button(
            "◐  Dark mode", elem_id="theme-toggle", elem_classes=["theme-toggle"], size="sm"
        )
    theme_toggle.click(
        fn=None,
        inputs=[],
        outputs=[],
        js="""() => {
          const root = document.documentElement;
          const dark = root.classList.toggle('kv-dark');
          const button = document.querySelector('#theme-toggle button') ||
                         document.getElementById('theme-toggle');
          if (button) button.innerText = dark ? '☼  Light mode' : '◐  Dark mode';
        }""",
    )

    with gr.Column(elem_classes=["page-shell"]):
        gr.HTML(
            f"""
            <section class="hero">
              <div class="hero-copy">
                <span class="eyebrow"><span></span> VOICE FOR EVERY FIELD</span>
                <h1>Agricultural knowledge,<br><em>spoken in your language.</em></h1>
                <p>Turn practical farming advice into clear, natural Telugu speech.
                   Made for the people who grow our food.</p>
              </div>
              <div class="hero-art" aria-hidden="true">
                <img src="{FIELD_ILLUSTRATION}" alt="" />
              </div>
            </section>
            """
        )

        gr.HTML(
            """
            <div class="section-heading">
              <div><span class="section-kicker">YOUR WORKSPACE</span>
              <h2>Create a spoken advisory</h2></div>
              <span class="language-tag">తెలుగు &nbsp;·&nbsp; Telugu</span>
            </div>
            """
        )
        with gr.Row(elem_classes=["workspace-row"]):
            with gr.Column(elem_classes=["workspace-card", "input-card"], scale=1):
                gr.HTML(
                    '<div class="card-heading"><span class="step-number">01</span>'
                    '<div><h3>Your message</h3><p>Write or choose a farming advisory</p></div></div>'
                )
                text = gr.Textbox(
                    label="Telugu advisory",
                    placeholder="మీ వ్యవసాయ సలహాను తెలుగులో ఇక్కడ రాయండి...",
                    lines=7,
                    max_lines=10,
                    max_length=config.MAX_TEXT_CHARS,
                    show_label=False,
                    elem_classes=["telugu-input"],
                )
                with gr.Row(elem_classes=["input-meta"]):
                    count = gr.Markdown(character_count(""), elem_classes=["character-count"])
                    clear = gr.Button("Clear text", elem_classes=["clear-button"], size="sm")
                generate = gr.Button(
                    "Generate speech  →",
                    variant="primary",
                    elem_classes=["generate-button"],
                    size="lg",
                )
                gr.HTML(
                    '<div class="privacy-note"><span>✦</span> Powered by the official Vachik Telugu voice model</div>'
                )

            with gr.Column(elem_classes=["workspace-card", "audio-card"], scale=1):
                gr.HTML(
                    '<div class="card-heading"><span class="step-number">02</span>'
                    '<div><h3>Your voice preview</h3><p>Listen, then download your WAV</p></div></div>'
                )
                waveform = gr.HTML(empty_waveform(), elem_classes=["waveform-wrap"])
                audio = gr.Audio(
                    label=None,
                    show_label=False,
                    type="filepath",
                    format="wav",
                    interactive=False,
                    buttons=[],
                    elem_classes=["audio-player"],
                )
                result_status = gr.HTML(
                    status_card(
                        "empty",
                        "Your voice preview will appear here",
                        "Generate speech to hear your advisory.",
                    ),
                    elem_classes=["result-status-wrap"],
                )
                details = gr.HTML(
                    '<div class="audio-details">WAV audio &nbsp;·&nbsp; Vachik Spanda Telugu</div>'
                )
                download = gr.DownloadButton(
                    "↓  Download WAV",
                    value=None,
                    visible=False,
                    elem_classes=["download-button"],
                    size="sm",
                )

        gr.HTML(
            """
            <div class="templates-heading">
              <div><span class="section-kicker">FIELD NOTES</span>
              <h2>Start with a useful idea</h2></div>
              <p>Choose a topic to add a ready-to-speak Telugu advisory.</p>
            </div>
            """
        )
        with gr.Row(elem_classes=["advisory-grid"]):
            template_buttons = {}
            for category, item in TEMPLATES.items():
                button = gr.Button(
                    f"{item['icon']}   {category}\n{item['subtitle']}",
                    elem_classes=["advisory-card"],
                    size="lg",
                )
                template_buttons[category] = button

        for category, button in template_buttons.items():
            button.click(
                fn=lambda selected=category: populate_template(selected),
                outputs=[text, count],
                show_progress="hidden",
            )

        text.input(fn=character_count, inputs=text, outputs=count, show_progress="hidden")
        clear.click(
            fn=lambda: ("", character_count("")),
            outputs=[text, count],
            show_progress="hidden",
        )
        generate.click(
            fn=synthesize,
            inputs=text,
            outputs=[audio, waveform, result_status, details, download, model_status],
            show_progress="minimal",
            api_visibility="private",
        )

        gr.HTML(
            f"""
            <footer class="site-footer">
              <div class="footer-brand"><span class="footer-leaf">✳</span>
                <span>KrishiVaani <small>కృషివాణి</small></span></div>
              <p>Powered by <strong>VISWAM.AI Vachik TTS</strong>
                <span class="footer-separator">·</span>
                <a href="{html.escape(config.MODEL_URL, quote=True)}" target="_blank" rel="noreferrer">
                  Vachik Spanda Telugu · 5.27M parameters ↗
                </a>
                <span class="footer-separator">·</span>
                <a href="https://code.swecha.org/Meghana_Vanamoju/krishivaani"
                   target="_blank" rel="noreferrer">Repository ↗</a></p>
            </footer>
            """
        )

    demo.load(fn=None, js="""() => { document.documentElement.classList.remove('kv-dark'); }""")

if __name__ == "__main__":
    import os
    demo.launch(css=CSS, share=os.getenv("GRADIO_SHARE", "0") == "1")
