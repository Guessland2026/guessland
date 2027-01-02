#!/bin/bash
# wartet auf laufendes Rendern und rendert dann nacheinander: bash reihe.sh "film musik start" ...
cd /home/claude/grav; while pgrep -f "^bash alle.sh" >/dev/null; do sleep 3; done
for z in "$@"; do bash alle.sh "$z"; done
