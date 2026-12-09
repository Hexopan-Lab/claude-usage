# claude-usage

Two terminal tools for Claude Code, each one Python file:

- **`claude-bots`** shows every running session and subagent as an animated bot, so you can see what each one is doing right now.
- **`claude-usage`** is a dashboard for your plan: how much of the 5-hour and weekly limits you have used, how fast you are burning them, and where the tokens went.

![claude-bots office view, animated](docs/bots-office.gif)

Try both without logging in:

    git clone https://github.com/Hexopan-Lab/claude-usage.git
    cd claude-usage
    ./claude-bots --demo     # press 1-6 to change view
    ./claude-usage --demo    # press 1-5 to change view

*Every picture here uses made-up data from `--demo`.*

| | |
|---|---|
| [![Jump](docs/bots-jump.png)](#6-jump) | [![Map](docs/bots.png)](#1-map) |
| [![Overview](docs/overview.png)](#1-overview) | [![Limits](docs/limits.png)](#2-limits) |

## claude-bots: what is running right now

Each Claude Code session on this machine becomes a bot. Its subagents (and theirs) and the commands it started are shown with it. A bot acts out what its agent is doing at that moment and says what is on its mind.

| Key | View | What it shows |
|---|---|---|
| `1` | [Map](#1-map) | Each session in a frame with its subagents as a tree, its latest tool calls and its activity |
| `2` | [Office](#2-office) | Every bot at its desk with a speech bubble; subagents pace the floor, sleepers are tucked in |
| `3` | [Feed](#3-feed) | Every tool call from every session and subagent as it happens |
| `4` | [Board](#4-board) | Sessions and subagents as cards in four columns: working, needs you, sleeping, finished |
| `5` | [Stats](#5-stats) | Messages, context size and tool mix per session, and a few awards |
| `6` | [Jump](#6-jump) | Each session as a big round face that jumps while it works |

Keys: `1`-`6` view, `←`/`→`/`tab` cycle, `a` show all finished subagents, `r` rescan, `q` quit.

    claude-bots                # live, opens on the map
    claude-bots --view office  # open on a view (name or 1-6)
    claude-bots --once         # print one view and exit
    claude-bots --demo         # made-up bots stepping through a scripted task
    claude-bots -i 5           # scan every 5 s (default 2)

### 1 Map

![Map view, animated](docs/bots-map.gif)

Each session sits in its own frame. The top border carries its name, state and model, a bar chart of the last 8 minutes of transcript activity, and the size of its context. A highlight runs along the border while the session works, and the border pulses amber when it needs you.

Under each session, a trail shows its latest tool calls, oldest fading out and repeats folded, ending in what is happening now. Below that is whatever is going through the bot's head:

    ▤ Read ▸ ◎ Grep ▸ ✎ Edit ▸ ❯ Bash ×2 ▸ ⠹ thinking
    ° please pass please pass

What a working bot does depends on what its agent is doing:

| Glyph | The agent is | The bot |
|---|---|---|
| `✦` | Thinking: the model is generating | Stands still, eyes up, thought bubbles rising |
| `▤` `◎` | Reading a file, or searching | Eyes sweep left and right, the page in its hand |
| `✎` `❯` `◍` | Editing, running a command, on the web | Dances, waving the glyph |
| `⇣` | Delegating to a subagent | Dances; a dot runs along the branch to each working subagent |
| `◆` | Calling any other tool | Dances |

The other states:

| Bot | State |
|---|---|
| Amber, wide eyes, waving both arms, `?` `!` | Needs you, for example a permission prompt |
| Blue, eyes shut, `z Z` | Sleeping: the session is open and idle |
| Green, `[^‿^]✔` | Subagent finished (hidden after 10 minutes) |
| Amber, `[x~x]` | Stalled: an unfinished subagent with no output for 30 minutes |
| Spinner line | A process started by the session or any of its subagents |

Idle sessions with nothing under them sleep side by side at the bottom. In a short window, bots shrink to one line each, sleepers first:

![Map view in a short window](docs/bots-compact.png)

### 2 Office

Every session at its desk. The laptop shows the tool in use, subagents walk up and down beside the desk, and idle bots sleep under a blanket. The bubble changes every few seconds: "please pass please pass" during a command, "hellooo? human?" while waiting for you.

![Office view](docs/bots-office.png)

### 3 Feed

Every tool call from every session and subagent in time order, newest at the bottom, with who made it.

![Feed view](docs/bots-feed.png)

### 4 Board

Sessions and subagents as cards, sorted into working, needs you, sleeping and finished. The four columns sit side by side in a window at least 110 columns wide, and two by two below that.

![Board view](docs/bots-board.png)

### 5 Stats

Messages in the last 8 minutes, context size and the mix of tools per session, then awards such as busiest bee, biggest brain and sleepyhead. Counts cover the recent end of each transcript (about the last 500 KB), not the whole session.

![Stats view](docs/bots-stats.png)

### 6 Jump

Round faces drawn in braille dots. A working face bounces and squashes as it lands, with its tool circling it. One that needs you does two small hops and stares. An idle one breathes with its eyes shut. Subagents are the small faces beside it. Your terminal font needs braille characters.

![Jump view, animated](docs/bots-jump.gif)

## claude-usage: your limits and where the tokens went

![Overview with sample data](docs/overview.png)

- **Pace and projection:** burn rate, when you would hit the limit, and where you land at reset.
- **Local breakdowns:** tokens per model, per project and per hour, from this machine's Claude Code logs.

| Key | View | What it shows |
|---|---|---|
| `1` | [Overview](#1-overview) | Every limit with its reset countdown and pace, today's numbers, 24-hour activity, where the week went |
| `2` | [Limits](#2-limits) | Each limit in detail: burn rate, projection, usage trend, model allowances, extra credits |
| `3` | [Models](#3-models) | Tokens per model for the current session and week, with cache hit rates |
| `4` | [Activity](#4-activity) | 24-hour chart, last 7 days by model, and an hour-of-day heatmap |
| `5` | [Projects](#5-projects) | Which projects and sessions used the most this week |

Keys: `1`-`5` view, `←`/`→`/`tab` cycle, `r` refresh now, `q` quit. Sections that do not fit the window are hidden, so make it taller to see more.

    claude-usage                  # live view
    claude-usage --view limits    # open on a view (name or 1-5)
    claude-usage --once           # print one view and exit
    claude-usage --once --all     # print all five views
    claude-usage --compact        # overview with only the limit bars
    claude-usage -i 120           # poll every 120 s (default 60, minimum 30)
    claude-usage --demo           # sample data, no login needed
    claude-usage --json           # raw API response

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

### Reading the limits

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

## Install

    git clone https://github.com/Hexopan-Lab/claude-usage.git
    cd claude-usage

To run both from anywhere:

    mkdir -p ~/.local/bin
    ln -s "$PWD/claude-usage" ~/.local/bin/claude-usage
    ln -s "$PWD/claude-bots" ~/.local/bin/claude-bots

Requirements:

- Linux or macOS with Python 3.9+ and `rich` (`pip install rich`, or `sudo apt install python3-rich`).
- For `claude-usage`: Claude Code signed in with a Claude subscription (not needed for `--demo`).
- For `claude-bots`: nothing else; it needs no login.

## How it works and privacy

**claude-bots**

- It reads `~/.claude/sessions`, the session transcripts and the process table. It needs no login and sends nothing anywhere.
- These are undocumented Claude Code internals, so an update may break it.
- Titles, paths and command lines are shown as they are, so check the screen before sharing it.

**claude-usage**

- Limits come from the undocumented endpoint behind Claude Code's `/usage`; an update may break it.
- Your login (`~/.claude/.credentials.json`, or the Keychain on macOS) is read and sent only to `api.anthropic.com`. It is never written or printed.
- Token counts, charts and project names come from this machine's Claude Code logs only.
- Limit percentages are appended to `~/.cache/claude-usage/history.jsonl` for the burn rate, trend and early-reset detection. Nothing else is stored; delete the file any time.

## Troubleshooting

- **Login token expired / rejected:** open Claude Code once.
- **Rate limited:** the tool backs off by itself; use a larger `-i`.
- **Needs `rich`:** install it for the Python that `python3` points to.

## Development

Rebuild the pictures with `python3 tools/screenshots.py`. It needs Google Chrome or Chromium, and ffmpeg for the animations; `--stills` skips the animations.

Unofficial project, not affiliated with Anthropic.
