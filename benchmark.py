#!/usr/bin/env python3
"""
Reproducible CPU benchmark runner for candle quantized inference.
Runs a target command across thread counts and outputs a Markdown summary table.
"""

from __future__ import annotations

import argparse
import os
import platform
import subprocess
import sys
import time
from dataclasses import dataclass


def _configure_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


@dataclass
class RunResult:
    threads: int
    elapsed_sec: float
    exit_code: int


def run_benchmark_once(cmd: str, threads: int, mock: bool = False) -> RunResult:
    if mock:
        time.sleep(0.02)
        return RunResult(threads=threads, elapsed_sec=round(1.5 / max(1, min(threads, 6)), 3), exit_code=0)

    env = os.environ.copy()
    env["RAYON_NUM_THREADS"] = str(threads)
    start = time.perf_counter()
    completed = subprocess.run(cmd, shell=True, env=env)
    elapsed = time.perf_counter() - start
    return RunResult(threads=threads, elapsed_sec=round(elapsed, 3), exit_code=completed.returncode)


def format_markdown(results: list[RunResult]) -> str:
    lines = [
        f"System: {platform.system()} {platform.release()} | Arch: {platform.machine()} | Cores: {os.cpu_count() or 1}",
        "",
        "| RAYON_NUM_THREADS | Elapsed (s) | Exit Code |",
        "| ---: | ---: | ---: |",
    ]
    for r in results:
        lines.append(f"| {r.threads} | {r.elapsed_sec:.3f} | {r.exit_code} |")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Benchmark candle CPU inference across RAYON_NUM_THREADS values.")
    parser.add_argument("--cmd", default="", help="Command to benchmark (e.g. quantized.exe ...).")
    parser.add_argument("--threads", default="2,4,6,8", help="Comma-separated RAYON_NUM_THREADS values.")
    parser.add_argument("--mock", action="store_true", help="Run a synthetic test without invoking a binary.")
    return parser


def main() -> int:
    _configure_utf8()
    args = build_parser().parse_args()

    if not args.mock and not args.cmd.strip():
        if sys.stdin.isatty():
            entered = input("Enter candle command to benchmark (or press Enter for mock run): ").strip()
            if entered:
                args.cmd = entered
            else:
                args.mock = True
        else:
            args.mock = True

    thread_list = [int(x.strip()) for x in args.threads.split(",") if x.strip().isdigit() and int(x.strip()) > 0]
    if not thread_list:
        print("Error: --threads must contain positive integers.", file=sys.stderr)
        return 2

    results = [run_benchmark_once(args.cmd, t, mock=args.mock) for t in thread_list]
    print(format_markdown(results))
    return 0 if all(r.exit_code == 0 for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
