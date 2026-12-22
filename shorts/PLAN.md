# Dauerhafter Plan (Auftrag des Kanalinhabers vom 21.12.2026)

Diese Datei nicht kürzen oder ersetzen, nur ergänzen. Alle Aufgaben, die Videos planen, lesen sie zuerst.

1. **Jeden Tag Videos auf jedem Kanal.** Nie eine Lücke. Vorrang: Guessland, dann History Royale, dann Map Lies. Vorrat immer mindestens 7 Tage im Voraus.
2. **Vorausladen:** Sobald der Mac an ist, so viele Videos wie möglich zu YouTube hochladen und mit Termin planen (nicht erst am Tag selbst). Reihenfolge: frühester Termin zuerst.
3. **Jedes Video besser als das letzte.** Vor jeder neuen Folge: die letzten 7 Tage auswerten (Aufrufe und durchschnittlich angesehener Anteil), das beste und das schlechteste Video benennen und genau eine Sache daraus ändern. Ergebnis unten im Verlauf notieren.
4. **Virale Ideen aus dem Internet:** zweimal pro Woche schauen, welche Shorts und Reels in Geografie, Geschichte und „What if“ gerade stark laufen. Nur Prinzip, Aufbau und Hook übernehmen, nie fremde Videos, Bilder, Musik, Texte oder Figuren. Pro Woche mindestens einen Test für Guessland und einen für History Royale.
5. **Grafik:** Qualitätsmaßstab sind shorts/reihen/ und shorts/gl3/. Reicht das eigene Werkzeug nicht, ChatGPT (angemeldet am Mac) um Bilder bitten.
6. **Schwaches streichen:** Ein Format, das dreimal hintereinander unter 60 Prozent angesehenem Anteil oder deutlich unter dem Kanalschnitt liegt, fällt weg.
7. **Fester Stil und Reihen:** siehe REIHEN.md. Aktuelle Formatempfehlungen: FORMATE.md.
8. Nie Geld ausgeben, nichts erfinden, Sprecherstimme nie mit Musik darunter.

9. **Tägliche Auswertung:** Vor dem Bauen neuer Videos immer zuerst `AUSWERTUNG.md` lesen (falls vorhanden). Formate mit „mehr davon“ bevorzugen, „weglassen“ nicht mehr bauen, dazu immer ein kleiner Anteil neuer Tests.

## Feste Regeln für Guessland
- Englische Reels mit Sprecherstimme: täglich eines um 16:00 Uhr Wien, Originallänge, nie Musik darunter.
- Quizvideos mit `werkzeuge/v3.py`: Zoom, Missing, Bigger. Quizbild mindestens 4 Sekunden vor der Lösung. Nie zwei gleiche Formate direkt hintereinander.
- What if: 20:00 Uhr, 50 bis 58 Sekunden.

## Werkzeug `werkzeuge/v4.py` (seit 22.12.2026, alle Kanäle im gleichen Look)
Aufruf `python3 v4.py k1 f1 n4` (mit `-s` nur Standbilder), Ergebnis in `/home/claude/prod/v4`. Neue Folgen: in v4.py den passenden Datensatz ergänzen.
- **Guessland:** `k` Hauptstadt A oder B (CAP, KQ), `f` Whose flag is this? (FQ), dazu `z`, `m`, `g` aus v3 (v3.Z, v3.MI, v3.BI).
- **Map Lies:** `fit_` Länder passen hinein (FIT), `n`/`e` Farther north, south, west (CT, NQ), `s` Land wandert auf der Karte und zeigt die wahre Größe (SQ).
- **History Royale:** `o` Which is older (OQ), `t_` True or false mit Zeitstrahl (hr.V), `w` Who am I mit 3 Hinweisen (WQ).
- Jahreszahlen und Hinweise vorher prüfen. Flächenangaben kommen aus Natural Earth: Libyen, Saudi-Arabien, Jemen und Indonesien weichen ab, dort keine km²-Zahlen zeigen.
- Titel, Beschreibungen und Tags: die Einträge ab 29.12.2026 in youtube_queue.json als Vorlage nehmen.
- Feste Plätze (Wien): Guessland 6, 12, 18 Uhr und Reel 16 Uhr, What if 20 Uhr. Map Lies 6 und 18 Uhr. History Royale 12 und 18 Uhr, Personen 15 Uhr.
- Auffüllen: jeden Montag, immer mindestens 3 Wochen voraus.

## Instagram
Guessland täglich 2 Videos: mittags eines aus eigener Produktion, abends ein Reel mit Sprecherstimme.

## Verlauf
- 21.12.2026: Karten mit Auflösung halten 80 bis 107 Prozent, lange Rennen und Eroberungen 54 bis 63 Prozent. Folge: kürzere Kartenquizze, neue Reliefgrafik, neue Reihen „What if“, „How X really lived“, „24 hours in“.
- 22.12.2026: 95 neue Videos (v4) für 29.12. bis 16.1. eingeplant, 6 neue Formate. Nach 4 Tagen Wiedergabe vergleichen: k, f, s, w sind Tests.
- 22.12.2026 (Marktlauf): Bestes Video „7 countries fit inside Africa“ (5.836 Aufrufe, 106 Prozent). Schwächstes nach angesehenem Anteil, bei genug Aufrufen: „Napoleon vs Caesar vs Cleopatra: who wins the race?“ (1.285 Aufrufe, 53 Prozent). Eine Änderung: In „fit inside“ fällt das erste Land schon in der ersten Sekunde, statt nach 3 Sekunden Countdown.

## Jahreszeit (Wunsch vom 22.12.2026, gilt dauerhaft)
- Die Kanäle sollen zur Jahreszeit passen. Zu jedem Anlass etwa eine Woche vorher passende Videos bauen und einplanen.
- Nächste Anlässe: Weihnachten bis 25.12., Silvester und Neujahr 30.12. bis 1.1., Winter im Jänner, Valentinstag, Fasching, Ostern, Sommer.

## Testformate (Auftrag vom 22.12.2026, gilt dauerhaft)
- Ein neues Format wird 1 bis 2 Wochen beobachtet. Geurteilt wird erst nach mindestens 7 Tagen und ab 3 öffentlichen Videos (je mindestens 48 Stunden alt), spätestens nach 14 Tagen.
- Vergleich mit dem Median des Kanals: ab gleich gut (höchstens 25 % darunter) behalten, ab dem 1,5-Fachen ausbauen, klar darunter einstellen und durch eine neue Idee aus dem aktuellen Markt (FORMATE.md „Nächste Formate“) ersetzen.
- Keine alten Formate wegen eines einzelnen Videos streichen.

| Test | Kanal | Start | Urteil frühestens | Status |
|---|---|---|---|---|
| Drei größte Länder weg (v5.py h) | Guessland | 24.12. | 31.12. | 1 Video, noch 2 bauen |
| Ja/Nein-Weltkarte, z. B. Linksverkehr (v5.py l) | Map Lies | 24.12. | 31.12. | 1 Video, noch 2 bauen |
| Du wachst hier auf, welches Jahr? (leben.py) | History Royale | folgt | 7 Tage nach Start | noch zu bauen |
| Eine Flagge ist falsch (v6.py f) | Guessland | 25.12. | 1.1. | 1 Video, noch 2 bauen |

## Sportkanal „GOAT Vault" (seit 23.12.2026, früher „The Streets Will Never Forget")
- Wunsch von Adrian: beliebter Sport aller Art, 1 Video pro Tag um 18:00 Wien, Warteschlange `sport`. Claude betreut den Kanal allein.
- Serien: Who is the GOAT? · Top 5 aller Zeiten · Guess the legend · Unglaubliche Rekorde. Jedes Video mit eigenem Urteil und Frage am Ende.
- Keine Spielszenen, Spielerfotos, Logos oder erkennbaren Gesichter. Bilder gemalt (ChatGPT, Schattenfiguren), Werkzeug `werkzeuge/v8.py`.
- Zahlen vor dem Bauen prüfen. Saison: Jänner Australian Open, 14.2. Super Bowl, Sommer Frauen-WM.
- Alle Kanäle: Grafik soll sich laufend weiterentwickeln (mehr Tiefe, Bewegung, 3D-Tests).
- Stil fest (Adrian, 23.12.): IMMER der gezeichnete Comic-Stil (dicke Konturen, klar als Zeichnung erkennbar), mehrere Bilder je Folge, immer der eine berühmte Moment (z. B. Bolt neben der 9.58-Uhr). Keine Fotos, keine Logos.
- Kanal-Song für jede Folge: shorts/sport/goat_theme.mp3 („Champion's Rally", instrumental), in v8.py über v2.SONG.
- 2 Videos pro Tag (12:00 und 18:00 Wien), viele Rekorde und Fakten.

## Qualitätsregeln (wöchentlich ergänzt, alle Bau-Aufgaben halten sich daran)
- Jede Woche muss die Qualität sichtbar steigen, ohne dass Adrian es sagt (Auftrag 23.12.2026).
