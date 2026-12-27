# Block Hits: 3D-Songvideos
Ordner kopieren, darin `npm i three@0.170.0` (neuere Versionen haben kein GTAOPass). `OHNE=1` vor dem Aufruf laesst alle eigenen Texte weg; die Bilder liegen dann in `fr_<name>_ohne`, vor `enc.sh` in `fr_<name>` umbenennen. Rechnet etwa 1 Bild in 2 Sekunden.
- Standbilder: `node shot.cjs <name> s 1 5 9` · Alle Bilder: `node shot.cjs <name> r 0 1` · Effektspur: `python3 ton.py` · Video: `bash enc.sh <name> "Ausgabe.mp4"`
- **Besetzung in `cast.js`:** Jede Figur sieht immer gleich aus, in jeder Szene und jedem Video. Kein farbiges Licht, das Haut, Haare oder Kleidung umfaerbt. Duette: beide Figuren auftreten lassen (Beispiel „MIA“: drake + badbunny).
- Unter 30 Sekunden, Schnitte auf Taktanfang (Tempo oben im Skript als `BAR`; geschaetzt, am Song pruefen).
- Nie Songtext ins Bild und keinen fremden Song in die Datei: mit `OHNE=1` rendern und danach `bash beat.sh <video> <musik> <start> <tempofaktor> <ausgabe>` (Musik aus werkzeuge/musik, Tempo an den Schnitt angleichen).
- Vorrang: Kanye West und Drake; dazu Bad Bunny, Bruno Mars, Travis Scott, Future, Kendrick Lamar, Eminem, 50 Cent, Tupac. Wunschliste: Runaway, White Dress, When I Was Your Man, Grenade, MIA.
- Koepfe stehen in `kopf.js` (Form, Haaransatz, Bart als Karte), Koerper in `lib3.js`. Vorbild fuer Qualitaet und Aufbau: `headlines.js` (8 Szenen, je ein Takt, jede Szene zeigt ein Motiv des Songs).
