![Karen · Project Scout](assets/banner.svg)

**🇩🇪 Deutsch** · [🇬🇧 English](README.en.md)

# Karen · Project Scout

Welche Bibliothek passt wirklich zu deinem Stack? Wo findest du starke UI-Interaktionen statt Standard-Screenshots? Welche Agent-Skills oder MCP-Server sparen dir in genau diesem Projekt Zeit?

**Karen** untersucht dein Projekt offline, erstellt einen kompakten Stack- und Design-System-Steckbrief und sucht über einen strukturierten 4-Pass-Workflow gezielt nach passenden **GitHub-Repos, Copy-Paste-Komponenten, Design-/Interaktions-Referenzen, Agent-Skills und MCP-Servern** — agent-übergreifend für **Antigravity, Claude Code, Codex** und weitere Agents.

---

## Was neu in v2.0 ist

- **Agent-übergreifend:** Funktioniert in Antigravity, Claude Code, Codex u. a. (`/karen` oder `$karen`).
- **Tieferer Projekt-Scanner (`scripts/scan.py`):** Liest Abhängigkeiten aus Manifesten (`package.json`, `components.json`, `Package.swift`, `project.pbxproj`, `pyproject.toml`, `requirements.txt`, `pubspec.yaml`, `Cargo.toml`, `go.mod`, `build.gradle`), Deployment-Targets, UI-Surfaces/Routen und bestehende Agent-Setups (`AGENTS.md`, `CLAUDE.md`, installierte Skills, MCP-Servernamen ohne Secrets).
- **4-Pass-Discovery + kuratierte Startquellen ([`references/quellen.md`](references/quellen.md)):** Getrennte Suche für (1) Code, Repos & Komponenten, (2) Design-, Interaktions- & Website-Referenzen (inkl. gezieltem Umgang mit großen Referenz-Repos wie `21ar/open-ui`), (3) Agent-Skills & MCP-Server sowie (4) OSS-Referenzprojekte.
- **Strenge Filter statt Standard-Tipps:** Stack-Fit-Gate (keine konkurrierenden Design-Systeme mischen), Aktualitäts-Check, Anti-Boilerplate-Prüfung und kategorisierte Ausgabe (`C*`, `D*`, `S*`).

---

## Installation

Voraussetzungen: Git und Python 3.9+.

### Direkt per Skills-CLI
```sh
npx skills add jahartmann/karen
```

### Manuell (Antigravity / Codex / Claude Code)
```sh
# Antigravity / Codex (~/.agents/skills/karen)
git clone --depth 1 https://github.com/jahartmann/karen.git "$HOME/.agents/skills/karen"

# Claude Code (~/.claude/skills/karen)
git clone --depth 1 https://github.com/jahartmann/karen.git "$HOME/.claude/skills/karen"
```
*(Wenn du auf eine feste Version pinnen möchtest, ergänze `--branch v2.0.0`, sobald das Release getaggt ist.)*

---

## Nutzung

```text
/karen                                    # Kompletter Scout (Repos, Design, Skills & MCPs)
/karen design                             # Fokus: UI, Interaktionen & Website-Referenzen
/karen repos                              # Fokus: Bibliotheken, Komponenten & OSS-Referenzen
/karen skills                             # Fokus: Agent-Skills & MCP-Server
$karen Prüfe die Kalender- und Listen-Views auf passende Komponenten und Interaktions-Vorbilder.
```

Karen präsentiert dir zuerst einen **Projekt-Steckbrief** und anschließend priorisierte Treffer getrennt nach Kategorie (`C1`/`C2` Code & Komponenten, `D1`/`D2` Design & Interaktionen, `S1`/`S2` Skills & MCPs) samt Nutzen, Lizenz, Haken und nächstem Schritt. Installationen oder Code-Änderungen erfolgen erst nach deiner expliziten Freigabe.

---

## Lokaler Scanner & Tests

Der Scanner führt keinen Projektcode aus, benötigt kein Internet und liest keine Secrets aus:

```sh
python3 -I -B scripts/scan.py /pfad/zum/projekt
python3 -B tests/check.py
```

- Versteckte Build-/Fremdordner, Symlinks und Dateien mit sensiblen Namen bleiben außen vor.
- Aus MCP-Dateien (`.mcp.json`, `mcp.json`, `.cursor/mcp.json`) werden **ausschließlich Servernamen** gelesen — niemals `env`, Befehle, Header oder Tokens.
- Pro Datei liest der Scanner höchstens 512 KiB. Die Ausgabe kann lokale Pfade und Befundtitel enthalten und bleibt lokal.
- **[Peter](https://github.com/jahartmann/peter)** ist optional: Liegt `.peter/report.json` vor, berücksichtigt Karen offene Befunde und bereits gestrichene Funktionen (`completed_cuts`).

[Beide Skills bei Noventra](https://noventra-apps.de/skills/) · [MIT-Lizenz](LICENSE)
