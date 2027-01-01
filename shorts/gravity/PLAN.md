# Gravity Check (neuer Name für den Kanal „Old Man Videos“)
Stand 1.1.2027. Adrian: Name, Ideen und Inhalt Claude überlassen, 4 Uploads pro Tag, Ziel viral. Plätze (Wien): 13:00, 17:00, 20:00, 23:00.

**Konzept:** Verblüffende 3D-Experimente mit echter Physik, Englisch, 15 bis 22 Sekunden. Testpilot „Newt“ (orangefarbener Anzug) ist die feste Figur. Claim: „Mind-blowing experiments. Real physics.“
**Regeln**
- Jedes Video beantwortet eine andere Frage. Nie dieselbe Szene nur mit neuen Zahlen: YouTube schließt Wiederholungen mit wenig Unterschied von der Monetarisierung aus (support.google.com/youtube/answer/1311392).
- Erstes Bild: Frage groß im Bild, Bewegung ab 1,2 s. Auflösung erst am Schluss, danach höchstens 3 s.
- Alle Zahlen rechnen oder an seriöser Quelle prüfen. Vereinfachungen klein unten nennen.
- Sprecherstimme: kostenlos mit Kokoro (say.py, Stimme `am_michael`, Tempo 1.12), nie Musik unter der Stimme, kurze Sätze genau auf den Bildmoment (stimme.json).
- Lieber 2 gute als 4 schwache Videos am Tag. Urteil je Serie ab 3 Videos und 7 Tagen.

**Serien und nächste Themen** (Fakten vor dem Bauen prüfen)
1. Andere Welten: Regen auf anderen Planeten · Basketball-Wurf auf dem Mond · Wie weit fliegt ein Golfball auf dem Mars? · Auto bremst auf Eis, Erde und Mond · Wie schwer wärst du auf jedem Planeten? · Pendel auf 5 Welten
2. Zahlen, die explodieren: Reiskörner auf dem Schachbrett · 1 Cent 30 Tage verdoppeln · Million gegen Milliarde in Sekunden · Wie oft kann man Karten mischen? · Seerosen-Teich am Tag 29
3. Geschwindigkeit: Schnecke bis Licht · Wie lange zur Sonne zu Fuß, im Auto, im Flugzeug? · Schall gegen Gewehrkugel gegen Blitz · ISS gegen Jet über Europa · Licht einmal um die Erde
4. Passt das? (Größen, fast wie der Wunsch vom 23.12.): Wie viele Monde passen in die Erde? · Mariannengraben gegen Everest · größter Dino gegen Bus · Alle Menschen in einem Würfel · Neutronenstern über einer Stadt
5. Was passiert, wenn: Tunnel durch die Erde · Münze vom Wolkenkratzer · Erde hört auf sich zu drehen · Feder gegen Hammer ohne Luft · Kugel gegen Kugel im Trichter, wer kommt zuerst?

**Fertige Videos:** drop.mp4, jump.mp4, domino.mp4, paper.mp4. Titel und Texte: start.json (absichtlich NICHT in youtube_queue.json, bis der Kanal verbunden ist).
**Werkzeug:** shorts/werkzeuge/gravity nach /home/claude/grav kopieren, `npm i three@0.170.0`. Standbilder `bash bl.sh <name> 0 2 5`, Rendern und Ton `bash alle.sh "<name> <Musik z. B. 5A> 0"`. say.py braucht `pip install kokoro-onnx` und unter /home/claude/tts die Dateien k.onnx (kokoro-v1.0.onnx) und v.bin (voices-v1.0.bin) aus github.com/thewh1teagle/kokoro-onnx/releases, Tag model-files-v1.0. mux.py nutzt v2.py aus /home/claude/prod (setup.sh).
