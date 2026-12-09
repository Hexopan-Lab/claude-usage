#!/usr/bin/env python3
"""Rebuild docs/*.png and the animated docs/*.gif from made-up data.

Needs Google Chrome or Chromium, and ffmpeg for the animations (--stills skips them).
"""

import importlib.machinery
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True


def load(script):
    loader = importlib.machinery.SourceFileLoader(script.replace("-", "_"), str(ROOT / script))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


app, bots = load("claude-usage"), load("claude-bots")

BROWSERS = ("google-chrome", "chromium", "chromium-browser",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium")


def find_browser():
    for name in BROWSERS:
        path = shutil.which(name) or (name if os.path.isfile(name) else None)
        if path:
            return path
    raise SystemExit("Google Chrome or Chromium is needed to render the screenshots.")


def capture(target, draw, title, scale=2):
    """Render what draw(console) returns to a PNG at target."""
    console = Console(record=True, width=96, force_terminal=True,
                      color_system="truecolor", file=io.StringIO())
    console.print(draw(console))
    svg = console.export_svg(title=title)
    width, height = (int(float(v) + 1) for v in
                     re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "shot.svg"
        source.write_text(svg, encoding="utf-8")
        subprocess.run([find_browser(), "--headless", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={tmp}/profile", f"--force-device-scale-factor={scale}",
                        "--default-background-color=00000000", "--virtual-time-budget=10000",
                        f"--window-size={width},{height}",
                        f"--screenshot={target}", source.as_uri()],
                       check=True, capture_output=True, timeout=90)


def shot(name, draw, title="claude-usage"):
    capture(ROOT / "docs" / name, draw, title)


def film(name, view, seconds=3.0, rate=12):
    """An animated GIF of one claude-bots view; the demo task moves on a step each second."""
    if not shutil.which("ffmpeg"):
        print(f"ffmpeg not found: skipping {name}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        for index in range(int(seconds * rate)):
            t = index / rate
            capture(Path(tmp) / f"{index:03d}.png", lambda console: bots.Group(
                bots.render(bots.demo(7 + int(t)), t, console.width, view=view, tabs=True),
                bots.Text(" ")), "claude-bots", scale=1)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(rate),
                        "-i", f"{tmp}/%03d.png", "-filter_complex",
                        "[0:v]split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none",
                        str(ROOT / "docs" / name)], check=True, timeout=120)


dashboard = app.Dashboard(60, demo=True)
dashboard.poll()
for view in app.VIEWS:
    dashboard.view = view
    shot(f"{view}.png", lambda console: dashboard.render(console, tabs=True))

# claude-bots: one frame of the animation in each view, and the map in a short window.
for view in bots.VIEWS:
    shot("bots.png" if view == "map" else f"bots-{view}.png", lambda console: bots.Group(
        bots.render(bots.demo(7), 0.35, console.width, view=view, tabs=True), bots.Text(" ")),
         title="claude-bots")
shot("bots-compact.png", lambda console: bots.Group(
    bots.render(bots.demo(7), 0.35, console.width, 18), bots.Text(" ")), title="claude-bots")

# Animations: slow to build (one browser launch per frame), skipped with --stills.
if "--stills" not in sys.argv:
    for view in ("office", "jump", "map"):
        film(f"bots-{view}.gif", view)
