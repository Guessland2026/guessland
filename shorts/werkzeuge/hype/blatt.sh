# Bilderuebersicht und Lautheit eines fertigen Videos
ffmpeg -v error -y -i f$1.mp4 -vf "fps=1.75,scale=200:-1,tile=12x5" -frames:v 1 blatt_$1.jpg; ffmpeg -i f$1.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
