#!/usr/bin/env python3
"""Rebuild the methodology PDF from the print-only HTML copy."""

from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "methodology" / "_print_n.html"
OUTPUT = ROOT / "rezon-methodology.pdf"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

if not CHROME.exists():
    raise SystemExit(f"Chrome not found: {CHROME}")

subprocess.run(
    [
        str(CHROME),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUTPUT}",
        "--virtual-time-budget=20000",
        SOURCE.as_uri(),
    ],
    check=True,
)
print(f"PDF rebuilt: {OUTPUT}")
