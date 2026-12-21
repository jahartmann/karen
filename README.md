![Karen · Project Scout](assets/banner.svg)

Deutsch · [English](README.en.md)

# Karen für Codex

Welche Bibliothek lohnt sich für die Kalenderansicht? Gibt es ein passendes Design-Kit? Karen untersucht dein Projekt und sucht je Funktion nach Skills, Repos, Komponenten und Beispielen. Sie vergleicht die Funde mit dem, was du schon einsetzt.

## Installation

Du brauchst Git, Python 3.9 oder neuer und Codex. Führe im Terminal aus, wenn der Zielordner noch frei ist.

```sh
git clone --branch v1.0.0 --depth 1 https://github.com/jahartmann/karen.git "${CODEX_HOME:-$HOME/.codex}/skills/karen"
```

Starte Codex neu, öffne dein Projekt und schreibe zum Beispiel

> $karen Prüfe die App. Welche Helfer gibt es für die Kalenderansicht und barrierefreie Bedienung?

Karen zeigt zunächst bis zu fünf Empfehlungen mit Quelle, Nutzen und Nachteilen. Wähle anschließend gezielt aus, was du installieren möchtest. Änderungen an deiner App benötigen eine eigene Freigabe.

## Was wird geprüft?

Der lokale Scanner sucht nach Hinweisen in Dateinamen und Quelltexten. Du kannst ihn auch separat aus dem geklonten Ordner starten.

```sh
python3 -I -B scripts/scan.py /pfad/zum/projekt
python3 -B tests/check.py
```

Er führt keinen Projektcode aus und hat keinen Netzwerkzugriff nötig. Die Ausgabe kann lokale Pfade und Befundtitel enthalten. Versteckte Ordner, viele Build-Verzeichnisse und unbekannte Dateitypen bleiben außen vor. Pro Datei liest er höchstens 512 KiB. Begriffe in Beispielen können Fehlalarme auslösen.

Codex prüft die Hinweise im Kontext, nutzt verfügbare Testumgebungen und recherchiert mit allgemeinen Suchbegriffen im Web. Dafür braucht der Agent Webzugriff. Die Skill-Anweisungen schließen private Projektdetails aus Suchanfragen aus. Ohne Netz oder laufende App weist Karen die Grenzen aus.

[Peter](https://github.com/jahartmann/peter) ist optional. Liegt ein Bericht unter `.peter/report.json`, berücksichtigt Karen offene Befunde und bereits gestrichene Funktionen.

[Beide Skills bei Noventra](https://noventra-apps.de/skills/) · [MIT-Lizenz](LICENSE)
