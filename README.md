# claude-usage

Live terminal dashboard for Claude plan usage (5-hour and weekly limits).

## Install

    git clone https://github.com/Hexopan-Lab/claude-usage.git
    cd claude-usage
    ./claude-usage --once

## Usage

    ./claude-usage            # live view, Ctrl-C to quit
    ./claude-usage --once     # print once
    ./claude-usage -i 120     # poll every 120 s (default 60, minimum 30)
    ./claude-usage --json     # raw API response

Run from anywhere:

    ln -s "$PWD/claude-usage" ~/.local/bin/claude-usage

## Requirements

- Linux, with `/usr/bin/python3` (3.9+) and `rich` (Debian/Ubuntu: `sudo apt install python3-rich`).
- Claude Code signed in with a Claude subscription.
- macOS is not supported: Claude Code keeps the login in the Keychain there.

## Notes

Unofficial project, not affiliated with Anthropic.

- Percentages come from the undocumented endpoint behind Claude Code's `/usage`; it may change.
- Token counts and activity come from this machine's Claude Code logs only.
- `~/.claude/.credentials.json` is read, never written. If the login expires, open Claude Code.
