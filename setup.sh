#!/usr/bin/env bash
# Instala o que o estúdio precisa. Rode uma vez dentro desta pasta.
set -e
command -v ffmpeg >/dev/null || { echo "Instale o ffmpeg (brew install ffmpeg  |  sudo apt install ffmpeg)"; exit 1; }
command -v node >/dev/null   || { echo "Instale o Node.js 18+ (https://nodejs.org)"; exit 1; }
command -v python3 >/dev/null || { echo "Instale o Python 3"; exit 1; }
npm install
npx playwright install chromium
python3 -m pip install -r requirements.txt
# fontes usadas no vídeo (Crimson Text e DM Sans); sem elas o vídeo usa fontes de reserva
echo "Pronto. Abra esta pasta no Claude Code e peça: 'crie o Reels 2'."
