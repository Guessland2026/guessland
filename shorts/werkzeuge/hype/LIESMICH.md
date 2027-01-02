# Hype-Werkzeug (3D-Spielzeugfiguren, „You're so cooked that …")
Regeln: shorts/PLAN.md „Hype-Videos mit beliebtem Song". Baut 1080x1920, 24 Bilder, nur Stimme und leise eigene Geräusche.

**Einrichten (rund 2 Minuten):** Ordner nach /home/claude/hype kopieren, dort `npm init -y; npm i three@0.170.0`. Playwright und Chromium sind in der Cloud schon da. Stimme: `pip install --break-system-packages kokoro-onnx soundfile librosa`, dazu /home/claude/tts/k.onnx und v.bin (Links in shorts/gravity/PLAN.md). `t/` enthält Schriften (frei, OFL), Länderformen und Landmaske; nur für neue Länder `formen.py` (braucht world-atlas, topojson-client, shapely, scipy und laender.json/land.json).

**Ein neues Video Nr. n:**
1. `texte.json`: Szenen mit id, p (Messgerät in %), z = Zeilen [Sprecher, Text, {"w": Wut 0–3}]. N Erzähler, R Waschbär, B Italien, K Napoleon, W Newt, M Maschine. Figuren sagen nur ihren Running Gag. Ziel 22 bis 32 s.
2. `python3 stimme.py n` → vo_n.wav und zeit_n.json (Zeiten, Untertitel, Mundbewegung).
3. `f<n>.js` schreiben (Vorlage f3.js, f5.js). Jede Szene: `{s:()=>Szene, f(u,t,M,d,S){…}}`, u = Zeit in der Szene, `ab(S,k)`/`bis(S,k)` = Beginn/Ende von Zeile k. `HOOK()` ist Anfang UND letztes Bild, das ergibt den Loop.
4. Ansehen: `bash b.sh f<n> m .15,.5,.88` (drei Bilder je Szene) → bl_f<n>.jpg, einzelne Zeiten `bash b.sh f<n> s 1 5.2`.
5. Bauen: `bash bau.sh n` → f<n>.mp4 (15 bis 35 Minuten). Mehrere nacheinander: Nummern in schlange.txt, `bash schlange.sh`.

**Dateien:** h.js (Renderer, Stoffe `stoff()`, Fell `fell()`, Licht `szene()`, Kamera `cam()`, Schärfentiefe, Hook-Schrift, Messgerät, Untertitel) · figur.js (Waschbär, Newt, Napoleon, Gary, Auge, Mund, Glieder) · figur2.js (Italien, Sizilien, Kuh, Pinguin, Eisbär, Weltkugel auch halbiert, Mond mit Biss, Länder als Kissen) · kulisse.js (Alm, Supermarkt, Kasse, Küche, Kühlschrank, Mond, Wolken, Waschsalon, Wohnzimmer, Saugroboter, Steckdose …) · ton.py (Geräusche).

**Erfahrungen:**
- Köpfe sind rund 1,6 breit: für die Totale Abstand 8 bis 10, für das Gesicht 5 bis 6, `fov` um 30.
- Hook: 0,85 s Gesicht ganz nah, dann zieht die Kamera auf und zeigt den Unsinn. Augen in den ersten 2,5 s offen lassen (`takt:4.6,ph:2.0`).
- Oben bis y 330 liegt das Messgerät, unten ab y 1340 der Untertitel (`uy` je Szene verschiebt ihn). Schilder und Augen dort vermeiden.
- Figur und Gary müssen in jeder Szene per `nur(szene, …)` in die Szene gehängt werden.
- Nichts Längliches an Mund oder Nase (ein Eiszapfen sah aus wie eine Zigarette).
- `neig` negativ = wütender Blick, positiv = traurig. Kokoro liest manches falsch: im Text `{"laut":"Lautschrift"}` angeben, mit `hoer.py` (sherpa-onnx) gegenprüfen.
- Szene nachbessern: nur die betroffenen Bilder in fr_f<n>/ löschen und `bash bau.sh n` erneut starten, der Rest bleibt.
- `python3 veroeff.py n daten.json` legt das Video ins Repo, trägt es in plan.json ein und ergänzt daten.json für die Seite (Titel, Texte und Termine der neuen Nummern dort vorher ergänzen).

## Seit Teil 2 (Nr. 9 bis 16)
- **Neue Filme mit `start.js` beginnen** (Vorlage f13.js, f15.js): `const S=await start(nr)` liefert Zeiten und `ton()`, dazu `hookkamera`, `ruhe`. Am Ende `h.film(Z,{…},{v2:true})`: schaltet Lichtstrahlen, Staub, farbige Untertitel und Panik-Zoom ein. Alte Filme ohne `v2` sehen aus wie vorher.
- `neu.js`: Kamel, Land mit Gesicht (`landfigur`), Kevin (Schwarzes Loch) mit `linse()` (verbiegt das Bild), Planeten mit Gesicht, Wüste, Restaurant, Museum, Karussell samt Jahrmarkt, Minigolf, Raumstation, Bad, Turm von Pisa, Herzen, Münzen, Koffer, Schilder. Alles auf einen Blick: `bash b.sh probe s 0 1 2 … 13`.
- Je Szene möglich: `uy` (Höhe des Untertitels), `keinUT`, `vor(u,t,S,kam)`, `nach(u,t,S,Z)`, `ruhig` (kein Panik-Zoom). `h.strahlen(szene,farbe,staerke,ort)`, `szene.staub=0` schaltet Staub aus.
- Texte für 9 bis 16 stehen in `texte2.py` (schreibt texte.json). Andere Aussprache: `laut`. „Hole in one“ klang sonst wie „Hell in one“.
- **Rendern:** `bash los.sh n` friert den Stand ein und stellt den Film an, `reihe.sh` und `reihe2.sh` arbeiten die Reihe ab (ein Film nutzt genau einen Prozessorkern, darum zwei gleichzeitig; rund 15 bis 25 Minuten je Film).
- `bash chk.sh f9` findet Tippfehler in Sekunden. Louisiana: `node us.cjs; python3 formen2.py` (braucht us-atlas).
- Schilder nicht auf Höhe des Untertitels stellen (Bild y 1340 bis 1460), sonst `uy` bis höchstens 1565: tiefer verdeckt YouTube den Untertitel mit Titel und Kanalname. Köpfe unter y 330 halten, dort liegt das Messgerät.

## Langfassungen (Nr. 21 bis 28, rund 52 Sekunden)
- `python3 mach.py 21` baut f21.js aus der Kurzfassung f1.js und `teile/vor21.js` (neue Kulissen, Figuren, Toene) und `teile/sz21.js` (neue Szenen, gleichnamige ersetzen die alten). Kopfzeilen in sz: `// ERSETZT` (alte Toene weglassen), `// TAUSCH alt => neu`. Nie f21.js von Hand aendern. Fuer 29 bis 36: Zahl in mach.py passt (`k=n-20`), der Film muss mit `h.film(Z,{` beginnen.
- `lang.js`: Kaenguru, Opernbuehne, 3D-Buchstaben, Kessel, Pilotenmuetze, Flugzeug, Laden mit Namen, Kaese, Maus, Traenen, Warnschild, `aufKugel(lon,lat)`.
- Rendern seit 2.1.2027 mit `MSA=0` und eigenem FXAA-Schritt in h.js bei 0,9 Groesse: gleiche Schaerfe, halbe Zeit (rund 2 s je Bild, zwei Filme gleichzeitig).
- Vorschau: `SKAL=.5 MSA=0 K=6 B=300 bash b.sh f21 m .15,.5,.88`.
- Veroeffentlichen: `python3 raus.py 21 daten.json` aendert nur datei und status.

## Langfassungen Nr. 29 bis 36
- Texte: `python3 texte3.py` schreibt sie in texte.json, danach `stimme.py`. Vorschau: `bash v.sh 29 .2,.5,.85 3 4` (baut den Film, prueft auf Tippfehler, drei Bilder der Szenen 3 und 4).
- `lang3.js`: Kamerafahrt `dolly`, gehen `geh`, Arme `arme`, Spritzer `spritz`, Fisch, Dinosaurier, Glutkloss, Strudel, Pyramide, Koralle, Tang, Schild `tafel3`, Schnecke (laesst sich gerade ziehen), Riesenrad (`vorn` ausblenden fuer Nahaufnahmen), Spiegelbild `abbild`, Autoscooter, Haeuserzeile. Weitere Figuren stehen in `teile/vor*.js`: Schneemann (33), Kompass (34), Ente (35), Socke (30), Komet (36). Neue Planeten in `neu.js`: venus, neptun, erde.
- Jede `vor`-Datei hat `zub()` (alles Neue ausblenden) und `neu(szene, figuren…)`; `TAUSCH` haengt `EXTRA` in `nur` ein, damit alte und neue Szenen sich nicht stoeren.
- Rendern: rund 1,7 s je Bild, zwei Filme gleichzeitig rund 35 bis 40 Minuten.
