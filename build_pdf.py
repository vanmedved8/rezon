#!/usr/bin/env python3
"""Rebuild the methodology PDF from the live methodology page."""

import os
import platform
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "methodology" / "index.html"
OUTPUT = ROOT / "rezon-methodology.pdf"

if platform.system() == "Windows":
    candidates = [
        Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
    ]
    CHROME = next((p for p in candidates if p.exists()), None)
else:
    CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

if CHROME is None or not CHROME.exists():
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
