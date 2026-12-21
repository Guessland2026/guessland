# Feste Reihen (Stand 21.12.2026)

Vor jedem Lauf lesen. Alles auf Englisch, 9:16, 27 bis 32 Sekunden, Musik + großer Text. Höchste Bildqualität: lieber ein Video weniger als ein mittelmäßiges.

## 1. Guessland: „WHAT IF …?“
**Wiedererkennung, nie ändern:** Jedes Video beginnt gleich (`what.py`, Funktion `serie`/`intro`): drehende Erdkugel, großes goldenes „WHAT IF“, darunter das Thema, derselbe Erkennungston, Flug in die Karte. Danach oben die goldene Marke „WHAT IF“.
**Bauweise:** 4 bis 5 Szenen mit je einer überraschenden Zahl, Kamera auf der Reliefkarte, Zähler, Quelle klein unten. Vorletzte Szene: Wendung. Letzte Szene: Ja/Nein-Frage.
**Werkzeug:** `werkzeuge/what.py`, neue Folge als eigene Funktion nach dem Muster `city` oder `pollute`.
**Erschienen/geplant:** pollution, one city.
**Themen als Nächstes:** all the ice melted (USGS: ca. 70 m) · Europe were one country · all borders disappeared · the Earth stopped spinning · Africa were one country · everyone lived like in the USA (Ökologischer Fußabdruck) · the Amazon disappeared · the Roman Empire never fell · the USSR never collapsed · every country were the same size · the Sahara were covered in solar panels · there were no oceans · all people moved to Australia · Alaska were still Russian · Pangaea came back.

## 2. History Royale: „How X REALLY lived“
**Wiedererkennung, nie ändern:** `leben.py`: Titel oben weiß/gold, derselbe Erkennungston, zuerst Porträt mit Blick in die Kamera, Uhr oder goldenes Schild, am Ende wieder das Porträt mit einer Frage.
**Bauweise:** 7 Szenen aus 6 Bildern: Porträt, 5 überraschende Alltagsdetails (Aufstehen, Essen, Kleidung, Marotte, Nacht), Frage. Beschreibung als JSON wie `werkzeuge/nap.json`.
**Bilder:** 6 Bilder 2:3 im Stil „cinematic, photorealistic oil painting, warm candle and window light, historically accurate“, gleiche Person in allen Bildern, Kopf in der Bildmitte, oben und unten ruhiger dunkler Bereich, keine Schrift, kein Blut. Jedes Bild ansehen: richtige Szene, Hände, Gesicht, keine falschen Gegenstände.
**Erschienen/geplant:** Napoleon, Leonardo da Vinci.
**Als Nächstes:** Albert Einstein · Alexander the Great · Cleopatra · Julius Caesar · Mozart · Genghis Khan · Marie Antoinette · Isaac Newton · Beethoven · Queen Victoria · Nikola Tesla · Van Gogh · Louis XIV · Marie Curie · Charles Darwin · Tutankhamun.

## Regeln für beide
- Jede Zahl und jedes Detail vorher in mindestens einer guten Quelle nachlesen (Seite öffnen, nicht nur Suchtreffer). Unsicheres weglassen oder „reportedly“/Quelle nennen. Keine Erfindungen, keine Politik-Wertung.
- Vor dem Rendern Standbilder jeder Szene prüfen (`-s`): lesbar, nichts verdeckt, nichts abgeschnitten.
- Danach Video nach `shorts/reihen/`, Eintrag in `youtube_queue.json` (Titel, Beschreibung mit Frage und Quellen, Tags, `publish_at`). What if: Guessland 20:00. How X lived: History Royale 15:00. Nie zwei Folgen derselben Reihe am selben Tag.
- Hier unter „Erschienen/geplant“ nachtragen.
