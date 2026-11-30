# Inference Blocker Report

The Vachik runtime package (`vachik`) is not available on public PyPI (HTTP 404).
The model cards reference a placeholder source repository URL (`code-repo-url`),
so no official inference implementation is publicly available.

## Missing
- `vachik` Python package (provides text normalization, tokenizer orchestration, encoder/decoder/vocoder pipeline)
- Official source repository URL

## Available artifacts
- Spanda Telugu 5M ONNX files: encoder.onnx, decoder.onnx, conditioning.onnx, vocoder_step.onnx, config.json, tokenizer.json
- Bhava 82M safetensors weights

## Possible solutions
1. Obtain vachik source from VISWAM.AI directly.
2. Reverse-engineer pipeline from config/tokenizer (significant effort, not feasible today).
3. Use Hugging Face Inference Providers once supported (currently not deployed).

KrishiVaani TTS service remains modular and ready for immediate integration when runtime is available.

## Direct ONNX Investigation Result
Inspected ONNX graphs (encoder/decoder/conditioning/vocoder_step) and config.
Pipeline requires: Telugu phone tokenization, duration prediction & frame expansion,
KV-cache management, feat_sharpen conditioning, FARGAN vocoder state machine.
These preprocessing/inference orchestration details are not documented and
cannot be reliably reconstructed without the vachik source. Infeasible within timebox.
