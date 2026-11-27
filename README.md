# claude-usage

Your Claude plan limits, live in the terminal: 5-hour session, weekly, and where it all went.

![Full dashboard with sample data](docs/dashboard.png)

*Screenshots use made-up data from `--demo`.*

## Features

- Gradient progress bars for the 5-hour and weekly limits, with live reset countdowns.
- Pace tracking, with an estimate of when you will run out.
- Weekly breakdown by app, and extra credit spend.
- Claude Code tokens per model, a 7-day chart and a 24-hour activity graph.
- Compact view for small terminals.

![Compact view near the limits](docs/limits.png)

## Install

    git clone https://github.com/Hexopan-Lab/claude-usage.git
    cd claude-usage
    ./claude-usage --demo

To run it from anywhere:

    mkdir -p ~/.local/bin
    ln -s "$PWD/claude-usage" ~/.local/bin/claude-usage

Requirements:

- Linux with Python 3.9+ and `rich` (`pip install rich`, or `sudo apt install python3-rich`).
- Claude Code signed in with a Claude subscription (not needed for `--demo`).
- macOS is not supported: Claude Code keeps the login in the Keychain there.

## Usage

    claude-usage              # live view
    claude-usage --once       # print once and exit
    claude-usage --compact    # limit bars only
    claude-usage -i 120       # poll every 120 s (default 60, minimum 30)
    claude-usage --demo       # sample data, no login needed
    claude-usage --json       # raw API response

Keys in the live view: `q` quit, `r` refresh now, `c` compact/full.
Sections that do not fit the window are hidden, so make it taller to see more.

## Reading the bars

`┃` marks how much of the window's time has passed.

| Line | Meaning |
|---|---|
| `▼ under pace` | Using your limit more slowly than time is passing |
| `● On pace` | Within 5 points of elapsed time |
| `▲ ahead of pace` | Using it faster than time is passing |
| `full in ~…` | At the current average rate you hit the limit before the reset |

## How it works and privacy

- Limits come from the undocumented endpoint behind Claude Code's `/usage`; an update may break it.
- Your login in `~/.claude/.credentials.json` is read and sent only to `api.anthropic.com`. It is never written or printed.
- Token counts and charts come from this machine's Claude Code logs only.

## Troubleshooting

- **Login token expired / rejected:** open Claude Code once.
- **Rate limited:** the tool backs off by itself; use a larger `-i`.
- **Needs `rich`:** install it for the Python that `python3` points to.

## Development

Rebuild the screenshots with `python3 tools/screenshots.py` (needs Google Chrome or Chromium).

Unofficial project, not affiliated with Anthropic.
