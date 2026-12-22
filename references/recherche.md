# Recherche, Auswahl & Qualitäts-Gates

Lies vor der ersten Suche auch [quellen.md](quellen.md). Alle Suchanfragen bleiben
**strikt privat**: keine internen Projektnamen, lokalen Pfade, Kundentexte, Screenshots,
Fehlermeldungen mit Nutzerdaten oder Quellcode-Ausschnitte in externe Suchen geben.
Scan-Ausgaben bleiben lokal. Nutze englische Fachbegriffe und bei Bedarf weitere Sprachen.

---

## Schritt 0: Projekt-Steckbrief (Pflicht vor der ersten Suche)

Erstelle intern aus `scan.py`, Code und (falls vorhanden) Screens einen knappen Steckbrief:

- **Produkttyp & Zielgruppe:** App, Spiel, Website, CLI, Library oder Monorepo + Hauptnutzen.
- **Plattformen & Mindestversionen:** aus `deployment_targets` / Manifesten (z. B. iOS 17.0+, macOS 15.0+, Next.js 15 / React 19 / Tailwind v4).
- **Aktives UI-/Design-System:** aus `stack_profile.design_system` & `shadcn` (z. B. Tailwind + shadcn/ui + Radix + Lucide, oder natives SwiftUI).
- **Bestehende Kern-Libs, KI-Stack & Tests:** aus `dependencies`, `stack_profile.ai_stack`, `stack_profile.testing`.
- **Vorhandene Agent-Ausstattung:** `agent_setup` (`instruction_files`, `installed_skills`, `mcp_servers`), um Duplikate zu vermeiden.
- **3–6 konkrete Hebel-Bereiche:** Wo würden externe Repos, Komponenten, Design-Referenzen oder Skills *dieses* Projekt messbar besser machen (Kern-UX, komplexe fehlende UI-Bausteine, visueller Feinschliff/Motion, Daten/Sync/Performance, Dev-/Test-Workflow)?

---

## Schritt 1: 4-Pass-Discovery-Workflow

Arbeite alle zum Modus passenden Pässe ab (im Standard-Lauf alle vier). Variiere Suchbegriffe nach den ersten Treffern, statt nach einer flachen Query aufzuhören.

### Pass A — Code, GitHub-Repos & Copy-Paste-Komponenten
- Suche gezielt je Hebel-Bereich nach Bibliotheken, Copy-Paste-Registries und aktiven GitHub-Repos.
- Kombiniere Problem-Queries mit GitHub-Discovery (`gh search repos` oder `site:github.com`, Aktualitätsfilter `pushed:>YYYY-MM-DD`, passende Topics aus [quellen.md](quellen.md)).
- Vergleiche bei tragenden Entscheidungen mindestens zwei reale Kandidaten und prüfe native Plattform-APIs parallel (nicht vorab als einzige Antwort).

### Pass B — Design-, Interaktions- & Website-Referenzen
- Suche für die wichtigsten `surfaces` / Screens getrennt nach:
  - **Interaktions- & Motion-Vorbildern** (z. B. [21ar/open-ui](https://github.com/21ar/open-ui) gezielt über `guides/index.json` / einzelne `DESIGN.md`, `60fps.design`, `mobbin.com`, `refero.design`).
  - **Visuellen Produkt-/Website-Referenzen & Design-Systemen** (`godly.website`, `minimal.gallery`, `saasinterface.com`, `component.gallery`, Hersteller-Kits).
- Prüfe bei jedem empfohlenen Vorbild konkret, welche UI-/UX-Schwäche oder Chance es adressiert (Hierarchie, Hauptaktion, Leerzustände, Übergänge, Gesten-Commit/Cancel, Dark Mode, Kontrast, Textskalierung, Reduced Motion). Keine pauschale Stilkur.

### Pass C — Agent-Skills & MCP-Server
- Prüfe anhand von Stack und Hebel-Bereichen, welche Skills oder MCP-Server die Entwicklung, das Testing oder die Doku-Qualität deutlich verbessern.
- Gleiche gegen `agent_setup` ab — nichts vorschlagen, was schon installiert ist.
- Fremde Skill-CLIs nicht blind zur Recherche ausführen.

### Pass D — OSS-Referenzprojekte
- Bei komplexen Architektur-, Sync-, Editor-, Canvas- oder UX-Fragen nach 1–2 realen Open-Source-Projekten suchen, die das Problem im gleichen Stack sauber gelöst haben.

---

## Schritt 2: Harte Passungs-, Aktualitäts- & Mehrwert-Prüfung

### 1. Stack-Fit-Gate (harter Ausschluss)
- **Keine Design-System-Kollisionen:** Kein MUI, Chakra oder Bootstrap in ein Tailwind+shadcn-Projekt; keine UIKit-Altlasten in ein reines modernes SwiftUI-Projekt; kein React-Paket in Vue, Svelte oder reine Server-Templates.
- **Versionsgrenzen prüfen:** Major-Versionen und Mindest-OS gegen den Steckbrief abgleichen (z. B. Tailwind v4, React 19, Swift 6, Godot 4.x, iOS/macOS Deployment Target).

### 2. Aktualitäts- & Wartungs-Gate
- Prüfe am Original: letzter relevanter Commit/Release, offene Blocker-Issues, Tests, Doku und Abhängigkeitsgewicht.
- Verwaiste Repos (>18–24 Monate ohne Pflege bei schnelllebigen Frameworks) aussortieren oder nur bei stabilen, abgeschlossenen Micro-Libs ausdrücklich begründet nennen.
- Sterne allein belegen keine Qualität. Forks und Mehrfachlistungen zusammenfassen.

### 3. Anti-Boilerplate- & Anti-Bordmittel-Bias
- Wenn native Bordmittel klar ausreichen, **kurz unter „Abgedeckt“ abhaken** (inkl. konkreter API, falls leicht zu übersehen) — aber **niemals** als Ausrede nutzen, um starke Design-Referenzen, Copy-Paste-Bausteine oder hilfreiche Dev-Skills wegzulassen.
- Keine trivialen Standard-Tipps auflisten, die das Projekt schon verwendet oder die ohne Kontext-Bezug aus dem Bauch kommen.
- **Projekt-Hebel-Test:** Jeder Treffer in den Top-Empfehlungen muss in einem konkreten Satz zeigen, wie er *genau dieses Projekt* gegenüber dem Bestand verbessert.

### 4. Lizenz-, Sicherheits- & Größen-Prüfung (nach Typ getrennt)
- **Code / Pakete / Copy-Paste-Komponenten:** Lizenzdatei, laufende Kosten, Abhängigkeiten, Pflegezustand. Unklare Lizenz -> nicht für produktive Code-Übernahme empfehlen.
- **Agent-Skills & MCP-Server:** `SKILL.md`, referenzierte Anweisungen und ausführbare Skripte vor einer Installationsempfehlung lesen. Auf Telemetrie, Fremd-Downloads, Shell-Hooks, unnötige Dateizugriffe und Konflikte mit bestehenden Skills prüfen. Bei unklarer Herkunft oder riskanten Rechten keine Installation empfehlen.
- **Reine Design-, Interaktions- & Website-Referenzen:** Dürfen auch ohne Open-Source-Lizenz (z. B. `21ar/open-ui`, `60fps.design`, `mobbin.com`) empfohlen werden, **sofern** sie klar als *„Nur Referenz / Inspiration — kein Code- oder Asset-Copy“* markiert sind. Bei sehr großen Repos (z. B. **`21ar/open-ui`, ~5,2 GB, keine `LICENSE`-Datei**) immer beide Pflicht-Hinweise nennen: niemals komplett klonen (nur gezielt `guides/index.json` / einzelne `DESIGN.md` abrufen) und keine Assets/Snippets 1:1 übernehmen; mögliches DMCA-/Entfernungsrisiko erwähnen.

Bei fehlendem Netzzugriff nur lokale Ergebnisse ausgeben und Recherche nicht vortäuschen.

---

## Beispiele für gute Suchrichtungen

- **SwiftUI-/iOS-App mit Onboarding & Karten-Karussell:**
  - *Pass A:* `gh search repos "swiftui carousel onboarding" --pushed=">..."`, `swiftpackageindex.com` nach iOS-17+/18+-Komponenten.
  - *Pass B:* `21ar/open-ui` → `guides/index.json` nach `Carousel`/`Onboarding`/`Swipe`, Abgleich auf `60fps.design` (Commit/Cancel, Reduced Motion, VoiceOver).
  - *Pass C:* Aktuelle SwiftUI-/Xcode-Skills oder MCP-Server prüfen (nur wenn nicht bereits in `agent_setup`).
- **Next.js + Tailwind v4 + shadcn/ui Dashboard mit großen Tabellen:**
  - *Pass A:* `tanstack table virtualized shadcn`, `21st.dev` / `kibo-ui` / `originui` für komplexe Tabellen-, Filter- und Command-Palette-Bausteine.
  - *Pass B:* `saasinterface.com` & `refero.design` für Dichte, Leerzustände, Filter-Hierarchie und Tastaturbedienung.
  - *Pass C:* Playwright-/Accessibility-Skill oder Context7-MCP, falls noch nicht vorhanden.
- **Godot-4-Spiel mit Touch-Steuerung & Pause/Resume:**
  - *Pass A:* Godot Asset Library & GitHub (`topic:godot-addon`, `godot 4 save system`, `pushed:>YYYY-MM-DD`).
  - *Pass B:* UI-/Feedback-Vorbilder auf `60fps.design` (HUD-Lesbarkeit, Safe Areas, Pause-Overlays) und CC0-Asset-Packs auf `kenney.nl`.
  - *Pass D:* Reales Open-Source-Godot-4-Beispiel für Lifecycle-/Pause-Handling auf Mobile.
