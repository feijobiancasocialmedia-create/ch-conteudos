# Código Hermético 777: estúdio de Reels

Pasta pronta para usar no Claude Code. Ela traz a skill, o planejamento editorial e o Reels 1.

## 1. Instalar (uma vez)
Requisitos: ffmpeg, Node.js 18+ e Python 3.
```
cd ch-conteudos
./setup.sh
```

## 2. Usar no Claude Code
```
cd ch-conteudos
claude
```
O Claude Code lê o `CLAUDE.md` e a skill em `.claude/skills/video-motion-instagram/` sozinho. Peça, por exemplo:
- "Escreva a copy do Reels 2 (Mentalismo) pelo método da skill."
- "Eu gravei o áudio em projeto/reels/02-mentalismo/audio/voz-original.m4a. Trate a voz e monte o vídeo."
- "Escreva a legenda e o comentário fixado do Reels 1."

## 3. Fluxo de cada Reels
1. A skill escreve a copy (método de Copy de Percepção + 4 Portas) e monta o vídeo com música.
2. Você grava o texto no celular, perto da boca, em lugar silencioso, e salva o áudio em `projeto/reels/NN-tema/audio/`.
3. A skill trata a voz, ajusta as cenas ao tempo da fala e gera o vídeo final.
4. Você aprova. Só então se pensa em legenda e publicação.

## Comandos diretos (opcional)
```
# prévia das cenas
node .claude/skills/video-motion-instagram/motor/render.js projeto/reels/01-correspondencia/roteiro.json previa.jpg --previa
# vídeo completo
node .claude/skills/video-motion-instagram/motor/render.js projeto/reels/01-correspondencia/roteiro.json saida.mp4
# tratar a voz
python3 .claude/skills/video-motion-instagram/audio/editor_voz.py entrada.m4a saida.wav --preset ar --comparar
# ajustar as cenas à fala
python3 .claude/skills/video-motion-instagram/motor/tempos.py roteiro.json voz-tratada.wav
# gerar trilha de fundo
python3 .claude/skills/video-motion-instagram/audio/gerar_musica.py trilha.wav --dur 45
```

## Conectores (opcional, no Claude Code ou no Claude)
Instagram, Metricool e Windsor.ai servem para ler métricas e agendar. A skill nunca publica sem o seu "sim" para aquele post.

## O que está neste repositório
- `.claude/skills/video-motion-instagram/`: skill e motor de render (Playwright + ffmpeg).
- `projeto/`: planejamento, leis de referência, plano de postagem, legendas e as copies.
- `projeto/reels/*/`: cada Reels com `copy.md`, `roteiro.json`, capa e vídeo final.

Não versionados (regeneráveis ou de entrada): áudios de narração (`audio/`), quadros de render (`cenas/`, `previa_quadros/`) e trilhas (`projeto/musica/`, geradas por `gerar_musica.py`).
