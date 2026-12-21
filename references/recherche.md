# Von einer Funktion zum passenden Helfer

## Suche pro Bereich

Formuliere pro Nutzeraufgabe eine neutrale Suchanfrage mit öffentlich bekannten
Technologien, Plattform, Versionsgrenze und gewünschter Wirkung. Keine internen
Namen, Pfade, Texte, Screenshots, Fehlermeldungen mit Nutzerdaten oder Code hochladen.
Lokale Scan-Ausgaben bleiben lokal. Verwende englische Fachbegriffe und bei Bedarf
weitere Sprachen. Variiere Suchbegriffe nach den ersten Funden.

1. Prüfe zuerst native Möglichkeiten und offizielle Beispiele. Vergleiche pro Bereich
   mindestens einen unabhängigen Suchweg. Bei einer Lücke getrennt nach Agent-Skills,
   fertigen Komponenten, Beispielprojekten und Lösungsartikeln suchen. Vergleiche bei
   tragenden Entscheidungen mehrere reale Kandidaten, falls verfügbar.
2. Nutze über den Lauf hinweg Websuche, GitHub (Code, Releases, Issues, Diskussionen),
   einschlägige Verzeichnisse wie skills.sh, Swift Package Index, npm oder pub.dev,
   X (auch über site:x.com), Fachforen, Reddit, Hacker News, Konferenzen und Blogs.
   Suche bei X nach Autoren, Demos und Projektlinks. Prüfe Hinweise am Original.
   Ist X gesperrt oder unergiebig, vermerke das und suche bei Maintainern und in
   Diskussionen weiter. Weder Suchsnippet noch Likes zählen als Prüfung.
   Nutze find-skills optional für weitere Suchbegriffe und Kataloge. Keine fremden
   CLI-Pakete zur Recherche ausführen.
3. Für Oberflächen je wichtigen Screen getrennt nach visuellen Vorbildern, Designkits
   und verwendbaren Komponenten suchen. Prüfe Hersteller-Kits, Figma Community,
   Mobbin, öffentliche Designsysteme und native Komponentenbibliotheken. Unterscheide
   Screenshot, editierbare Vorlage und produktionsfähigen Code. Prüfe Nutzungsrechte,
   Preis, Plattform, Eingabearten, Größenklassen, Kontrast, Textskalierung und Zustände.
   Bei generischem KI-Design konkrete Schwäche belegen (z. B. gleich gewichtete Karten
   verdecken die Hauptaktion). Suche gezielt nach Hierarchie, Typografie, Navigation,
   Bewegung und passenden Interaktionsmustern. Keine pauschale Stilkur verordnen.
4. Vertiefe widersprüchliche, alte oder nur beworbene Treffer mit Changelog,
   Problemberichten und Alternativen. Schließe einen Bereich erst ab, wenn Nutzen
   und Grenzen belegbar sind oder die erfolglosen Suchwege feststehen. Bei fehlendem
   Netzzugriff nur lokale Ergebnisse als solche nennen. Recherche nicht vortäuschen.

## Prüfen

- Passt der Helfer zur konkreten Aufgabe und zum Zielsystem? Welche eigene Lösung
  ersetzt oder ergänzt er? Wenn Bordmittel genügen, diese empfehlen.
- Prüfe am Original Version, Mindestplattform, letzte relevante Pflege, offene
  Probleme, Tests, Beispiele, Lizenzdatei, mögliche laufende Kosten und Abhängigkeiten.
  Sterne allein belegen keine Qualität. Unbekanntes offen lassen.
- Lies bei Skills SKILL.md, referenzierte Anweisungen und ausführbare Teile. Prüfe auf
  fremde Downloads, Telemetrie, Datenzugriffe, Shell-Hooks und Konflikte mit vorhandenen
  Skills. Bei unklarer Herkunft, riskanten Rechten, ungeklärter Lizenz für die geplante
  Nutzung oder unpassender Plattform keine Installation empfehlen.
- Ordne nach nachgewiesenem Zusatznutzen, Passung und Wartungsaufwand. Fasse Forks
  und Mehrfachlistungen zusammen. Kennzeichne den Unterschied zwischen laut Dokumentation
  kompatibel und praktisch am Projekt erprobt. Nenne beim Favoriten den wichtigsten
  Grund, der gegen die nächstbeste Alternative spricht.

## Beispiele für Suchrichtungen, keine festen Empfehlungen

- SwiftUI-Kalender mit mehrtägiger Auswahl: Apple-Beispiele und DatePicker-Grenzen prüfen.
  Suche nach „SwiftUI date range selection VoiceOver“, „calendar SwiftUI Package.swift“
  und „iOS date range picker Figma“. Vergleiche Bedienbarkeit und Betriebssystemversion.
- Web-Dashboard mit großen Tabellen: „accessible data grid keyboard virtualization“
  plus tatsächliches Framework. Vergleiche ein natives Tabellenmuster, Komponenten
  und Testwerkzeuge. Kein React-Paket für ein reines Server-Template voraussetzen.
- Godot-Spiel: Bei einem belegten Problem mit der Wiederaufnahme nach App-Wechsel
  nach Lifecycle-Callbacks der genauen Engine-Version, Save-Systemen und mobilen
  Testfällen suchen. Keine Login-Lösung aus dem Genre ableiten.
