---
name: atlas
description: Use Atlas to initialize, update, or save project decisions in a local Markdown project map and memory. Trigger when the user invokes /atlas or asks to use Atlas.
---

# Atlas for OpenCode

Atlas is a local, deterministic project helper. It uses Python's standard library only and makes no model calls.

## Commands

- `/atlas init`: Run `python scripts/atlas.py init` from the project root.
- `/atlas update`: Run `python scripts/atlas.py update` from the project root.
- `/atlas remember "text" [source]`: Run the matching remember command from the project root.

For Stage 1, only the `init` stub is implemented. It should print exactly `init ok`. Do not claim that scanning, mapping, updating, or memory is implemented until those stages are built.

## Working rules

- Run the Python script; do not scan the entire project yourself as a substitute.
- At session start, read only `.atlas/MAP.md` and `.atlas/MEMORY.md` when they exist. Open other project files only when needed.
- When a project decision is made, use Atlas `remember` once that command is implemented.
- Keep all processing local. Do not send project contents to external services.
- If Python cannot be launched, stop and give one clear instruction to install Python 3 from https://www.python.org/downloads/.
- Report the exact command output. Never claim a command succeeded if it did not.
