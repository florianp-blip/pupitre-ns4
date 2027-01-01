#!/usr/bin/env python3
"""Mesure les prises d'effets (plan « effets ») : vitesse et profondeur des modulations, couleur, échos, réverbe, compresseur, rotor.
  python effets.py mesurer DOSSIER [motif]
  python effets.py comparer DOSSIER_NORD DOSSIER_NORRSKEN [motif]   deux lignes par prise : N = Nord, R = Norrsken
"""
import glob, json, os, re, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, hilbert
from analyse import TIERS, dB, bandes, spectre, mt, depart, harmoniques
OCT = [63, 125, 250, 500, 1000, 2000, 4000, 8000]; pui = lambda y: float((y ** 2).mean()) if len(y) else 1e-16
r1 = lambda v: [round(float(x), 1) for x in v]

def coul(s, sr):
    F, a = spectre(s[:, 0], sr); _, b = spectre(s[:, 1], sr); return bandes(F, a), bandes(F, b), F, (a + b) / 2
def vitesse(y, pas, lo=.05, hi=25):
    """ fréquence et part d'énergie de la modulation principale d'une courbe """
    y = y - y.mean(); N = 1 << 15; X = np.abs(np.fft.rfft(y * np.hanning(len(y)), N)) ** 2; f = np.fft.rfftfreq(N, pas); k = (f > max(lo, .8 / (len(y) * pas))) & (f < hi)
    if not k.any() or X[k].sum() < 1e-12: return 0., 0.
    i = np.nonzero(k)[0][np.argmax(X[k])]; p = X[(f > f[i] * .8) & (f < f[i] * 1.2)].sum() / X[k].sum(); return float(f[i]), float(p)
def env(x, sr, pas=.01, fen=.02):
    n, h = int(fen * sr), int(pas * sr); c = np.concatenate([[0], np.cumsum(x * x)]); i = np.arange(0, len(x) - n, h); return (c[i + n] - c[i]) / n
def etendue(y): return float(np.percentile(y, 95) - np.percentile(y, 5))
def spectro(x, sr, pas=.02, N=2048):
    h = int(pas * sr); w = np.hanning(N); S = np.array([np.abs(np.fft.rfft(x[i:i + N] * w)) ** 2 for i in range(0, len(x) - N, h)]); f = np.fft.rfftfreq(N, 1 / sr); b = [125 * 2 ** (k / 3) for k in range(0, 21)]
    return np.array([[dB(s[(f >= c * .891) & (f < c * 1.122)].sum() + 1e-9) for c in b] for s in S]), b

def modul(s, sr, n, sinus):
    r = {}; L, R = s[:, 0], s[:, 1]; eL, eR = dB(env(L, sr)), dB(env(R, sr)); eM = dB((env(L, sr) + env(R, sr)) / 2)
    f, p = vitesse(eM, .01); r["vol"] = [round(f, 2), round(etendue(eM), 1), round(p, 2)]
    f, p = vitesse(eL - eR, .01); r["pan"] = [round(f, 2), round(etendue(eL - eR), 1), round(p, 2)]; r["corr"] = round(float((L * R).mean() / np.sqrt(pui(L) * pui(R) + 1e-20)), 2)
    if sinus:
        f0 = mt(n); so = butter(2, [f0 * .7, f0 * 1.4], "band", fs=sr, output="sos"); q = []
        for c in (L, R):
            z = hilbert(sosfiltfilt(so, c)); fi = np.diff(np.unwrap(np.angle(z))) * sr / 2 / np.pi; a = np.abs(z[1:]); h = int(.005 * sr); m = len(fi) // h; w = a[:m * h].reshape(m, h) ** 2 + 1e-12; fi = (fi[:m * h].reshape(m, h) * w).sum(1) / w.sum(1); ce = 1200 * np.log2(np.clip(fi, f0 * .5, f0 * 2) / f0); ce = ce[10:-10]
            v, p = vitesse(ce, h / sr); q.append([round(v, 2), round(etendue(ce), 1), round(p, 2)])
        r["vib"] = q
        F, P = spectre(L, sr); k = np.argsort(P)[::-1]; pics = []
        for i in k:
            if len(pics) > 4: break
            if all(abs(F[i] - g) > 15 for g, _ in pics): pics.append((F[i], P[i]))
        r["raies"] = [(round(float(g)), round(float(dB(a) - dB(pics[0][1])))) for g, a in pics]
    else:
        S, b = spectro(L, sr); D = S - S.mean(0); D = D - D.mean(1, keepdims=True) * 0; U, W, V = np.linalg.svd(D, full_matrices=False); f, p = vitesse(U[:, 0], .02, hi=20); r["spec"] = [round(f, 2), round(p, 2)]
        r["bal"] = r1([np.percentile(D[:, j], 95) - np.percentile(D[:, j], 5) for j in range(0, 21, 2)])
        w = 10 ** (S / 10); c = np.log2((w * np.log2(np.array(b))).sum(1) / w.sum(1) + 1e-9); ce = 2 ** ((w * np.log2(np.array(b))).sum(1) / w.sum(1)); r["cen"] = [round(float(np.percentile(ce, q))) for q in (5, 50, 95)]
    return r
def echos(s, sr, d):
    """ échos d'une note brève : instant, niveau, gauche-droite, aigus """
    e = (env(s[:, 0], sr, .002, .01) + env(s[:, 1], sr, .002, .01)) / 2; ref = e[:int(d / .002) + 10].max(); y = dB(e / ref); out = []; i = int((d + .02) / .002); n = int(.03 / .002)
    while i < len(y) - n and len(out) < 8:
        if y[i] > -50 and y[i] == y[max(0, i - n):i + n].max():
            t = i * .002; a = s[int(t * sr):int((t + d) * sr)]
            if len(a) > 256: A, B, F, P = coul(a, sr); g = [dB(P[(F > lo) & (F < hi)].sum() + 1e-16) for lo, hi in ((60, 400), (400, 2000), (2000, 12000))]; out.append([round(t * 1000), round(float(y[i]), 1), round(float(dB(pui(a[:, 0])) - dB(pui(a[:, 1]))), 1)] + r1(np.array(g) - g[1]))
            i += n
        i += 1
    return out
def reverbe(s, sr, d):
    r = {}; i = int((d + .01) * sr); q = s[i:]; ref = pui(s[int(.005 * sr):int(d * sr)]); m = (env(q[:, 0], sr, .005, .02) + env(q[:, 1], sr, .005, .02)) / 2; r["queue"] = r1(dB(m[[min(len(m) - 1, int(t / .005)) for t in (0, .02, .05, .1, .2, .4, .8, 1.6, 3)]] / ref)); r["corr"] = round(float((q[:, 0] * q[:, 1]).mean() / np.sqrt(pui(q[:, 0]) * pui(q[:, 1]) + 1e-20)), 2); T = []
    for c in OCT:
        so = butter(3, [c / 1.41, min(c * 1.41, sr * .45)], "band", fs=sr, output="sos"); z = sosfiltfilt(so, q, axis=0); e = (z ** 2).sum(1); b = e[-int(.2 * sr):].mean(); E = np.cumsum((e - b)[::-1])[::-1]; E = dB(np.maximum(E, 1e-14) / max(E[0], 1e-14)); i1, i2 = np.argmax(E < -5), np.argmax(E < -25); T.append(round(float((i2 - i1) / sr * 3), 2) if i2 > i1 else None)
    r["t60"] = T; A, B, F, P = coul(q[:int(.5 * sr)], sr); r["couleur"] = A + B; return r

def prise(x, sr, t):
    k = t["id"]; e = t["notes"][0]; t0 = t.get("debut", 0); m = x.mean(1); u = depart(m, sr, t0 + e["t"]) or t0 + e["t"]; i = int(u * sr); d = e["d"]; s = lambda a, b: x[i + int(a * sr):i + int(b * sr)]; sin = k.endswith("sinus"); r = {}
    if k.startswith("delay"): r["echos"] = echos(s(0, d + 3.9), sr, d); return r
    if k.startswith("rev"): return reverbe(s(0, d + t["queue"]), sr, d)
    if k.startswith("comp"):
        r["marches"] = []
        for n in t["notes"]: j = i + int((n["t"] - e["t"]) * sr); y = lambda a, b: round(float(dB((x[j + int(a * sr):j + int(b * sr)] ** 2).mean() + 1e-16)), 1); r["marches"].append([y(0, .01), y(.01, .03), y(.05, .1), y(.3, .6)])
        return r
    if k.startswith("rotor"):
        r["lent"] = modul(s(1.5, 5.9), sr, e["n"], sin); r["vite"] = modul(s(10, 13.9), sr, e["n"], sin); q = dB(env(s(0, 14)[:, 0], sr)) - dB(env(s(0, 14)[:, 1], sr)); r["monte"] = [round(vitesse(q[int(a * 100):int(a * 100) + 100], .01, .5)[0], 1) for a in (5, 6.2, 6.7, 7.2, 8, 9, 10, 12)]
        if not sin: A, B, _, _ = coul(s(1, 13.9), sr); r["couleur"] = (A + B) / 2
        return r
    y = s(.3, d - .05); A, B, F, P = coul(y, sr); r["niv"] = round(float(dB(pui(y))), 1)
    if not sin: r["couleur"] = (A + B) / 2
    if k.startswith("mod"): r.update(modul(y, sr, e["n"], sin))
    if k.endswith("scie"): r["harm"] = r1(dB(harmoniques(F, P, mt(e["n"]), 20))); r["crete"] = round(float(20 * np.log10(np.abs(y).max() + 1e-9) - dB(pui(y))), 1)
    return r
def mesurer(dos, motif):
    out = {}
    for f in sorted(glob.glob(os.path.join(dos, "*.json"))):
        t = json.load(open(f)); w = f[:-5] + ".wav"
        if "notes" not in t or not os.path.exists(w) or not (re.search(motif, t["id"]) or t["id"].startswith("sec")): continue
        x, sr = sf.read(w, always_2d=True); x = x if x.shape[1] > 1 else np.repeat(x, 2, 1); out[t["id"]] = prise(x, sr, t)
    for k, r in out.items():   # couleur et niveau par rapport au son sans effet
        q = out.get("sec-" + k.split("-")[-1])
        if q and k[:4] != "sec-":
            if "couleur" in r: r["couleur"] = r1((dB(r["couleur"]) - dB(q["couleur"]))[3:])
            if "niv" in r: r["niv"] = round(r["niv"] - q["niv"], 1)
    return out
def ligne(r):
    p = []
    for k, v in r.items():
        if isinstance(v, dict): p.append("%s{%s}" % (k, ligne(v)))
        elif k in ("couleur", "harm", "bal") and not isinstance(v, np.ndarray): p.append(k + " " + " ".join("%.0f" % x for x in v))
        elif isinstance(v, np.ndarray): continue
        else: p.append(k + " " + str(v).replace(", ", ",").replace(" ", ""))
    return " | ".join(p)
if __name__ == "__main__":
    np.seterr(all="ignore")
    if sys.argv[1] == "mesurer":
        for k, r in mesurer(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ".").items(): print(k, ":", ligne(r))
    else:
        mo = sys.argv[4] if len(sys.argv) > 4 else "."; A, B = mesurer(sys.argv[2], mo), mesurer(sys.argv[3], mo)
        for k in A:
            if k in B: print("%s\n  N %s\n  R %s" % (k, ligne(A[k]), ligne(B[k])))
