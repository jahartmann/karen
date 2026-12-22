# Kuratierte Startquellen für Karen

Diese Liste enthält **Ausgangspunkte und Discovery-Hubs, keine festen Empfehlungen**.
Jeder Kandidat muss gegen den tatsächlichen Projekt-Stack, die Mindestversionen und
immer am Original-Repo oder auf der Original-Website geprüft werden.

---

## 1. Design-, Interaktions- & Website-Referenzen

### Reale Interaktionen & Motion
- **[21ar/open-ui](https://github.com/21ar/open-ui)**: 2.500+ aufgezeichnete App-Interaktionen, Storyboards, Swift-Snippets und `DESIGN.md`-Guides aus 500+ Apps inkl. `AI.md` und maschinenlesbarem `guides/index.json`.
  - **Pflicht-Hinweise bei Nutzung oder Empfehlung:** Das Repo ist rund **5,2 GB** groß — **niemals vollständig klonen**. Stattdessen gezielt `guides/index.json` oder einzelne `DESIGN.md`-Dateien über GitHub-API, Raw-URLs oder Sparse-Checkout abrufen. Es enthält aktuell **keine `LICENSE`-Datei** — ausschließlich als **Interaktions- und Design-Referenz** nutzen, niemals Assets oder Code-Snippets 1:1 kopieren; mögliches Entfernungs-/DMCA-Risiko transparent benennen.
- **[60fps.design](https://60fps.design)**: Kuratierte Videos echter App-Microinteractions und Übergänge.
- **[Mobbin](https://mobbin.com)** & **[Screenlane](https://screenlane.com)** & **[ScreensDesign](https://screensdesign.com)**: Vollständige Mobile-/Web-App-Flows (Onboarding, Paywalls, Settings, Empty States). Zugriff/Preise beachten.
- **[Refero](https://refero.design)**: Web-App-Screens und komplette User-Flows für SaaS- und Produkt-Interfaces.
- **Hersteller-Standards:** Apple Human Interface Guidelines & Developer Sample Code, Material Design 3 Guidelines.

### Web-, Produkt- & Designsystem-Referenzen
- **[Godly](https://godly.website)** & **[Minimal Gallery](https://minimal.gallery)** & **[Curated Design](https://curated.design)**: Hochwertige Web- und Produktseiten als Vorbild für Typografie, Layout-Rhythmus und visuelle Hierarchie.
- **[SaaS Interface](https://saasinterface.com)**: Echte Dashboards, Tabellen, Formulare und Produkt-Workflows.
- **[The Component Gallery](https://component.gallery)** & **[DesignSystems.surf](https://designsystems.surf)**: Öffentliche Design-Systeme zum Vergleich von Komponenten-Anatomie, Zuständen und Benennung.

### Icons, Schriften & Motion-Assets
- **Icons:** SF Symbols (Apple-Plattformen), [Lucide](https://lucide.dev), [Phosphor Icons](https://phosphoricons.com), [Tabler Icons](https://tabler.io/icons).
- **Typografie:** [Fontshare](https://www.fontshare.com), [Google Fonts](https://fonts.google.com).
- **Animationen:** [Rive](https://rive.app), [LottieFiles](https://lottiefiles.com).

---

## 2. UI-Komponenten, Headless Primitives & Copy-Paste-Registries

Immer nur zum **aktiven** UI-System passend vorschlagen — keine konkurrierenden Design-Systeme mischen.

- **React / Next.js / Tailwind:**
  - [shadcn/ui](https://ui.shadcn.com) (+ passende Community-Registries)
  - [21st.dev](https://21st.dev) (Tailwind/React-Komponenten-Registry)
  - [Magic UI](https://magicui.design) ([magicuidesign/magicui](https://github.com/magicuidesign/magicui))
  - [Motion Primitives](https://motion-primitives.com) & [Motion](https://motion.dev)
  - [Origin UI](https://originui.com), [Aceternity UI](https://ui.aceternity.com), [Cult UI](https://www.cult-ui.com), [Kibo UI](https://www.kibo-ui.com)
  - Headless & Accessibility: [Base UI](https://base-ui.com), [Radix UI](https://www.radix-ui.com), [React Aria](https://react-spectrum.adobe.com/react-aria/)
  - CSS/Tailwind-Schnipsel: [Uiverse](https://uiverse.io) (Qualität und A11y pro Snippet prüfen)
- **Vue / Nuxt / Svelte / Solid / Astro:**
  - [Nuxt UI](https://ui.nuxt.com), [Reka UI](https://reka-ui.com) (Vue)
  - [Bits UI](https://bits-ui.com), [Melt UI](https://www.melt-ui.com), [shadcn-svelte](https://www.shadcn-svelte.com) (Svelte)
  - [Ark UI](https://ark-ui.com), [Park UI](https://park-ui.com), [Starlight](https://starlight.astro.build)
- **Apple / SwiftUI / macOS:**
  - [Swift Package Index](https://swiftpackageindex.com)
  - Apple Developer Sample Code
  - [Point-Free](https://github.com/pointfreeco) (Architektur-, Navigation- & Test-Pakete)
  - Listen als Sprungbrett: `awesome-swift`, `awesome-swiftui` (einzelne Einträge auf Pflege prüfen)
- **Mobile (Flutter / React Native / Android):**
  - [pub.dev](https://pub.dev), `awesome-flutter`
  - [React Native Directory](https://reactnative.directory), `awesome-react-native`
  - Android Compose Samples & Google Developers Beispiele
- **Spiele (Godot / Unity / Web):**
  - [Godot Asset Library](https://godotengine.org/asset-library/asset)
  - [OpenUPM](https://openupm.com) (Unity)
  - Lizenzfreie Assets (Lizenz je Pack prüfen): [Kenney](https://kenney.nl) (CC0), [Quaternius](https://quaternius.com), [Poly Pizza](https://poly.pizza)
- **KI- & Generative-UI-Frameworks (nur bei echten KI-Oberflächen):**
  - [thesysdev/openui](https://github.com/thesysdev/openui) (MIT, `OpenUI Lang` für React, Vue, Svelte, Angular, SwiftUI, Compose & Chat-Channels)
  - [assistant-ui](https://github.com/assistant-ui/assistant-ui), [Vercel AI SDK](https://github.com/vercel/ai), [CopilotKit](https://github.com/CopilotKit/CopilotKit), [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui)

---

## 3. GitHub-Discovery & Ökosystem-Radare

Nutze `gh search repos` (wenn `gh` lokal authentifiziert ist) oder Websuche (`site:github.com`), um aktuelle, nicht offensichtliche Repos zu finden:

```sh
# Beispiel: aktive SwiftUI-Kalender-Repos der letzten 12 Monate
gh search repos "swiftui calendar" --pushed=">YYYY-MM-DD" --sort stars --limit 10

# Beispiel: aktive shadcn-/Registry-Komponenten
gh search repos --topic shadcn --pushed=">YYYY-MM-DD" --sort updated --limit 10
```

- **Nützliche Topics:** `topic:swiftui`, `topic:shadcn`, `topic:design-system`, `topic:microinteractions`, `topic:agent-skills`, `topic:mcp-server`, `topic:godot-addon`.
- **Radare:** [Best of JS](https://bestofjs.org), [OSS Insight](https://ossinsight.io), [GitHub Trending](https://github.com/trending).
- **`awesome-*`-Listen:** Nur als Einstieg verwenden. Nie blind aus einer Liste übernehmen — immer Datum des letzten Commits, Issues, Lizenz und Passung am Original-Repo prüfen.

---

## 4. Agent-Skills & MCP-Server (Entwicklungs-Hebel)

Vor Vorschlägen immer gegen `agent_setup` aus `scan.py` abgleichen, damit keine bereits installierten Skills oder MCPs doppelt genannt werden.

- **Agent-Skills:**
  - [skills.sh](https://skills.sh) & [agentskills.io](https://agentskills.io)
  - Offizielle Skill-Repos: [anthropics/skills](https://github.com/anthropics/skills), [openai/skills](https://github.com/openai/skills), [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)
  - Kuratierte Sammlungen (einzeln sicherheitsprüfen): `awesome-agent-skills`, `awesome-claude-skills`
- **MCP-Server:**
  - [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
  - [Smithery](https://smithery.ai) & [Glama MCP](https://glama.ai/mcp/servers)
  - Stack-spezifische MCPs (nur wenn im Projekt sinnvoll): z. B. Context7 (aktuelle Framework-Doku), Figma, Playwright, Supabase, Xcode, Unity.

---

## 5. X & Communities (nur Signalquelle)

X (`site:x.com`), Reddit, Hacker News, Discord-Zusammenfassungen und Konferenz-Talks liefern oft früh Hinweise auf neue Repos, Demos und Design-Seiten.

- **Wichtig:** Likes, Retweets und Demo-Clips sind **kein Qualitätsbeleg**. Immer bis zum Original-Repo, zur Dokumentation oder zur echten Website weiterverfolgen und dort Lizenz, Code-Status und Passung prüfen.
- Wenn X nicht erreichbar oder unergiebig ist, kurz im Bericht vermerken und über GitHub-Diskussionen, Maintainer-Blogs und die Hubs oben weiterrecherchieren.
