@echo off
cd /d "%~dp0candle"
cargo run --example quantized --release -- --model 7b-qwen2.5-coder --prompt "Write a Rust function to reverse a string"
pause
