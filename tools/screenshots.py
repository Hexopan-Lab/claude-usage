#!/usr/bin/env python3
"""Rebuild docs/*.png from made-up data. Needs Google Chrome or Chromium."""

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


def shot(name, draw, title="claude-usage"):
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
                        f"--user-data-dir={tmp}/profile", "--force-device-scale-factor=2",
                        "--default-background-color=00000000", "--virtual-time-budget=10000",
                        f"--window-size={width},{height}",
                        f"--screenshot={ROOT / 'docs' / name}", source.as_uri()],
                       check=True, capture_output=True, timeout=90)


dashboard = app.Dashboard(60, demo=True)
dashboard.poll()
for view in app.VIEWS:
    dashboard.view = view
    shot(f"{view}.png", lambda console: dashboard.render(console, tabs=True))

# claude-bots: one frame of the animation, in a tall window and in a short one.
for name, height in (("bots.png", None), ("bots-compact.png", 18)):
    shot(name, lambda console: bots.Group(
        bots.render(bots.demo(), 0.35, console.width, height), bots.Text(" ")),
         title="claude-bots")
