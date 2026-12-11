# atlas-skill

Token-efficient project map and memory for AI coding assistants.

Run `/atlas` inside your assistant to give it a short map of your project, so it reads fewer files each session and remembers past decisions.

> **Status:** In progress. Not yet benchmarked. Version 1 supports Python files only.

## Requirements

- **Python 3** must be installed on your computer.
  Check by opening a terminal and typing `python --version`.
  If you see an error or the Microsoft Store opens, install Python from python.org first.

## Install

Copy the `atlas-skill` folder into your AI assistant's skills folder.
*(Exact location will be added once tested on a specific assistant.)*

## Commands

| Command | What it does |
|---|---|
| `/atlas init` | Creates the map and memory files in `.atlas/` |
| `/atlas update` | Refreshes only the files that changed |
| `/atlas remember "..."` | Saves a dated decision or warning |

## Files it creates

All files go in a `.atlas/` folder inside your project:

- `MAP.md`: a short map of folders and key Python files. Your assistant reads this first.
- `MEMORY.md`: decisions, conventions, and warnings, each dated.
- `index.json`: file fingerprints (SHA-256) used to detect changes. Your assistant doesn't need to read it.

## Limits

- Python files only in version 1.
- The map can go out of date between updates. Run `/atlas update` after big changes.
- Connections between files are based on local imports, so they're less detailed than a full code parser.
- Token estimates are approximate.

## Comparison with Graphify

Graphify is a mature tool for mapping large, multi-language codebases. Atlas is smaller: it needs only Python, produces plain Markdown you can edit, and adds memory across sessions. It's not yet proven to save more tokens than other approaches. Benchmark results will be published here when available.

## License

MIT. See [LICENSE](LICENSE).
