# atlas-skill

**Token-efficient project map and memory for AI coding assistants.**

Type `/atlas` in your AI assistant and it builds a short map of your project, plus a memory of past decisions. Your assistant reads these small files at the start of a session instead of rereading the whole codebase.

> **Status:** In progress. Version 1 supports Python files only. Benchmark results are not yet published.

---

## Get started

You need Python 3.

```bash
python --version   # should print Python 3.x
```

If that fails, or the Microsoft Store opens, install Python from [python.org](https://www.python.org/downloads/) first.

Then copy the `atlas-skill` folder into your AI assistant's skills folder. *(The exact location will be added once tested on a specific assistant.)*

In your assistant, type:

```
/atlas init
```

That's it. Atlas creates a `.atlas/` folder inside your project.

---

## What you get

Atlas writes three files to `.atlas/`:

```
.atlas/
├── MAP.md      a short map of folders and key Python files (read first)
├── MEMORY.md   decisions, conventions, and warnings, each dated
└── index.json  file fingerprints for change detection (not read by the assistant)
```

Your assistant reads only `MAP.md` and `MEMORY.md` at the start of a session, and opens other files only when needed.

---

## Commands

| Command | What it does |
|---|---|
| `/atlas init` | Scans the project and creates the map and memory files |
| `/atlas update` | Refreshes only the files that changed since the last run |
| `/atlas remember "..."` | Saves a dated decision or warning to `MEMORY.md` |

---

## How it works

1. **Scan:** Atlas walks your project and skips folders like `.git`, `node_modules`, and `venv`.
2. **Map:** It reads each Python file's local imports using Python's built-in `ast` module and writes one line per folder and key file.
3. **Track:** It saves a SHA-256 fingerprint of each file, so `update` processes only what changed.
4. **Remember:** Entries you add with `remember` are stored with the date and source file, and flagged when that source changes.

Atlas runs locally. It makes no model calls and needs no packages beyond Python's standard library.

---

## Limits

- **Python only** in version 1.
- **The map can go out of date** between updates. Run `/atlas update` after large changes.
- **Connections are shallower** than a full code parser, since only local imports are read.
- **Token estimates are approximate** (characters divided by four).
- **Memory has a size cap.** Atlas warns when it's near the limit and suggests archiving old entries.

---

## Benchmarks

*Not yet measured.* Once the benchmark is done, this section will show token use and answer accuracy compared with no tool and with [Graphify](https://github.com/Graphify-Labs/graphify) on three Python projects, using the same ten questions in each setup.

---

## Comparison with Graphify

Graphify is a mature tool that maps large, multi-language codebases into a queryable graph, and it supports many assistants and input types.

Atlas is deliberately smaller. It needs only Python, writes plain Markdown you can read and edit, and adds memory and change tracking across sessions. It does not yet do what Graphify does for connection-finding, multiple languages, or richer outputs. Use Graphify if you need those.

---

## Privacy

Atlas processes your files locally. Nothing is sent to a model or a server.

---

## Contributing

Issues and pull requests are welcome. Please open an issue first for larger changes so we can agree on the approach.

---

## License

MIT. See [LICENSE](LICENSE).
