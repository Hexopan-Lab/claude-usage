# claude-usage

A live terminal dashboard for your Claude plan: how much of the 5-hour session and weekly limits you have used, how fast you are burning them, and where the tokens went.

![Overview with sample data](docs/overview.png)

- **Five views:** overview, limits, models, activity and projects.
- **Pace and projection:** burn rate, when you would hit the limit, and where you land at reset.
- **Local breakdowns:** tokens per model, per project and per hour, from this machine's Claude Code logs.
- **Linux and macOS**, one Python file, only needs `rich`.

Try it without logging in:

    git clone https://github.com/Hexopan-Lab/claude-usage.git
    cd claude-usage && ./claude-usage --demo

*All screenshots use made-up data from `--demo`.*

## Views

Switch with `1`-`5`, or cycle with `←`/`→` or `tab`.

| Key | View | What it shows |
|---|---|---|
| `1` | [Overview](#1-overview) | Every limit with its reset countdown and pace, today's numbers, 24-hour activity, where the week went |
| `2` | [Limits](#2-limits) | Each limit in detail: burn rate, projection, usage trend, model allowances, extra credits |
| `3` | [Models](#3-models) | Tokens per model for the current session and week, with cache hit rates |
| `4` | [Activity](#4-activity) | 24-hour chart, last 7 days by model, and an hour-of-day heatmap |
| `5` | [Projects](#5-projects) | Which projects and sessions used the most this week |

### 1 Overview

Every limit with its reset countdown and pace, today's numbers, the last 24 hours, and where the week's usage went.

![Overview](docs/overview.png)

### 2 Limits

Each limit in detail: percent used and left, burn rate, projection at reset, and the usage trend since the window started.

![Limits view](docs/limits.png)

### 3 Models

Tokens per model for the current 5-hour session and the week, with input, cache writes and reads, and cache hit rate.

![Models view](docs/models.png)

### 4 Activity

Output tokens over the last 24 hours, the last 7 days split by model, and a heatmap of the hours you work.

![Activity view](docs/activity.png)

### 5 Projects

The projects that used the most this week, split by model, and the heaviest individual sessions.

![Projects view](docs/projects.png)

## Install

    git clone https://github.com/Hexopan-Lab/claude-usage.git
    cd claude-usage
    ./claude-usage --demo

To run it from anywhere:

    mkdir -p ~/.local/bin
    ln -s "$PWD/claude-usage" ~/.local/bin/claude-usage

Requirements:

- Linux or macOS with Python 3.9+ and `rich` (`pip install rich`, or `sudo apt install python3-rich`).
- Claude Code signed in with a Claude subscription (not needed for `--demo`).

## Usage

    claude-usage                  # live view
    claude-usage --view limits    # open on a view (name or 1-5)
    claude-usage --once           # print one view and exit
    claude-usage --once --all     # print all five views
    claude-usage --compact        # overview with only the limit bars
    claude-usage -i 120           # poll every 120 s (default 60, minimum 30)
    claude-usage --demo           # sample data, no login needed
    claude-usage --json           # raw API response

Keys in the live view: `1`-`5` view, `←`/`→`/`tab` cycle, `r` refresh now, `q` quit.
Sections that do not fit the window are hidden, so make it taller to see more.

## Reading the limits

`┃` marks how much of the window's time has passed.

| Line | Meaning |
|---|---|
| `▼ under pace` | Using your limit more slowly than time is passing |
| `● on pace` | Within 5 points of elapsed time |
| `▲ ahead of pace` | Using it faster than time is passing |
| `▲ full in ~…` | At the current burn rate you hit the limit before the reset |
| `~N% at reset` | Where the current burn rate leaves you when the window resets |
| `○ No session limit is being reported` | The API lists no 5-hour session right now |
| `↺ Window has reset` | The reset time has passed; fresh numbers are fetched within seconds |
| `↺ Reset early` | The limit dropped before its reset time; pace is measured from that moment |

The burn rate uses the last hour (session) or last 24 hours (weekly) once enough
readings exist, and the window average before that.

## How it works and privacy

- Limits come from the undocumented endpoint behind Claude Code's `/usage`; an update may break it.
- Your login (`~/.claude/.credentials.json`, or the Keychain on macOS) is read and sent only to `api.anthropic.com`. It is never written or printed.
- Token counts, charts and project names come from this machine's Claude Code logs only.
- Limit percentages are appended to `~/.cache/claude-usage/history.jsonl` for the burn rate, trend and early-reset detection. Nothing else is stored; delete the file any time.

## Troubleshooting

- **Login token expired / rejected:** open Claude Code once.
- **Rate limited:** the tool backs off by itself; use a larger `-i`.
- **Needs `rich`:** install it for the Python that `python3` points to.

## Development

Rebuild the screenshots with `python3 tools/screenshots.py` (needs Google Chrome or Chromium).

Unofficial project, not affiliated with Anthropic.
