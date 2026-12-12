# Fast Local LLM Inference on CPU (Candle)

A simple guide and ready-to-use Windows launchers for running quantized LLMs locally on CPU without a dedicated GPU, using an optimized build of `huggingface/candle`.

## What Was Improved
- **AVX2 Quantized MatMul Optimization**: Applied 2x loop unrolling and register accumulation (`acc0`, `acc1`) for `Q4_K` and `Q4_0` dot-product kernels (`vec_dot_q4k_q8k` and `vec_dot_q4_0_q8_0`).
- **Thread Contention Tuning**: Setting `RAYON_NUM_THREADS` to match physical CPU cores boosted token generation speed from `16.85 token/s` to `60–70 token/s` on `SmoLM2-360M-Instruct`.

## Quick Start (Windows)
1. Double-click `run_smollm2_fast.bat` to run `SmoLM2-360M-Instruct` with `RAYON_NUM_THREADS=6`.

## Run Any Local GGUF Model
Open PowerShell inside the `candle` folder and run:

```powershell
$env:RAYON_NUM_THREADS=6
.\target\release\examples\quantized.exe --model "C:\path\to\model.gguf" --tokenizer "C:\path\to\tokenizer.json" --prompt "Write your prompt here"
```

## Tip for Best Speed
- Set `RAYON_NUM_THREADS` to the number of physical cores on your CPU (typically `4` or `6` gives the best performance for small models).
