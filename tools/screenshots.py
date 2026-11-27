#!/usr/bin/env python3
"""Rebuild docs/*.png from made-up data. Needs Google Chrome or Chromium."""

import importlib.machinery
import importlib.util
import io
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

from rich.console import Console

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("claude_usage", str(ROOT / "claude-usage"))
app = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
loader.exec_module(app)


def shot(name, dashboard):
    console = Console(record=True, width=80, force_terminal=True,
                      color_system="truecolor", file=io.StringIO())
    console.print(dashboard.render(console))
    svg = console.export_svg(title="claude-usage")
    width, height = (int(float(v) + 1) for v in
                     re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
    browser = next(filter(None, map(shutil.which, ("google-chrome", "chromium"))))
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "shot.svg"
        source.write_text(svg, encoding="utf-8")
        subprocess.run([browser, "--headless", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={tmp}/profile", "--force-device-scale-factor=2",
                        "--default-background-color=00000000", "--virtual-time-budget=10000",
                        f"--window-size={width},{height}",
                        f"--screenshot={ROOT / 'docs' / name}", source.as_uri()],
                       check=True, capture_output=True, timeout=90)


full = app.Dashboard(60, demo=True)
full.poll()
shot("dashboard.png", full)

busy = app.Dashboard(60, demo=True, compact=True)
busy.poll()
now = datetime.now(timezone.utc)
for item, percent, left in zip(busy.data["limits"], (88, 100),
                               (timedelta(hours=3), timedelta(days=1, hours=4))):
    item.update(percent=percent, resets_at=(now + left).isoformat())
shot("limits.png", busy)
