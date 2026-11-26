"""Renders news.html to entry.png (1024x1024) with headless Chrome, then shrinks the PNG with Pillow.

Run locally: python render.py. The graded program (main.ts) only copies the committed entry.png.
"""
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
CHROME = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")


def main():
    raw = HERE / "entry_raw.png"
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([
            CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
            "--default-background-color=00000000", f"--user-data-dir={profile}",
            "--window-size=1024,1024", f"--screenshot={raw}", (HERE / "news.html").as_uri(),
        ], check=True, capture_output=True, timeout=120)
    img = Image.open(raw).convert("RGB")
    assert img.size == (1024, 1024), img.size
    img.save(HERE / "entry.png", optimize=True)
    raw.unlink()
    size = (HERE / "entry.png").stat().st_size
    assert size <= 1048576, size
    print("entry.png", img.size, size, "bytes")


if __name__ == "__main__":
    main()
