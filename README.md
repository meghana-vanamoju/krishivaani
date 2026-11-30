---
title: KrishiVaani
emoji: 🌾
colorFrom: green
colorTo: green
sdk: gradio
sdk_version: 6.32.0
app_file: app.py
pinned: false
---

# KrishiVaani

KrishiVaani turns practical agricultural advice into Telugu speech using the
official VISWAM.AI Vachik Spanda Telugu model.

## Run locally

Install the packages listed in `requirements.txt`, then start the Gradio app:

```bash
python -m pip install -r requirements.txt
python app.py
```

The interface uses the standalone stylesheet at
[`assets/krishivaani.css`](assets/krishivaani.css). The Vachik model is loaded
on the first speech-generation request; model files are downloaded from the
official Hugging Face repository when they are not already cached.

## Tests

```bash
python -m pytest
```

Model: [Vachik Spanda Telugu](https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M) ·
[Project repository](https://code.swecha.org/Meghana_Vanamoju/krishivaani)
