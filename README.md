# candle-cpu-fast

Windows launcher scripts and a reproducible `RAYON_NUM_THREADS` benchmark helper for running quantized GGUF models locally on CPU with `huggingface/candle`.

## Quick Start (Windows)
1. Double-click `run_smollm2_fast.bat` (sets `RAYON_NUM_THREADS=6`).

## Reproducible thread-count benchmark
```bash
# Dry run (no binary required)
python benchmark.py --mock

# Sweep RAYON_NUM_THREADS across a real candle binary
python benchmark.py --threads 2,4,6,8 --cmd "quantized.exe --model model.gguf --tokenizer tokenizer.json --prompt \"Hello\""
```

For full OpenAI-compatible/Ollama/LM Studio throughput benchmarking (`TTFT`, `tokens/sec`), use [`llm-bench-cpu`](https://github.com/Pqyne/llm-bench-cpu).

## Tests
```bash
python -m unittest discover -s tests -v
```

## License
MIT
