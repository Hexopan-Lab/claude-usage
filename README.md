# claude-usage

Your Claude plan limits, live in the terminal, in five views: overview, limits, models, activity and projects.

![Overview with sample data](docs/overview.png)

*Screenshots use made-up data from `--demo`.*

## Views

Switch with `1`-`5`, or cycle with `←`/`→` or `tab`.

| Key | View | What it shows |
|---|---|---|
| `1` | Overview | Every limit with its reset countdown and pace, today's numbers, 24-hour activity, where the week went |
| `2` | Limits | Each limit in detail: burn rate, projection, usage trend, model allowances, extra credits |
| `3` | Models | Tokens per model for the current session and week, with cache hit rates |
| `4` | Activity | 24-hour chart, last 7 days by model, and an hour-of-day heatmap |
| `5` | Projects | Which projects and sessions used the most this week |

![Limits view](docs/limits.png)
![Models view](docs/models.png)
![Activity view](docs/activity.png)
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
