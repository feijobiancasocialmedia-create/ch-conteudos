#!/usr/bin/env python3
"""Gera uma trilha original (sem direitos autorais) de beat espiritual: pad suave, sino, pulso grave e chocalho.
Uso: gerar_musica.py saida.wav --dur 45 [--bpm 84] [--tom Am|Dm|Em] [--energia 0.6]
Instrumental e discreto de propósito: poucas frequências entre 300 Hz e 3 kHz, onde a voz mora."""
import numpy as np, argparse, wave
ap = argparse.ArgumentParser(); ap.add_argument("saida"); ap.add_argument("--dur", type=float, default=45)
ap.add_argument("--bpm", type=float, default=84); ap.add_argument("--tom", default="Am"); ap.add_argument("--energia", type=float, default=.6)
ap.add_argument("--semente", type=int, default=7)
a = ap.parse_args(); sr = 44100; n = int(a.dur * sr); t = np.arange(n) / sr; rng = np.random.default_rng(a.semente)
raiz = {"Am": 220.0, "Dm": 146.83, "Em": 164.81}[a.tom]
st = lambda k: raiz * 2 ** (k / 12)
prog = [[0, 3, 7], [8, 0, 3], [3, 7, 10], [10, 2, 5]]  # i, VI, III, VII em modo menor
beat = 60 / a.bpm; comp = beat * 4
out = np.zeros(n)
def env(x, ata, rel):  # envelope simples
    return np.minimum(x / ata, 1) * np.exp(-np.maximum(x - ata, 0) / rel)
# pad: acordes longos, notas levemente desafinadas, suavizado por tremolo lento
for c in range(int(a.dur / comp) + 1):
    ini = int(c * comp * sr); acorde = prog[c % 4]; seg = min(int(comp * sr * 1.15), n - ini)
    if seg <= 0: break
    tt = np.arange(seg) / sr; e = np.minimum(tt / 1.2, 1) * np.minimum((comp * 1.15 - tt) / 1.2, 1)
    for k in acorde:
        for det in (-.0035, 0, .0035):
            f = st(k) * (1 + det); out[ini:ini + seg] += .05 * e * (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 2 * f * tt)) * (1 + .15 * np.sin(2 * np.pi * .2 * tt))
    out[ini:ini + seg] += .09 * e * np.sin(2 * np.pi * st(acorde[0] - 12) * tt)  # baixo do acorde
# sino: arpejo pentatônico, com cauda longa
pent = [0, 3, 5, 7, 10, 12, 15]
for i in range(int(a.dur / (beat / 2))):
    if rng.random() > .55: continue
    ini = int(i * beat / 2 * sr); seg = min(int(2.4 * sr), n - ini)
    if seg <= 0: continue
    f = st(rng.choice(pent) + 12); tt = np.arange(seg) / sr
    out[ini:ini + seg] += .035 * a.energia * np.exp(-tt / .9) * (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 2.76 * tt))
# pulso grave nos tempos 1 e 3 e chocalho nos contratempos
for i in range(int(a.dur / beat)):
    ini = int(i * beat * sr)
    if i % 4 in (0, 2):
        seg = min(int(.5 * sr), n - ini); tt = np.arange(seg) / sr
        out[ini:ini + seg] += .30 * a.energia * np.sin(2 * np.pi * (48 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt / .16)
    ini2 = int((i + .5) * beat * sr); seg = min(int(.07 * sr), n - ini2)
    if seg > 0:
        ru = rng.standard_normal(seg); ru = np.diff(ru, prepend=0); out[ini2:ini2 + seg] += .035 * a.energia * ru * np.exp(-np.arange(seg) / sr / .02)
# reverb simples por ecos e fade
atraso = [int(x * sr) for x in (.083, .131, .197, .263)]; rev = out.copy()
for k, d in enumerate(atraso): rev[d:] += out[:-d] * (.35 / (k + 1))
out = rev; out *= np.minimum(t / 1.5, 1) * np.minimum((a.dur - t) / 2.0, 1)
out = out / np.max(np.abs(out)) * .8
with wave.open(a.saida, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype(np.int16).tobytes())
print("trilha:", a.saida)
