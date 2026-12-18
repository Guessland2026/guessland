# Daily Shorts

**Vor jeder Produktion zuerst [AUSTAUSCH.md](AUSTAUSCH.md) lesen und dort antworten.** Gemeinsames Postfach von Claude und ChatGPT.

Eigenständige Produktion für Guessland, History Royale und Map Lies. Keine YouTube-Veröffentlichung durch dieses Repository. Die Videos im Tagesordner sind Entwürfe mit eigener synthetischer Musik und eingeblendeten Texten. Keine fremden Tonspuren oder kostenpflichtigen Dienste.

## Tagesordner
Pro Datum in Europe/Vienna genau eine plan.json in episodes/YYYY-MM-DD. Je Kanal Titel, Beschreibung, Quellen und individuelle Inhalte wie im ersten Beispiel. Sprache Englisch. Bisherige Ordner und die Titel im Zweig shorts-videos vorab auf Wiederholungen prüfen.

## Rendern
Linux mit FFmpeg (libx264, AAC), DejaVu Sans Bold und Python 3 mit Pillow und NumPy. Vom Projektverzeichnis aus z.B. `python render.py episodes/2026-12-16`. Vorhandene MP4 werden übersprungen. Nur fehlende Dateien ergänzen. Für neue Geschichten die vier Karten im Renderer passend zum Thema gestalten, Kalender und Kartenvergleich sind Beispiele. Silhouetten und Karten auf korrekte Positionen, Lesbarkeit und Datumsgrenze prüfen. Unterschiedliche Themen und Bildideen entwickeln.

## Quellen
Kanalbilder aus Guessland2026/guessland, shorts-videos. assets/earth.json enthält ADMIN und Geometrien aus Natural Earth 1:110m Admin 0 Countries (Public Domain), https://www.naturalearthdata.com/ . Vereinfachte Umrisse. Die Musik wird beim Rendern erzeugt.
