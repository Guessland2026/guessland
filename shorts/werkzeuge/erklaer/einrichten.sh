#!/bin/bash
# Richtet /home/claude/erk ein (rund 3 Minuten). Vorher: bash shorts/werkzeuge/setup.sh, Stimme nach /home/claude/tts (siehe shorts/gravity/PLAN.md "Werkzeug").
set -e; S=$(cd "$(dirname "$0")" && pwd); E=/home/claude/erk; mkdir -p $E/k $E/fl $E/t /home/claude/usa /home/claude/hires
cp $S/* $E/; cp $S/../hype/{h,figur,figur2,kulisse,neu}.js $E/; cp -r $S/../hype/t/. $E/t/; cp $S/../schrift/fr.ttf $E/t/; cp "$(fc-list | grep -i 'Inter-ExtraBold\.' | head -1 | cut -d: -f1)" $E/t/inter.otf
cd $E; npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; (cd /home/claude/usa; npm init -y >/dev/null; npm i us-atlas@3 >/dev/null); cd /home/claude/hires; [ -d mpl_toolkits ] || { pip download -q --no-deps basemap-data-hires -d .; unzip -qo *.whl; }
pip install -q --break-system-packages kokoro-onnx soundfile librosa scikit-image
cd /home/claude/prod; python3 - <<'P'
import cairosvg
for c in ('na','ca','eg','ma','gb'): cairosvg.svg2png(url=f'node_modules/flag-icons/flags/4x3/{c}.svg',output_width=1200,output_height=900,write_to=f'/home/claude/erk/fl/{c}.png')
P
cd $E; python3 karten.py; python3 texte.py; echo bereit
