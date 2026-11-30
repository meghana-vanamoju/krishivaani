# Vachik Inference Blocker — Exact Report

## Attempted
- pip install vachik / vachik[bhava] -> HTTP 404 (no versions)
- Hugging Face model repos contain only weights/config/tokenizer, no inference code
- Searched HF Spaces for vachik -> only unrelated/paused space, no source
- Direct ONNX graph inspection: encoder/decoder/conditioning/vocoder_step inputs/outputs known,
  but full pipeline requires undocumented Telugu phone normalization, duration expansion,
  KV-cache management, feat_sharpen conditioning, FARGAN vocoder state machine.

## Exact missing components
1. Official vachik Python source (text normalization, tokenizer orchestration, ONNX pipeline)
2. Official source repository URL (placeholder "code-repo-url" in model cards)

## Why cannot reconstruct reliably
The tokenizer maps phones, but text->phone conversion rules (schwa deletion, nukta, etc.) are
not documented in sufficient detail. Duration prediction expansion and decoder cache sequencing
cannot be inferred from ONNX graphs alone. FARGAN vocoder step state management requires
internal knowledge of memory/gru/frame_state semantics.

## Remaining alternatives
- Obtain vachik source directly from VISWAM.AI
- Wait for HF Inference Providers support (not yet deployed)
- Use model card's documented install once package published

## Deployment Blocker
Hugging Face Spaces creation returned 402 Payment Required: hosting Gradio Spaces on cpu-basic requires HF PRO subscription.
