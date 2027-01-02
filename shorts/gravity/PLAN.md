# Gravity Check (neuer Name für den Kanal „Old Man Videos“)
Stand 1.1.2027. Adrian: Name, Ideen und Inhalt Claude überlassen, 4 Uploads pro Tag, Ziel viral. Plätze (Wien): 13:00, 17:00, 20:00, 23:00.

**Konzept:** Verblüffende 3D-Experimente mit echter Physik, Englisch, 15 bis 22 Sekunden. Testpilot „Newt“ (orangefarbener Anzug) ist die feste Figur. Claim: „Mind-blowing experiments. Real physics.“
**Regeln**
- Jedes Video beantwortet eine andere Frage. Nie dieselbe Szene nur mit neuen Zahlen: YouTube schließt Wiederholungen mit wenig Unterschied von der Monetarisierung aus (support.google.com/youtube/answer/1311392).
- **Hook ist Pflicht (Adrian, 2.1.2027: jedes Video braucht eine catchy Hook).** Erster Satz höchstens 12 Wörter, mit „you“, „this“ oder einer Wette, und eine Behauptung, die man kaum glaubt und die das Video wirklich einlöst. Das spektakulärste Bild kommt in Sekunde 1 als Vorgeschmack (Vorlage: jump.js mit `PRE`), danach die Erklärung, ganz am Schluss die Auflösung. Vor dem Bauen 5 Hooks aufschreiben, den stärksten nehmen und hier notieren. Verboten: „Did you know“, Begrüßung, Logo, Vorspann.
- **Immer der gleiche Einstieg (Adrian, 2.1.2027: „es soll immer die gleiche Hook haben“, eine beliebte Shorts-Reihe, in der Dinge erklärt und veranschaulicht werden):** jedes Video beginnt gleich aufgebaut, damit man die Reihe sofort erkennt: Sekunde 0 bis 1 das spektakulärste Bild mit Newt oder dem Versuch in Bewegung, oben zweizeiliger Text (Zeile 1 weiß, Zeile 2 groß und gelb), dazu dieselbe Stimme mit dem Hook-Satz. Der Aufbau ist immer gleich, die Behauptung und die Szene sind jedes Mal neu.
- Bisherige Hooks: „Jump on this comet, and you never come back down.“ · „This tiny domino can topple one taller than a skyscraper.“ · „Fold this paper forty two times, and you leave the planet.“ · „Pick a planet. Which ball lands first?“ · „Jump into this hole, and you fall through the whole planet.“ · „Drop Mount Everest in here, and it completely disappears.“ · „Walk to the Sun, and you arrive in three thousand years.“ · „Every human on Earth fits inside this one box.“
- **Qualität (Minimum = die vier Startvideos):** pro Satz ein neues Bild oder harter Kameraschnitt, mindestens 3 Nahaufnahmen, echte Oberflächen (tex.py), Glanz und Schatten, Randabdunklung `rand()`, Wort-Untertitel mit 1 bis 3 Wörtern (`UT.y`, letztes Wort gelb), 18 bis 35 Sekunden. Danach höchstens 3 s Schluss mit Frage.
- Alle Zahlen rechnen oder an seriöser Quelle prüfen. Vereinfachungen klein unten nennen.
- Sprecherstimme: kostenlos mit Kokoro (say.py, Stimme `am_michael`, Tempo 1.12), nie Musik unter der Stimme, kurze Sätze genau auf den Bildmoment (stimme.json, dann `python3 stimme.py <film>`: erzeugt Ton und Untertitel; erst danach rendern). Kokoro ist Open Source (Apache 2.0) und kostenlos, auch kommerziell.
- Lieber 2 gute als 4 schwache Videos am Tag. Urteil je Serie ab 3 Videos und 7 Tagen.

**Wiedergabedauer und neue Ideen (Adrian, 2.1.2027: das Endprodukt soll maximal gut ankommen; immer wieder spannende Themen suchen, die man sich länger ansieht)**
- Ziel ist, dass möglichst viele bis zum Ende schauen. Vor dem Bauen prüfen: Welche Frage bleibt bis zum Schluss offen? Kommt alle 2 bis 3 Sekunden etwas Neues? Steigert es sich? Führt das Ende möglichst nahtlos zum Anfang zurück? Fehlt eins davon, Idee umbauen oder weglassen.
- Mindestens zweimal pro Woche (mittwochs und sonntags) im Internet nachsehen, welche Physik-, Weltraum-, Größen- und „Was wäre wenn“-Themen gerade gut laufen (höchstens 10 Seiten). Mindestens 5 neue Ideen mit Hook-Satz und Auflösung unten ergänzen, schwache streichen. Nur Themen und Mechanik als Anregung nehmen, nie fremde Videos nachbauen.
- Vor jedem Bau die offenen Ideen vergleichen und die spannendsten zuerst nehmen, nicht stur der Reihe nach.
- Sobald Zahlen da sind, zählt zuerst der angesehene Anteil, dann die Aufrufe. Beste Themen als neue Folge mit anderer Frage weiterführen.

**Serien und nächste Themen** (Fakten vor dem Bauen prüfen)
1. Andere Welten: Regen auf anderen Planeten · Basketball-Wurf auf dem Mond · Wie weit fliegt ein Golfball auf dem Mars? · Auto bremst auf Eis, Erde und Mond · Wie schwer wärst du auf jedem Planeten? · Pendel auf 5 Welten
2. Zahlen, die explodieren: Reiskörner auf dem Schachbrett · 1 Cent 30 Tage verdoppeln · Million gegen Milliarde in Sekunden · Wie oft kann man Karten mischen? · Seerosen-Teich am Tag 29
3. Geschwindigkeit: Schnecke bis Licht · Schall gegen Gewehrkugel gegen Blitz · ISS gegen Jet über Europa · Licht einmal um die Erde
4. Passt das? (Größen, fast wie der Wunsch vom 23.12.): Wie viele Monde passen in die Erde? · größter Dino gegen Bus · Neutronenstern über einer Stadt
5. Was passiert, wenn: Münze vom Wolkenkratzer · Erde hört auf sich zu drehen · Feder gegen Hammer ohne Luft · Kugel gegen Kugel im Trichter, wer kommt zuerst?

**Neue Ideen mit Hook (2.1.2027)**
- „This coin cannot kill you, even from the Empire State Building.“ Auflösung: Die Luft bremst sie auf Endgeschwindigkeit (vorher prüfen).
- „A teaspoon of this star weighs more than every car on Earth.“ Auflösung: Neutronenstern-Materie gegen alle Autos (rechnen).
- „Nobody in history ever shuffled the cards like you just did.“ Auflösung: 52! gegen Sekunden seit dem Urknall.
- „Stand here, and the sunset never ends.“ Auflösung: am Pol bzw. mit 1.670 km/h am Äquator nach Westen mitlaufen.
- „This golf shot goes around the whole Moon.“ Auflösung: nötig sind rund 1,7 km/s, ein Profi schafft nur einen Bruchteil.
- „One of these balls never stops bouncing.“ Auflösung: gleicher Ball auf verschiedenen Welten und Böden.

**Erledigt:** jump, domino, paper, drop (1.1.) · tunnel, trench, sunwalk, cube (2.1.). Schreibweise der Serien: tunnel = 5, trench = 4, sunwalk = 3, cube = 4.

**Warteschlange:** queue.json (eigene Datei, nicht youtube_queue.json). Kanal einrichten und hochladen macht die Mac-Aufgabe.
**Markt (2.1.2027):** Physik ist bei den trendenden Shorts eine der stärksten Nischen (Median 9,07 Mio., 24 Videos, 21.12. bis 1.1., veedio.co, alle Kanalgrößen). Größter 3D-Shorts-Kanal: Median 35 Sekunden (vidIQ, Dez. 2026). 13 von 13 untersuchten Shorts mit durchgehenden kurzen Untertiteln (writepanda, kleine Stichprobe). Kein Beleg, dass ein Stil allein Erfolg bringt: nach 7 Tagen eigene Zahlen entscheiden lassen.
**Werkzeug:** shorts/werkzeuge/gravity nach /home/claude/grav kopieren, `npm i three@0.170.0`. Standbilder `bash bl.sh <name> 0 2 5`, Rendern und Ton `bash alle.sh "<name> <Musik z. B. 5A> 0"`. Texturen: `python3 tex.py` (braucht basemap aus setup.sh). say.py braucht `pip install kokoro-onnx` und unter /home/claude/tts die Dateien k.onnx (kokoro-v1.0.onnx) und v.bin (voices-v1.0.bin) aus github.com/thewh1teagle/kokoro-onnx/releases, Tag model-files-v1.0. mux.py nutzt v2.py aus /home/claude/prod (setup.sh).

**Verbesserungen an den gemeinsamen Dateien**
- 2.1.2027: `kino()` (weiches Leuchten, mehr Kontrast und Farbe, nach jedem `zeig()` aufrufen), `satz(t,D)`/`SATZ` (Schnitte hängen automatisch an den gesprochenen Sätzen, stimme.py schreibt zeit_<film>.json), Pausen in stimme.json als Text wie "+.5", `titel()` (einheitlicher zweizeiliger Kopf), `leiste()` (Messleiste rechts), `staub()` (Schnee, Blasen, Funken), `mitte()` (Newt um die Körpermitte drehen). Neue Datei figuren.js: Pinguin, Auto, Jet, Raumsonde, Eiffelturm, Menschenmenge, Würfel-Newt, Lichtstrahl. Vorlagen mit dem neuen Look: tunnel.js, trench.js, sunwalk.js, cube.js.
- Rendern nacheinander: `bash reihe.sh "trench 4B 0" "sunwalk 3A 0"`. Solange gerendert wird, g.js, figuren.js und den laufenden Film nicht ändern (sie werden alle 70 Bilder neu geladen).
- Beschriftungen (`pille`) nie über y = 490, sonst liegen sie auf dem Titel; Messleiste rechts freihalten.

**Kanal (eingerichtet am 2.1.2027):** heißt auf YouTube **GravityCheck3D** (@gravitycheck3d, UC8IH-E8db7rfv-Ysdr127Ng), weil YouTube „Gravity Check“ und „Gravity Check 3D“ als Kanalnamen ablehnt. Banner und Videos behalten den Schriftzug „Gravity Check“.
**Hochladen, Erfahrungen:** Den Kanal direkt in studio.youtube.com wechseln (Profilbild → Konto wechseln); ein Wechsel auf youtube.com wirkt in Studio nicht. Vor jeder Änderung den Kanalnamen prüfen. Uhrzeit per JavaScript setzen (Feld fokussieren, setSelectionRange über alles, insertText, Enter, blur) und danach ansehen, Tippen ergab einmal 00:17 statt 17:00. Nachtrag 2.1.2027: Per JavaScript gesetzt zeigte das Feld 13:00, gespeichert wurde 00:00. Verlässlich: ins Uhrzeitfeld klicken und den Eintrag in der Auswahlliste anklicken, danach die gespeicherte Uhrzeit auf der Bearbeitungsseite des Videos nachlesen. Tags nach dem Einfügen mit Enter bestätigen. Nach dem Einplanen in queue.json je Video „video“ (ID) und „geplant“ eintragen.
- **Hype-Videos zuordnen (Adrian, 2.1.2027, geht vor „nr“ in der Aufgabe):** Er zählt je Kanal 1, 2, 3. Immer über Kanal + Feld `upload_titel` in shorts/hype/plan.json zuordnen (Hype 1 auf Guessland = Nr. 21), nur status „gebaut“ und nur, wenn die Länge 50 bis 58 Sekunden ist. Hat er noch den alten Titel benutzt („Hype 21“, „Hype 47“), gilt die Nummer nr. Pluto-Videos (reihe „pluto“) zählen nicht zur Grenze von 2 pro Tag.
- **Zwischenstand 2.1.2027 abends (Mac war mitten im Lauf weg, noch nichts eingeplant oder geändert):** Adrian nutzt statt „Hype 1“ auch den Kanalnamen mit Nummer. Auf Guessland liegen privat ohne Termin „guessland 1“ (lBcfFjZ98Jc, 0:53) = Nr. 21, am Bild geprüft, und „guessalnd 2“ (p81V7hQjmck, 0:52) = vermutlich Nr. 25, Bild vor dem Einplanen noch vergleichen (Waschbär mit Äquator). Map Lies: am 2.1. kein Hype-Video da. History Royale und GravityCheck3D noch nicht nachgesehen.
