# YouTube Shorts für Guessland, History Royale und Map Lies

Der Zweig enthält den Uploader. Die Veröffentlichung bleibt aus, bis der Workflow im Standardzweig aktiv ist, die drei Google-Zugänge hinterlegt sind und die Repository-Variable YT_MODE auf live steht. Instagram bleibt aus. Niemals parallel denselben Slot mit Windsor oder vidIQ buchen.

## Einmalig auf dem Mac

1. Im [Google Cloud Projekt](https://console.cloud.google.com/apis/library/youtube.googleapis.com) die YouTube Data API v3 aktivieren. In Google Auth Platform die Zielgruppe und OAuth-Einwilligung einrichten. Für Testbetrieb alle beteiligten Google-Konten als Testnutzer hinzufügen. Bei externen Apps im Testmodus laufen Refresh-Tokens typischerweise nach sieben Tagen ab. Für Dauerbetrieb Produktionsstatus und Googles Verifizierungsvorgaben beachten.
2. Unter [Clients](https://console.cloud.google.com/auth/clients) einen OAuth-Client vom Typ Desktop-App anlegen. Die JSON-Datei als ~/Downloads/youtube-client.json außerhalb des Repositorys speichern. Keine Schlüssel ins Chatfenster oder in Git schreiben.
3. Auf dem Mac mit Python 3.11+ und GitHub CLI genügt nach Schritt 2 ein Doppelklick auf Setup.command im heruntergeladenen youtube-Ordner. Der Assistent richtet main als einzigen Deployment-Branch ein und setzt den Testmodus check. Danach weiter bei Schritt 6. Alternativ manuell wie folgt.

[GitHub-Umgebung](https://github.com/Guessland2026/guessland/settings/environments) namens youtube anlegen. Deployment ausschließlich vom Branch main zulassen. Änderungen an main und dem Produktionszweig beschränken. Die Videos im öffentlichen Repo sind vor dem geplanten Termin öffentlich abrufbar.
4. Python 3.11 oder neuer und GitHub CLI installieren. Mit einem berechtigten GitHub-Konto anmelden und den geprüften Code lokal ausführen.

```bash
gh auth login
git clone --branch codex/youtube-api https://github.com/Guessland2026/guessland.git guessland-uploader
cd guessland-uploader
python3 -m venv .venv
.venv/bin/python -m pip install google-auth-oauthlib
.venv/bin/python youtube/connect.py ~/Downloads/youtube-client.json
```

Dreimal das passende YouTube-Profil auswählen. Das Skript prüft die jeweilige Kanal-ID und schreibt Zugangsdaten direkt als verschlüsselte Umgebungsgeheimnisse YT_GUESSLAND, YT_HISTORYROYALE und YT_MAPLIES. Es braucht nur youtube.upload und youtube.readonly. Bei falschem Konto bricht es ab. Erneut ausführen zur Erneuerung.

5. Nach Codeprüfung den Workflow in den Standardzweig übernehmen. Unter [Actions-Variablen](https://github.com/Guessland2026/guessland/settings/variables/actions) YT_MODE zunächst auf check setzen. Der manuelle Lauf prüft nur Dateien und Tests. Der zeitgesteuerte Lauf übernimmt die Einstellung der Repository-Variable. Beide Jobs sind auf öffentliche Repositories und Standard-Linux-Runner beschränkt. check prüft Dateien, Google-Zugriff und letzte 50 Uploads ohne Veröffentlichung. dry prüft ausschließlich lokal. Ein leerer Wert deaktiviert den Job.
6. [Google-Hinweis zum API-Audit](https://developers.google.com/youtube/v3/docs/videos/insert) beachten. Ungeprüfte neue Projekte können auf private Uploads beschränkt sein. Vor Freischaltung für öffentliche Planung die nötige Prüfung abschließen. Erst dann alternative Uploader für dieselben Slots abschalten und YT_MODE auf live setzen.

## Täglich

Die Produktion liefert auf codex/daily-shorts unter episodes/YYYY-MM-DD je Guessland.mp4, HistoryRoyale.mp4 und MapLies.mp4 sowie plan.json im Format vom 17.12.2026. Nur nach Prüfung der tatsächlichen Stimme, Metadaten, Rechte und Freigabe je Kanaleintrag "voice_checked": true und "status": "ready" setzen. Vorschauen bleiben gesperrt. Die technische Tonprüfung allein erkennt keine fehlende Sprecherstimme über Musik.

Der Workflow prüft um 10:35, 11:35 und 16:35 UTC. Slots sind 15 Uhr für Guessland, 21 Uhr für beide anderen Kanäle in Wien. Er lädt zunächst privat mit publishAt hoch. GitHub Actions kann verspätet starten. Bei weniger als 15 Minuten Vorlauf wird der Upload übersprungen. Der Job prüft die Verarbeitung und Terminierung, keine Garantie der späteren öffentlichen Sichtbarkeit.

Ein Tag yt-slot/DATUM/KANAL sperrt den Slot vor dem Übertragen. Bei unsicherem Ausgang bleibt er absichtlich gesperrt. Vor manueller Freigabe des Tags immer zuerst in Studio prüfen, ob der Upload bereits existiert. Fremde zeitgleiche Uploads und ältere Einträge außerhalb des Prüffensters kann die Sperre nicht ausschließen. IDs und Ergebnisse stehen im Actions-Protokoll. Kein automatischer Kauf oder Zugriff auf ElevenLabs.
