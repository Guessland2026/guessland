# Feste Reihen (Stand 21.12.2026)

> **Pausiert seit 30.12.2026:** „WHAT IF …?“ und „How X REALLY lived“ (zu wenig Aufrufe). Keine neuen Folgen, stattdessen den Ersatz aus PLAN.md „Wochenentscheidung“ bauen. „Could you survive 24 hours in …?“ läuft weiter als Test.

Vor jedem Lauf lesen, zusammen mit PLAN.md. Alles auf Englisch, 9:16. **Alle Reihen: knapp eine Minute, 50 bis 58 Sekunden.** Großer Text. Höchste Bildqualität: lieber ein Video weniger als ein mittelmäßiges.

## 1. Guessland: „WHAT IF …?“
**Wiedererkennung, nie ändern:** Jedes Video beginnt gleich (`what.py`, Funktion `serie`/`intro`): drehende Erdkugel, großes goldenes „WHAT IF“, darunter das Thema, derselbe Erkennungston, Flug in die Karte. Danach oben die goldene Marke „WHAT IF“.
**Bauweise:** 9 bis 10 Szenen (je 4 bis 6,8 Sekunden) mit je einer überraschenden Zahl, Kamera auf der Reliefkarte, Zähler, Quelle klein unten. Vorletzte Szene: Wendung. Letzte Szene: Ja/Nein-Frage.
**Werkzeug:** `werkzeuge/what.py`, neue Folge als eigene Funktion nach dem Muster `city2` oder `pollute2` (nicht die kurzen alten `city`/`pollute`).
**Erschienen/geplant:** pollution, one city, all the ice melted (28.12.), Africa were one country (30.12.), you walked around the whole equator (1.1.2027).
**Themen als Nächstes:** Europe were one country · all borders disappeared · the Earth stopped spinning · everyone lived like in the USA (Ökologischer Fußabdruck) · the Amazon disappeared · the Roman Empire never fell · the USSR never collapsed · every country were the same size · the Sahara were covered in solar panels · there were no oceans · all people moved to Australia · Alaska were still Russian · Pangaea came back · sea levels dropped by 1,000 metres · the three largest countries on every continent vanished · the Mediterranean dried up · you lived at the North Pole for one year · you could dig straight through the Earth · the Earth spun twice as fast · the Moon disappeared · East Africa split off tomorrow · you followed one line of latitude around the world · you sank to the deepest point of the ocean · you had to visit every country in one year · you sailed in a straight line until you hit land · you lived in the driest place on Earth for one year.

**Bausteine in `what.py`:** `Flut` (Meer steigt oder fällt auf der Reliefkarte, Höhen aus `bild/hoehe.png`), `pegel` (Wasserstandsanzeige), `stadt` (Stadt-Nadel, die versinken kann). Folgen ohne Stimme: `v2.AKZENT2` setzen, sonst endet die Musik nach 45 Sekunden. Nach dem Rendern Lautheit messen und auf -14 LUFS nachstellen. Aus `africa` (w4): `person` (Menschen-Symbol), `at2` (ein Kamerabild plus Relief), `schild` (Schrift auf dunklem Schild), `flagge_h` (Flagge in Bandhöhe). Aus `equator` (w5): `Band` (durchgehende Reliefkarte entlang des Äquators, Kamera nach Länge/Breite), `wanderer` (gehende Figur, auch auf dem Fahrrad), `segler` (Boot), `berg` (verschneiter Vulkan), Flaggenleiste, die sich unterwegs füllt. Fertige Datei vor dem Commit auf etwa 8,5 Mbit/s bringen (GitHub nimmt höchstens 100 MB).
**Kartenfehler behoben (22.12.2026):** In der Grundkarte fehlte ganz Russland (als Meer gezeichnet). `v3.tex()` ist korrigiert. Die Folgen one city und pollution gibt es korrigiert als `whatif_onecity_v2.mp4` und `whatif_pollution_v2.mp4`; ob sie die eingeplanten Fassungen ersetzen, entscheidet Adrian.

## 2. History Royale: „How X REALLY lived“
**Wiedererkennung, nie ändern:** `leben.py`: Titel oben weiß/gold, derselbe Erkennungston, zuerst Porträt mit Blick in die Kamera, Uhr oder goldenes Schild, am Ende wieder das Porträt mit einer Frage.
**Bauweise:** 10 bis 12 Szenen aus 9 bis 10 Bildern: Porträt, 8 bis 9 überraschende Alltagsdetails (Aufstehen, Essen, Kleidung, Arbeit, Marotte, Nacht), Frage. (Napoleon und da Vinci waren noch kürzer.) Beschreibung als JSON wie `werkzeuge/nap.json`.
**Bilder:** 9 bis 10 Bilder 2:3 im Stil „cinematic, photorealistic oil painting, warm candle and window light, historically accurate“, gleiche Person in allen Bildern, Kopf in der Bildmitte, oben und unten ruhiger dunkler Bereich, keine Schrift, kein Blut. Jedes Bild ansehen: richtige Szene, Hände, Gesicht, keine falschen Gegenstände.
**Erschienen/geplant:** Napoleon, Leonardo da Vinci, Albert Einstein (25.12.).
**Als Nächstes:** Alexander the Great · Cleopatra · Julius Caesar · Mozart · Genghis Khan · Marie Antoinette · Isaac Newton · Beethoven · Queen Victoria · Nikola Tesla · Van Gogh · Louis XIV · Marie Curie · Charles Darwin · Tutankhamun · Michelangelo · Marco Polo · Benjamin Franklin · Florence Nightingale · Galileo Galilei · William Shakespeare · Queen Elizabeth I · Catherine the Great · Suleiman the Magnificent · Charlemagne · Hannibal · Joan of Arc · Ramesses II · Nefertiti · Johann Sebastian Bach · Blackbeard.

**Kamera und Musik (seit 23.12.2026, `ein.json` als Vorlage):** Wichtiges unten im Bild (Füße, Teller) mit `y`/`y2` zeigen: Kamera startet dort und fährt zum Gesicht. `x` verschiebt den Ausschnitt. Folgen ohne Stimme über 45 Sekunden: `leben.py` verbindet die Musik jetzt selbst; trotzdem auf Lücken prüfen (`silencedetect`).
**ChatGPT:** Es kommen oft nur 4 von 5 Bildern, fehlende einzeln nachbestellen. Bett mit nackten Füßen kann der Filter ablehnen, dann den Raum ohne Person bestellen.

## 3. History Royale: „Could you survive 24 hours in …?“
**Idee:** Der Zuschauer wacht in einer anderen Zeit auf und erlebt einen Tag Stunde für Stunde. Direkte Ansprache mit „you“.
**Wiedererkennung, nie ändern:** Titel oben „Could you survive / 24 hours in <Ort>?“ (weiß/gold), immer die Uhr, die von 6 AM bis zum nächsten Morgen weiterläuft, derselbe Erkennungston wie bei „How X lived“, dieselbe Figur (junger Mann oder junge Frau aus der jeweiligen Zeit) in allen Bildern, am Ende die Frage „Would you survive? Yes or no?“.
**Bauweise:** mit `leben.py`, 10 bis 12 Szenen: Aufwachen, Wasser und Waschen, Frühstück, Arbeit, Gefahr, Mittag, Medizin, Unterhaltung, Abendessen, Nacht, Frage. Gefahren andeuten, nichts Blutiges zeigen.
**Erschienen/geplant:** Ancient Rome (29.12., `rom.json`, Bilder in `werkzeuge/img_rom/`).
**Bauhinweis (27.12.2026):** Kamera erst auf das Detail (Bottich, Sitze, Schmutzschicht, Teller), dann mit `y`/`y2` zum Gesicht. Figur je Folge genau beschreiben (Rom: Marcus, 25, Narbe an der Augenbraue, cremefarbene Tunika, roter Gürtel, Bronzeanhänger).
**Themen als Nächstes:** medieval London during the Black Death · Ancient Egypt · a Viking village · Paris in 1789 · the Wild West · Sparta · Edo Japan · the Titanic · Pompeii 79 AD · the Stone Age · a pirate ship · Victorian London · the Aztec capital · a coal mine in 1900 · London during the Great Fire of 1666 · a medieval castle under siege · Constantinople in 1453 · Versailles under Louis XIV · a Mongol camp · Baghdad in its Golden Age · Machu Picchu · Ellis Island in 1907 · Shackleton's ship in the ice · Ancient Athens · a Silk Road caravan · a medieval monastery · the California Gold Rush in 1849 · Carthage · a lighthouse in 1850.

## Fester Stil (von Adrian am 21.12.2026 freigegeben, nicht mehr ändern)
- **Karten:** Relief-Satellitenbild aus `v3.tex()`: türkis leuchtende Küsten, dunkelblaues Meer, warme Landfarben, ziehende Wolken bei weiter Sicht. Nie flache einfarbige Karten.
- **Länder:** erhaben mit goldener Kante, Schatten, Flagge mit Relief und Lichtstreif (`raised`).
- **Farben:** Gold (1, .78, .25) für das Wichtigste, Weiß für den Rest, Grün für Gutes, Korallrot für Schlechtes, Nachtblau als Grund.
- **Schrift:** Fraunces ExtraBold für große Zeilen (höchstens 2 Zeilen), Inter ExtraBold für Kleines. Weiche Schatten, keine harten Ränder.
- **Aufbau:** Marke/Titel oben, Motiv in der Mitte, Aussage bei y=1320, Quelle bei y=1500, Logo nur am Schluss.
- **Look:** `v2.post` (leichtes Leuchten, Kontrast, feines Korn) immer eingeschaltet lassen.
- **History Royale:** gemalte Bilder im selben Ölgemälde-Stil, Kerzenlicht, schwebender Goldstaub, Uhr oder goldenes Schild.

## Sprecherstimme
- **Seit 2.1.2027:** Kostenlose Stimme Kokoro vorhanden. Für die Testvideos in PLAN.md „Sprecherstimme testen“ nur diese verwenden. Die ElevenLabs-Regeln darunter gelten weiter für die bestehenden Reihen.
- Stimme: ElevenLabs voice_id `Seca2SXp7hIZ3wdrjhWc`, Modell `eleven_v4`, generations_count 1, Zeilen mit [long pause] trennen. Kosten vorher mit estimate_only prüfen. **Nichts kaufen, kein Mehrverbrauch:** nur wenn `character_limit - character_count` mindestens 1,2-mal so groß ist wie die Schätzung (Guthaben kommt am 16.1.2027 wieder; danach höchstens etwa 2 Folgen-Stimmen pro Lauf, die Guessland-Reels haben Vorrang). Sonst Folge nur mit Musik und Text.
- Unter der Stimme läuft NIE Musik. `v2.STIMME=(mp3,[(von,bis,platz)])`, Musik nur in den Lücken: `v2.LUECKENMUSIK=True`. Wortzeiten liefert creative_get_flow_run_status.

## Regeln für beide
- Jede Zahl und jedes Detail vorher in mindestens einer guten Quelle nachlesen (Seite öffnen, nicht nur Suchtreffer). Unsicheres weglassen oder „reportedly“/Quelle nennen. Keine Erfindungen, keine Politik-Wertung.
- Vor dem Rendern Standbilder jeder Szene prüfen (`-s`): lesbar, nichts verdeckt, nichts abgeschnitten.
- Danach Video nach `shorts/reihen/`, Eintrag in `youtube_queue.json` (Titel, Beschreibung mit Frage und Quellen, Tags, `publish_at`). What if: Guessland 20:00. How X lived: History Royale 15:00. Nie zwei Folgen derselben Reihe am selben Tag.
- Hier unter „Erschienen/geplant“ nachtragen.
