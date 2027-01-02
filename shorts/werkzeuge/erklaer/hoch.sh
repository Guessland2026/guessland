#!/bin/bash
# hoch.sh name ...: Videos und Werkzeug pushen, dann mit Commit-ID in die Warteschlange eintragen, Links pruefen
set -e; R=/tmp/claude-0/-home-claude-guessland/30bc69db-ffb2-5c00-9499-16cd0dbebcfe/scratchpad/repo; W=$R/shorts/werkzeuge/erklaer; cd /home/claude/erk
for n in "$@"; do cp $n.mp4 $R/shorts/stimme/; done
cp e.js requisit.js leute.js karten.py texte.py stimme.py ton.py hoer.py shot.cjs b.sh bau.sh los.sh reihe.sh einrichten.sh LIESMICH.md eintragen.py hoch.sh texte.json stimmen.json $W/; for n in zehn_tage namibia_arm tanzplage kanada_linie vasa aegypten_leer detroit_sueden maine_afrika reno_la duell_hasen duell_elfmeter duell_kasse; do cp $n.js $W/; done
cd $R; A="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01BE2QB2vQpugxbvT6zB3PVz"
git add --sparse shorts/stimme shorts/werkzeuge/erklaer; git commit -qm "Videos mit Stimme: $*" -m "$A"; git pull -q --rebase; git push -q origin HEAD:shorts-videos; sha=$(git rev-parse HEAD)
python3 /home/claude/erk/eintragen.py $R $sha "$@"; python3 -m json.tool shorts/youtube_queue.json >/dev/null; python3 -m json.tool shorts/stimme/plan.json >/dev/null; git diff --stat; git diff shorts/youtube_queue.json | grep -c '^-[^-]' || true
git add --sparse shorts/youtube_queue.json shorts/stimme/plan.json; git commit -qm "Warteschlange: $*" -m "$A"; git pull -q --rebase; git push -q origin HEAD:shorts-videos
for n in "$@"; do echo $n $(curl -s -o /dev/null -w '%{http_code} %{size_download}' https://raw.githubusercontent.com/Guessland2026/guessland/$sha/shorts/stimme/$n.mp4); done; git status -sb | head -3
