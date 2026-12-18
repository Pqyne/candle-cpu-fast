# candle-cpu-fast

Windows launcher scripts for running quantized GGUF models locally on CPU with `huggingface/candle`.

## Repository status
This repository contains launcher scripts (`.bat`) only. Custom AVX2 kernel patches are not included here; to reproduce or measure local CPU throughput, use [`llm-bench-cpu`](https://github.com/Pqyne/llm-bench-cpu).

## Quick Start (Windows)
1. Double-click `run_smollm2_fast.bat` (sets `RAYON_NUM_THREADS=6`).

## Run any local GGUF model
```powershell
$env:RAYON_NUM_THREADS=6
.\target\release\examples\quantized.exe --model "C:\path\to\model.gguf" --tokenizer "C:\path\to\tokenizer.json" --prompt "Write your prompt here"
```

## Notes
- Set `RAYON_NUM_THREADS` to match your physical CPU cores.
- Record CPU model, RAM, model quantization, prompt length, and average `tokens/sec` across multiple runs when comparing results.
