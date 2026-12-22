#!/usr/bin/env python3
"""
Ajusta a duração de cada cena do roteiro.json à narração gravada.

Uso:  python3 tempos.py roteiro.json narracao.wav [--folga 0.6]

Como funciona: mede a energia da voz a cada 20 ms e acha os "vales" (respiros e
pausas, mesmo curtos). Calcula onde cada cena deveria terminar pela proporção de
texto da legenda dentro do trecho falado e encaixa cada corte no vale mais
próximo, dando preferência às pausas mais longas. Assim a troca de cena cai num
respiro da voz. Grava as durações no roteiro (backup em .bak) e imprime a tabela.
Precisa de numpy (pip install numpy --break-system-packages).
"""
import json, re, subprocess, sys, shutil
import numpy as np

JAN = 0.02  # janela de 20 ms

def args():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    folga = float(a[a.index("--folga") + 1]) if "--folga" in a else 0.6
    return a[0], a[1], folga

def envelope(arq):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768
    w = int(16000 * JAN); n = len(x) // w
    db = 20 * np.log10(np.sqrt((x[: n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    return np.convolve(db, np.ones(5) / 5, "same"), len(x) / 16000

def vales(sm):
    thr = np.percentile(sm, 22)
    low = sm < thr; out = []; i = 0; n = len(sm)
    while i < n:
        if low[i]:
            j = i
            while j < n and low[j]: j += 1
            if (j - i) * JAN >= 0.08:
                out.append(((i + j) / 2 * JAN, (j - i) * JAN))  # (meio, duração)
            i = j
        else:
            i += 1
    return out, thr

def main():
    rot, narr, folga = args()
    R = json.load(open(rot, encoding="utf-8"))
    cenas = R["cenas"]
    sm, total = envelope(narr)
    vs, thr = vales(sm)
    fala = np.where(sm > thr + 6)[0]
    ini, fim = fala[0] * JAN, (fala[-1] + 1) * JAN
    cand = [(m, d) for m, d in vs if ini + 0.3 < m < fim - 0.3]
    pesos = [max(8, len(re.sub(r"\*", "", c.get("legenda", "")))) for c in cenas]
    soma, acc, cortes = sum(pesos), 0, []
    for w in pesos[:-1]:
        acc += w
        ideal = ini + (fim - ini) * acc / soma
        ant = cortes[-1] if cortes else 0
        livres = [(m, d) for m, d in cand if m > ant + 1.0 and abs(m - ideal) < 2.0]
        # perto do ideal, mas pausa longa vale mais
        c = min(livres, key=lambda v: abs(v[0] - ideal) - 1.5 * min(v[1], 0.5))[0] if livres else max(ideal, ant + 1.0)
        cortes.append(c)
    limites = [0] + cortes + [total + folga]
    shutil.copy(rot, rot + ".bak")
    for c, a, b in zip(cenas, limites, limites[1:]):
        c["duracao"] = round(b - a, 2)
    json.dump(R, open(rot, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"narração {total:.1f}s (fala de {ini:.2f} a {fim:.2f}), {len(cand)} respiros, {len(cenas)} cenas")
    for i, (c, a) in enumerate(zip(cenas, limites), 1):
        print(f"  {i:2d}  {a:6.2f}s +{c['duracao']:5.2f}s  {c.get('legenda','')[:60]}")

if __name__ == "__main__":
    main()
