# Erklärvideos und Duelle mit Stimme (3D)
Gebaut am 2.1.2027: 9 Erklärvideos (Guessland, History Royale, Map Lies) und 3 sinnlose Duelle. Regeln: shorts/PLAN.md „Sprecherstimme testen“ und „Sinnlose Duelle“.

**Einrichten:** `bash shorts/werkzeuge/setup.sh`, Stimme nach /home/claude/tts (shorts/gravity/PLAN.md), dann `bash shorts/werkzeuge/erklaer/einrichten.sh`. Gearbeitet wird in /home/claude/erk.

**Ein neues Video:**
1. `texte.py`: `film(name, kanal, bilder je sekunde, (szene, [Zeilen]), …)`, `*Wort*` = gelb und größer. Zeile als Tupel: `('N', Text, {'pause':.3, 'sprich':'andere Aussprache'})`, M = Maschine. Dann `python3 texte.py && python3 stimme.py name`.
2. **Immer gegenhören:** `python3 hoer.py name` (sherpa-onnx, Modell whisper-tiny.en) und bei Zahlen die Lautschrift prüfen. Kokoro liest Jahre als „one thousand five hundred …“ und „lives“ als „laivz“: in `stimme.py` unter `JZ` und `sprech()` ergänzen.
3. `name.js` schreiben (Vorlagen: Karte `reno_la.js`, Figuren `tanzplage.js`, Duell `duell_hasen.js`). Je Szene `s` (3D-Szene), `f(u,t,M,d,S)` (Bewegung, Kamera), `ueber(u,t,S,d)` (Schrift). `ab(S,k)`/`bis(S,k)` = Beginn/Ende der Zeile k.
4. Ansehen: `bash b.sh name m .1,.5,.9` oder `bash b.sh name s 1 5.2` → bl_name.jpg.
5. Bauen: `bash bau.sh name`, mehrere: `bash los.sh name` und `reihe.sh` (zwei Läufer = höchstens 2 gleichzeitig, rund 12 bis 25 Minuten je Film).

**Feste Stimmen (nicht wechseln):** History Royale `bm_george`, Guessland `af_heart`, Map Lies `am_puck`. Nie Musik unter der Stimme, nur leise selbst gerechnete Geräusche (`ton.py`).

**Dateien:** e.js (Filmkern, Schrift, `karte()` = Reliefkarte mit erhabenen Ländern, Linien, Schildern) · karten.py (neue Karte: Eintrag in `K`) · requisit.js (Dampfer, Wasserfall, Auto, Stadt, kleine Leute, Flieger, Kompass) · leute.js (`mensch()` mit Hüten, Bärten und Kleidern, Hasen bis 3.000 Stück, Vasa, Katapult, Fachwerkhaus, Kalenderblatt, Tor, Ball).

**Erfahrungen:** Im Hochformat ist das Bild schmal, darum Karten mit Abstand ab 16 zeigen oder schräg stellen (Maine: Blick von Westen). Oben liegt bis y 480 der Titel: Wichtiges tiefer ins Bild. Keine dunklen Flächen direkt an der Kamera.
