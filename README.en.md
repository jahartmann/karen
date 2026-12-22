![Karen · Project Scout](assets/banner.svg)

[🇩🇪 Deutsch](README.md) · **🇬🇧 English**

# Karen · Project Scout

Which library truly fits your stack? Where do you find real interaction patterns instead of static screenshots? Which agent skills or MCP servers will actually save time in this specific project?

**Karen** inspects your project offline, builds a compact stack and design-system profile, and runs a structured 4-pass discovery workflow for **GitHub repos, copy-paste components, design/interaction references, agent skills, and MCP servers** — designed across agents (**Antigravity, Claude Code, Codex**, and more).

---

## What's new in v2.0

- **Multi-agent ready:** Works with Antigravity, Claude Code, Codex, and compatible agents (`/karen` or `$karen`).
- **Deeper project scanner (`scripts/scan.py`):** Extracts dependencies from manifests (`package.json`, `components.json`, `Package.swift`, `project.pbxproj`, `pyproject.toml`, `requirements.txt`, `pubspec.yaml`, `Cargo.toml`, `go.mod`, `build.gradle`), deployment targets, UI surfaces/routes, and existing agent setups (`AGENTS.md`, `CLAUDE.md`, installed skills, MCP server names without secrets).
- **4-pass discovery + curated hubs ([`references/quellen.md`](references/quellen.md)):** Separate passes for (1) code, repos & components, (2) design, interaction & website references (including careful handling of large un-licensed reference repos such as `21ar/open-ui`), (3) agent skills & MCP servers, and (4) OSS reference apps.
- **Strict fit gates over boilerplate:** Stack-fit gate (never mix competing design systems), freshness check, anti-boilerplate filter, and categorized output (`C*`, `D*`, `S*`).

---

## Install

Requires Git and Python 3.9+.

### Via Skills CLI
```sh
npx skills add jahartmann/karen
```

### Manual (Antigravity / Codex / Claude Code)
```sh
# Antigravity / Codex (~/.agents/skills/karen)
git clone --depth 1 https://github.com/jahartmann/karen.git "$HOME/.agents/skills/karen"

# Claude Code (~/.claude/skills/karen)
git clone --depth 1 https://github.com/jahartmann/karen.git "$HOME/.claude/skills/karen"
```
*(To pin a release once tagged, add `--branch v2.0.0`.)*

---

## Usage

```text
/karen                                    # Full scout (repos, design, skills & MCPs)
/karen design                             # Focus: UI, interactions & website references
/karen repos                              # Focus: libraries, components & OSS references
/karen skills                             # Focus: agent skills & MCP servers
$karen Review the calendar and list views for fitting components and interaction references.
```

Karen opens with a compact **project profile** and then lists prioritized matches grouped by category (`C1`/`C2` code & components, `D1`/`D2` design & interactions, `S1`/`S2` skills & MCPs), including concrete value over the current codebase, license, caveats, and next step. Installs and code edits always require explicit approval.

---

## Local scanner & tests

The scanner executes zero project code, requires no network access, and never outputs secrets:

```sh
python3 -I -B scripts/scan.py /path/to/project
python3 -B tests/check.py
```

- Hidden build/vendor folders, symlinks, and sensitive filenames are skipped.
- From MCP configs (`.mcp.json`, `mcp.json`, `.cursor/mcp.json`), **only server names** are extracted — never `env`, commands, headers, or tokens.
- Reads at most 512 KiB per file. Output may contain local paths and finding titles and stays local.
- **[Peter](https://github.com/jahartmann/peter)** is optional: when `.peter/report.json` exists, Karen accounts for open findings and `completed_cuts`.

[Both skills at Noventra](https://noventra-apps.de/skills/) · [MIT license](LICENSE)
