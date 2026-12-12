@echo off
set RAYON_NUM_THREADS=6
cd /d "%~dp0candle"
.\target\release\examples\quantized.exe --which SmoLM2-360M-Instruct --sample-len 200 --prompt "Write a Rust function to reverse a string"
pause
