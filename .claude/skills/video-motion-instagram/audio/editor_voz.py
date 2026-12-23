#!/usr/bin/env python3
"""
Editor de voz e locução: limpa, suaviza e dá "ar" à voz SEM trocar o timbre.

Uso:
  python3 editor_voz.py entrada.(ogg|m4a|mp3|wav|mp4) saida.wav [--preset ar] [opções]

Presets:
  natural  limpeza + nivelamento, quase sem cor (para quem já grava bem)
  suave    (padrão) limpa, tira aspereza e chiado de "s", brilho leve, pausas enxutas
  ar       voz aerada e próxima: agudos reconstruídos, menos aspereza, calor nos graves,
           ambiência curtinha. Mantém o timbre, só deixa mais "respirado" e humano
  radio    mais presença e compressão, voz na frente (bom para fundo com música alta)

Opções (sobrepõem o preset):
  --pausa-max 0.45   encurta pausas maiores que isso (s); 0 = não mexe nas pausas
  --ar 0..2          intensidade do brilho/ar reconstruído
  --ambiencia 0..1   sala curtinha que tira o "seco de celular" (0 = seca)
  --lufs -14         volume final (Reels/TikTok: -14)
  --comparar         também gera saida_AB.wav: 6 s originais, 6 s tratados, alternando

Etapas: decodifica 48 kHz mono -> remove ruído com rede neural de fala (arquivo
voz-limpa.rnnn ao lado deste script) + FFT leve -> tira estalos de boca -> filtro de
graves -> tira embolado (250 Hz) e aspereza (4,5 kHz) -> de-esser -> calor/presença
-> reconstrói agudos acima de 7 kHz (exciter) + "ar" em 11 kHz -> compressão suave ->
abaixa respiros entre frases -> encurta pausas longas -> ambiência opcional ->
loudnorm em duas passadas. Imprime um relatório antes/depois.
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
MODELO = os.path.join(AQUI, "voz-limpa.rnnn")
SR = 48000

PRESETS = {
    "natural": dict(nr=0.7, fft=8, mud=-1.5, aspero=-1.0, deess=0.3, calor=0.0, presenca=0.5, ar=0.4, comp=2.0, gate=0.5, pausa_max=0.0, ambiencia=0.0),
    "suave":   dict(nr=0.85, fft=10, mud=-2.5, aspero=-2.0, deess=0.45, calor=0.5, presenca=1.0, ar=1.0, comp=2.5, gate=0.6, pausa_max=0.5, ambiencia=0.0),
    "ar":      dict(nr=0.9, fft=12, mud=-3.0, aspero=-2.5, deess=0.5, calor=1.2, presenca=0.5, ar=2.4, comp=2.6, gate=0.7, pausa_max=0.45, ambiencia=0.25),
    "radio":   dict(nr=0.9, fft=12, mud=-2.0, aspero=-1.0, deess=0.5, calor=1.5, presenca=2.5, ar=1.0, comp=3.5, gate=0.7, pausa_max=0.4, ambiencia=0.0),
}

def opt(a, nome, tipo=float, padrao=None):
    return tipo(a[a.index(nome) + 1]) if nome in a else padrao

def ff(*args, capture=False):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-y", *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg falhou:\n" + r.stderr[-1500:])
    return r.stderr

def ler(arq):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def gravar(x, arq):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", arq],
                   input=x.astype(np.float32).tobytes(), check=True)

def medir(arq):
    e = ff("-i", arq, "-af", "astats=measure_overall=Noise_floor+RMS_level:measure_perchannel=0,ebur128", "-f", "null", "-")
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    nf = re.findall(r"Noise floor dB: (-?[\d.inf]+)", e)
    x = ler(arq)
    S = np.abs(np.fft.rfft(x[: SR * 30])) ** 2; f = np.fft.rfftfreq(min(len(x), SR * 30), 1 / SR)
    ar = 10 * np.log10(S[(f > 8000) & (f < 16000)].sum() / S.sum() + 1e-12)
    try: ruido = f"{float(nf[-1]):.1f}"
    except Exception: ruido = "silêncio"
    return dict(lufs=float(lufs[-1]) if lufs else None, ruido=ruido, ar=round(float(ar), 1), dur=round(len(x) / SR, 2))

def cadeia(p):
    f = ["highpass=f=80:p=2"]
    if os.path.exists(MODELO) and p["nr"] > 0:
        f.append(f"arnndn=m='{MODELO}':mix={p['nr']}")
    if p["fft"] > 0:
        f.append(f"afftdn=nf=-45:nr={p['fft']}:tn=1")
    f.append("adeclick=w=55:o=75")
    if p["calor"]: f.append(f"equalizer=f=170:t=q:w=1.0:g={p['calor']}")
    f.append(f"equalizer=f=260:t=q:w=1.3:g={p['mud']}")
    if p["presenca"]: f.append(f"equalizer=f=2600:t=q:w=1.2:g={p['presenca']}")
    f.append(f"equalizer=f=4600:t=q:w=1.6:g={p['aspero']}")
    f.append(f"deesser=i={p['deess']}:m=0.5:f=0.5")
    if p["ar"] > 0:
        # exciter recria os harmônicos agudos que o celular/WhatsApp corta; o shelf em 12 kHz dá o "ar"
        f.append(f"aexciter=amount={0.6 * p['ar']:.2f}:drive=6:freq=7500:ceil=16000:blend=0")
        f.append(f"highshelf=f=12000:g={2.5 * p['ar']:.1f}")
        f.append("lowpass=f=17500")
    f.append(f"acompressor=threshold=-22dB:ratio={p['comp']}:attack=12:release=180:knee=6:makeup=2")
    if p["gate"]:
        f.append(f"agate=threshold=0.012:ratio=1.8:range={1 - p['gate'] * 0.7:.2f}:attack=8:release=160:knee=4")
    return ",".join(f)

def encurtar_pausas(x, maxp):
    if maxp <= 0: return x, 0.0
    w = int(SR * 0.01); n = len(x) // w
    db = 20 * np.log10(np.sqrt((x[: n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    db = np.convolve(db, np.ones(5) / 5, "same")
    thr = max(np.percentile(db, 20) + 4, np.percentile(db, 60) - 25)
    low = db < thr
    cortes = []; i = 0
    while i < n:
        if low[i]:
            j = i
            while j < n and low[j]: j += 1
            dur = (j - i) * 0.01
            if dur > maxp and i > 0 and j < n:          # só pausas entre falas
                sobra = dur - maxp
                meio = (i + j) / 2 * 0.01
                cortes.append((meio - sobra / 2, meio + sobra / 2))
            i = j
        else:
            i += 1
    if not cortes: return x, 0.0
    xf = int(SR * 0.015); out = []; pos = 0
    for a, b in cortes:
        a, b = int(a * SR), int(b * SR)
        out.append(x[pos:a]); pos = b
    out.append(x[pos:])
    y = out[0]
    rampa = np.linspace(0, 1, xf, dtype=np.float32)
    for seg in out[1:]:
        if len(y) > xf and len(seg) > xf:
            y = np.concatenate([y[:-xf], y[-xf:] * (1 - rampa) + seg[:xf] * rampa, seg[xf:]])
        else:
            y = np.concatenate([y, seg])
    return y, sum(b - a for a, b in cortes)

def main():
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    ent, sai = a[0], a[1]
    p = dict(PRESETS[opt(a, "--preset", str, "suave")])
    for k, nome in [("pausa_max", "--pausa-max"), ("ar", "--ar"), ("ambiencia", "--ambiencia")]:
        if nome in a: p[k] = opt(a, nome)
    lufs = opt(a, "--lufs", float, -14.0)
    tmp = tempfile.mkdtemp()
    base = os.path.join(tmp, "base.wav"); ff("-v", "error", "-i", ent, "-vn", "-ac", "1", "-ar", str(SR), base)
    antes = medir(base)

    t1 = os.path.join(tmp, "t1.wav"); ff("-v", "error", "-i", base, "-af", cadeia(p), "-ar", str(SR), t1)
    y, cortado = encurtar_pausas(ler(t1), p["pausa_max"])
    t2 = os.path.join(tmp, "t2.wav"); gravar(y, t2)

    amb = p["ambiencia"]
    pre = f"aecho=1.0:{0.9:.2f}:23|41|67:{0.16 * amb:.3f}|{0.11 * amb:.3f}|{0.07 * amb:.3f}," if amb > 0 else ""
    e = ff("-i", t2, "-af", f"{pre}loudnorm=I={lufs}:TP=-1.5:LRA=8:print_format=json", "-f", "null", "-")
    m = json.loads(e[e.rindex("{"): e.rindex("}") + 1])
    ln = (f"loudnorm=I={lufs}:TP=-1.5:LRA=8:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    ff("-v", "error", "-i", t2, "-af", pre + ln, "-ar", str(SR), "-ac", "1", sai)
    depois = medir(sai)

    if "--comparar" in a:
        ab = re.sub(r"\.\w+$", "", sai) + "_AB.wav"
        o, d = ler(base), ler(sai)
        o = o / (np.sqrt((o ** 2).mean()) + 1e-9) * np.sqrt((d ** 2).mean())   # mesmo volume p/ comparar justo
        bloco = SR * 6; partes = []
        for k in range(0, min(len(o), len(d)), bloco):
            partes += [o[k:k + bloco], np.zeros(SR // 3, np.float32), d[k:k + bloco], np.zeros(SR // 2, np.float32)]
        gravar(np.clip(np.concatenate(partes), -1, 1), ab)
        print("comparação A/B:", ab)

    print(f"preset {opt(a, '--preset', str, 'suave')} | rede neural: {'sim' if os.path.exists(MODELO) else 'NÃO (arquivo .rnnn ausente)'}")
    print(f"{'':12}{'antes':>10}{'depois':>10}")
    print(f"{'volume LUFS':12}{antes['lufs']:>10}{depois['lufs']:>10}")
    print(f"{'ruído dB':12}{antes['ruido']:>10}{depois['ruido']:>10}")
    print(f"{'ar 8-16k dB':12}{antes['ar']:>10}{depois['ar']:>10}")
    print(f"{'duração s':12}{antes['dur']:>10}{depois['dur']:>10}   (pausas encurtadas: {cortado:.2f}s)")

if __name__ == "__main__":
    main()
