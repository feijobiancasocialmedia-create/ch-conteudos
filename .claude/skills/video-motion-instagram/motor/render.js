#!/usr/bin/env node
/*
  Renderiza um roteiro.json em vídeo vertical 1080x1920.

  Uso:
    node render.js roteiro.json saida.mp4              # vídeo completo
    node render.js roteiro.json previa.jpg --previa    # folha de quadros para conferir antes
    node render.js roteiro.json saida.mp4 --cenas 3,5  # re-renderiza só essas cenas (numeração 1..N) e remonta
    node render.js roteiro.json saida.mp4 --so-audio   # troca só o áudio (voz/música), sem redesenhar

  Cada cena vira um .mp4 próprio em <pasta da saída>/cenas/, depois tudo é unido com -c copy
  e o áudio (narração e/ou música do config) é mixado no fim.
*/
const fs = require("fs"), path = require("path"), { spawn, execFileSync } = require("child_process");
const { chromium } = require("playwright");

const args = process.argv.slice(2);
if (args.length < 2) { console.error("uso: node render.js roteiro.json saida.mp4 [--previa] [--cenas 1,2]"); process.exit(1); }
const [rotPath, saida] = args;
const PREVIA = args.includes("--previa");
const SO_AUDIO = args.includes("--so-audio"); // reaproveita as cenas já renderizadas e só refaz o áudio
const iC = args.indexOf("--cenas");
const SO = iC > -1 ? args[iC + 1].split(",").map(n => +n - 1) : null;

const roteiro = JSON.parse(fs.readFileSync(rotPath, "utf8"));
const cfg = roteiro.config || {};
const FPS = cfg.fps || 30;
const base = path.dirname(path.resolve(rotPath));
const outDir = path.dirname(path.resolve(saida));
const cenasDir = path.join(outDir, "cenas");
fs.mkdirSync(cenasDir, { recursive: true });

function ff(argv) { return new Promise((res, rej) => { const p = spawn("ffmpeg", argv, { stdio: ["pipe", "ignore", "pipe"] }); let err = ""; p.stderr.on("data", d => err += d); p.on("close", c => c === 0 ? res() : rej(new Error(err.slice(-1500)))); p.stdin.end(); }); }

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto("file://" + path.join(__dirname, "cena.html"));
  const total = await page.evaluate(r => window.carregar(r), roteiro);
  await page.evaluate(() => document.fonts.ready);
  const n = roteiro.cenas.length;
  console.log(`${n} cenas, ${total.toFixed(1)} s`);

  if (PREVIA) {
    // um quadro por cena, no momento em que tudo já entrou (70% da duração)
    const tmp = path.join(outDir, "previa_quadros"); fs.mkdirSync(tmp, { recursive: true });
    for (let i = 0; i < n; i++) {
      await page.evaluate(([i, t]) => window.desenhar(i, t), [i, roteiro.cenas[i].duracao * .7]);
      await page.screenshot({ path: path.join(tmp, `q${String(i).padStart(3, "0")}.jpg`), type: "jpeg", quality: 90 });
    }
    const cols = Math.min(n, 5);
    execFileSync("ffmpeg", ["-y", "-v", "error", "-framerate", "1", "-i", path.join(tmp, "q%03d.jpg"),
      "-vf", `scale=360:-1,tile=${cols}x${Math.ceil(n / cols)}:padding=8:color=white`, "-frames:v", "1", saida]);
    console.log("prévia:", saida); await browser.close(); return;
  }

  for (let i = 0; i < n; i++) {
    const final = path.join(cenasDir, `cena_${String(i + 1).padStart(3, "0")}.mp4`);
    if ((SO_AUDIO || (SO && !SO.includes(i))) && fs.existsSync(final)) continue;
    const dur = roteiro.cenas[i].duracao, frames = Math.round(dur * FPS);
    const tmp = final.replace(/\.mp4$/, ".tmp.mp4");
    const p = spawn("ffmpeg", ["-y", "-v", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
      "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", String(FPS), tmp], { stdio: ["pipe", "ignore", "inherit"] });
    const done = new Promise((res, rej) => p.on("close", c => c === 0 ? res() : rej(new Error("ffmpeg falhou na cena " + (i + 1)))));
    for (let f = 0; f < frames; f++) {
      await page.evaluate(([i, t]) => window.desenhar(i, t), [i, f / FPS]);
      const buf = await page.screenshot({ type: "jpeg", quality: 92 });
      if (!p.stdin.write(buf)) await new Promise(r => p.stdin.once("drain", r));
    }
    p.stdin.end(); await done; fs.renameSync(tmp, final);
    console.log(`cena ${i + 1}/${n} ok (${dur}s)`);
  }
  await browser.close();

  // unir
  const lista = path.join(cenasDir, "lista.txt");
  fs.writeFileSync(lista, roteiro.cenas.map((_, i) => `file 'cena_${String(i + 1).padStart(3, "0")}.mp4'`).join("\n"));
  const mudo = path.join(outDir, "_video_mudo.mp4");
  await ff(["-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", mudo]);

  // áudio
  const narr = cfg.narracao && path.resolve(base, cfg.narracao);
  const mus = cfg.musica && path.resolve(base, cfg.musica);
  const volM = cfg.volume_musica ?? (narr ? 0.18 : 0.8);
  const T = total.toFixed(3);
  let a;
  if (narr && mus) {
    a = ["-i", mudo, "-i", narr, "-stream_loop", "-1", "-i", mus, "-filter_complex",
      `[1:a]aresample=48000,apad,asplit=2[v][sc];[2:a]aresample=48000,volume=${volM}[m];[m][sc]sidechaincompress=threshold=0.03:ratio=${cfg.duck_ratio ?? 3}:attack=30:release=500[d];[v][d]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=${Math.max(0, total - 1)}:d=1[a]`,
      "-map", "0:v", "-map", "[a]"];
  } else if (narr || mus) {
    const loop = mus && !narr ? ["-stream_loop", "-1"] : [];
    const vol = narr ? 1 : volM;
    a = ["-i", mudo, ...loop, "-i", narr || mus, "-filter_complex", `[1:a]aresample=48000,volume=${vol},apad,afade=t=out:st=${Math.max(0, total - 1)}:d=1[a]`, "-map", "0:v", "-map", "[a]"];
  }
  if (a) await ff(["-y", "-v", "error", ...a, "-t", T, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida]);
  else fs.renameSync(mudo, saida);
  if (fs.existsSync(mudo)) fs.unlinkSync(mudo);
  console.log("pronto:", saida);
})().catch(e => { console.error(e); process.exit(1); });
