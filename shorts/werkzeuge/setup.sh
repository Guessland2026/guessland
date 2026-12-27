#!/bin/bash
# Richtet /home/claude/prod ein. Aufruf aus dem Arbeitsordner des Zweigs shorts-videos: bash shorts/werkzeuge/setup.sh
set -e
S=$(cd "$(dirname "$0")" && pwd); P=/home/claude/prod; R=$(cd "$S/../.." && pwd)
mkdir -p $P/v3 /home/claude/gm/Guessland-Musik /home/claude/tex /root/.fonts
cp $S/*.py $S/*.json $P/; for d in $S/img_*; do [ -d "$d" ] && cp -r "$d" $P/; done; mkdir -p $P/bild $P/v4; cp $S/bild/*.jpg $S/bild/*.png $P/bild/; mkdir -p $P/stimme; cp $S/stimme/*.mp3 $P/stimme/; cp $S/musik/*.mp3 /home/claude/gm/Guessland-Musik/; cp $S/schrift/*.ttf /root/.fonts/; fc-cache -f >/dev/null || true
fc-list | grep -qi "Inter ExtraBold" || (apt-get install -y fonts-inter >/dev/null 2>&1 || echo "WARNUNG: Schrift Inter fehlt")
[ -d /home/claude/guessland/marke ] || { mkdir -p /home/claude/guessland; for d in marke img; do git -C $R archive origin/main $d 2>/dev/null | tar -x -C /home/claude/guessland || true; done; }
[ -e /tmp/wk ] || ln -s $R /tmp/wk   # lib.py sucht Logos unter /tmp/wk
cd $P; npm install --silent >/dev/null 2>&1
python3 -c "import cairocffi,cairosvg,cv2,librosa,soundfile,shapely" 2>/dev/null || pip install -q --break-system-packages cairocffi cairosvg opencv-python-headless librosa soundfile shapely
cd /home/claude/tex; [ -f mpl_toolkits/basemap_data/shadedrelief.jpg ] || { pip download -q --no-deps basemap-data -d .; unzip -qo basemap_data-*.whl; }
cd $P; python3 -c "import v3,v2; v3.tex(); v2.music('6A'); print('bereit')"
