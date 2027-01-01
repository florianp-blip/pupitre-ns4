#!/usr/bin/env python3
"""Compare le son lui-même, pas son volume : chaque note de Norrsken est posée sur celle du Nord, puis retranchée.
  python son.py DOSSIER_NORD DOSSIER_NORRSKEN        un bilan par prise, puis les notes les plus éloignées
  superposition : ce qui reste quand on retranche une note de l'autre (-20 dB : 99 % du son est identique), après
                  retrait du volume, du retard et de l'écart d'horloge entre les deux machines
  par bande     : la même chose pour chaque octave (63 Hz à 8 kHz), sans tenir compte d'un écart de couleur
  attaque, tenue, relâche : écart de timbre en dB, image par image (23 ms), tiers d'octave par tiers d'octave
"""
import glob, json, os, sys
import numpy as np, soundfile as sf
from analyse import TIERS, dB, depart, hauteur, mt
OCT = [63, 125, 250, 500, 1000, 2000, 4000, 8000]; U = 8

def cale(a, b, m, libre=False):
    """ retard (en points, à m près) à donner à b pour tomber sur a, au mieux sur les deux voies ; libre : polarité inconnue, rendue aussi """
    n = 1 << int(np.ceil(np.log2(len(a) + len(b)))); C = sum(np.fft.irfft(np.fft.rfft(a[:, c], n) * np.conj(np.fft.rfft(b[:, c], n)), n) for c in (0, 1)); m = int(m); v = np.concatenate([C[-m:], C[:m + 1]]); k = int(np.argmax(np.abs(v) if libre else v)); pol = -1. if v[k] < 0 else 1.; v = v * pol if libre else v
    if 0 < k < len(v) - 1: y = v[k - 1:k + 2]; f = (y[0] - y[2]) / (2 * (y[0] - 2 * y[1] + y[2]) + 1e-30)
    else: f = 0
    return (k - m + f, pol) if libre else k - m + f
def sur(y):   # suréchantillonne par U
    n = len(y); Y = np.fft.rfft(y, axis=0); Z = np.zeros((n * U // 2 + 1, y.shape[1]), complex); Z[:len(Y)] = Y; return np.fft.irfft(Z, n * U, axis=0) * U
def lit(y, pos):   # valeur de y (déjà suréchantillonné) aux positions demandées
    p = pos * U; i = np.clip(p.astype(int), 0, len(y) - 2); f = (p - i)[:, None]; return y[i] * (1 - f) + y[i + 1] * f
def pose(a, y, sr, r0, f0):
    """ aligne y sur a : polarité, retard, puis dérive d'horloge affinée sur des tranches de 120 ms, à un quart de période près """
    L = len(a); q = int(.05 * sr); base = np.arange(L) + q; Y = sur(y); k, pol = cale(a, lit(Y, base + r0 * np.arange(L)), .03 * sr, True); d, r = -k, r0; Y = Y * pol; m = max(4, .25 * sr / f0)
    for _ in range(3):
        w = lit(Y, base + d + r * np.arange(L)); T = int(.12 * sr); t, e, p = [], [], []
        for s in range(0, L - T, T // 2):
            h = np.hanning(T)[:, None]; A, B = a[s:s + T] * h, w[s:s + T] * h; k = cale(A, B, m)
            if abs(k) < m - 1: t.append(s + T / 2); e.append(-k); p.append(float((A * A).sum()))
        if len(t) < 2: break
        t, e, p = map(np.array, (t, e, p)); p = np.sqrt(p / p.max()); S = np.polyfit(t, e, 1, w=p) if len(t) > 4 else [0, np.average(e, weights=p)]
        d += S[1]; r += S[0]
    return lit(Y, base + d + r * np.arange(L)), r, pol
def images(x, sr):
    N = 2048; H = N // 2; w = np.hanning(N); f = np.fft.rfftfreq(N, 1 / sr); B = np.array([(f >= c * 2 ** (-1 / 6)) & (f < c * 2 ** (1 / 6)) for c in TIERS], float)
    k = max(1, (len(x) - N) // H + 1); return np.array([sum(B @ (np.abs(np.fft.rfft(x[i * H:i * H + N, c] * w)) ** 2) for c in (0, 1)) / (w @ w) / N * 2 for i in range(k)])
def ecart(A, B, sol, g):
    """ écart quadratique de couleur, image par image, là où le Nord dépasse le souffle et reste à moins de 45 dB de son maximum """
    k = min(len(A), len(B)); a, b = dB(A[:k]), dB(B[:k]) - g; u = (a > sol + 8) & (a > a.max(1, keepdims=True) - 40); e = np.where(u, b - a, 0); return (float((e ** 2).sum()), int(u.sum()))
def une(x, y, sr, ex, ey, tx, ty, sol):
    ms = []
    for s, e, t0 in ((x, ex, tx), (y, ey, ty)):
        m = s.mean(1); t = depart(m if np.abs(m).max() > .2 * np.abs(s).max() else s[:, 0], sr, t0 + e["t"])
        if t is None: return None
        ms.append(t)
    d = ex["d"]; D = min(d, 2.0) - .03; i, j = [int(t * sr) for t in ms]; q = int(.05 * sr); L = int(D * sr)
    if i + L > len(x) or j - q < 0 or j + L + q > len(y): return None
    a = x[i:i + L]; z, r, pol = pose(a, y[j - q:j + L + q], sr, -3.3e-4, mt(ex["n"])); g = [float((a[:, c] @ z[:, c]) / (z[:, c] @ z[:, c] + 1e-20)) for c in (0, 1)]
    bruit = float((10 ** (sol / 10)).sum()) * L; res = a - z * g; E = float((a * a).sum()); R = max(1e-9, float((res * res).sum()) - bruit)
    fa, fz = np.fft.rfft(a * np.hanning(L)[:, None], axis=0), np.fft.rfft(z * np.hanning(L)[:, None], axis=0); f = np.fft.rfftfreq(L, 1 / sr); bd = []
    for o in OCT:
        k = (f >= o / 2 ** .5) & (f < o * 2 ** .5); p = sum(float((np.abs(fa[k, c]) ** 2).sum()) for c in (0, 1)); s = sum(10 ** (v / 10) for v, t in zip(sol, TIERS) if o / 2 ** .5 <= t < o * 2 ** .5) * L * L * .375 / 2
        if p < 30 * s or p < 1e-5 * sum(float((np.abs(fa[:, c]) ** 2).sum()) for c in (0, 1)): bd.append(None); continue
        rr = sum(float((np.abs(fa[k, c]) ** 2).sum()) - abs(np.vdot(fz[k, c], fa[k, c])) ** 2 / (float((np.abs(fz[k, c]) ** 2).sum()) + 1e-20) for c in (0, 1)); bd.append(float(dB(max(1e-6, (rr - s) / p))))
    Ia, Ib = images(x[i:i + int((d - .02) * sr)], sr), images(y[j:j + int((d - .02) * sr)], sr); G = float(np.median(dB(Ib.sum(1)[:len(Ia)]) - dB(Ia.sum(1)[:len(Ib)])))
    k = int((d + .002) * sr); rel = ecart(images(x[i + k:i + k + int(.2 * sr)], sr), images(y[j + k:j + k + int(.2 * sr)], sr), sol, G)
    lr = [float(dB((s[:, 0] ** 2).sum()) - dB((s[:, 1] ** 2).sum())) for s in (a, z)]; co = [float((s[:, 0] * s[:, 1]).sum() / np.sqrt((s[:, 0] ** 2).sum() * (s[:, 1] ** 2).sum() + 1e-30)) for s in (a, z)]
    return dict(n=ex["n"], v=ex["v"], reste=float(dB(R / E)), bandes=bd, att=ecart(Ia[:5], Ib[:5], sol, G), ten=ecart(Ia[5:], Ib[5:], sol, G), rel=rel, derive=1731.2 * r, pol=pol, lr=lr[1] - lr[0], co=co[1] - co[0])
q = lambda l: (sum(x[0] for x in l) / max(1, sum(x[1] for x in l))) ** .5
if __name__ == "__main__":
    pire = []; tout = []
    print("%-34s %6s | %s | %5s %5s %5s | %6s %5s %5s" % ("prise", "super.", " ".join("%4s" % (o if o < 1000 else "%dk" % (o // 1000)) for o in OCT), "att.", "tenue", "rel.", "cents", "L/R", "larg."))
    for fx in sorted(glob.glob(os.path.join(sys.argv[1], "*.json"))):
        fy = os.path.join(sys.argv[2], os.path.basename(fx))
        if not os.path.exists(fy) or not os.path.exists(fx[:-5] + ".wav") or not os.path.exists(fy[:-5] + ".wav"): continue
        A, B = json.load(open(fx)), json.load(open(fy))
        if "notes" not in A: continue
        x, sr = sf.read(fx[:-5] + ".wav", always_2d=True); y, s2 = sf.read(fy[:-5] + ".wav", always_2d=True); x, y = [np.repeat(z, 2, 1)[:, :2] if z.shape[1] < 2 else z[:, :2] for z in (x, y)]
        if s2 != sr: sys.exit("cadences différentes : %d et %d" % (sr, s2))
        tx, ty = A.get("debut", 0), B.get("debut", 0); z = x[int(.02 * sr):int((tx + .35) * sr)]; sol = dB(images(z, sr).mean(0)); l = []
        for e, h in zip(A["notes"], B["notes"]):
            r = une(x, y, sr, e, h, tx, ty, sol)
            if r: l.append(r); r["id"] = A["id"]
        if not l: continue
        tout += l; md = lambda k: float(np.median([r[k] for r in l])); bb = [[r["bandes"][i] for r in l if r["bandes"][i] is not None] for i in range(len(OCT))]
        print("%-34s %5.0f  | %s | %5.1f %5.1f %5.1f | %+6.2f %+5.1f %+5.2f" % (A["id"][-34:], md("reste"), " ".join("%4.0f" % np.median(b) if b else "   ·" for b in bb), q([r["att"] for r in l]), q([r["ten"] for r in l]), q([r["rel"] for r in l]), md("derive"), md("lr"), md("co")))
    if tout:
        print("\nensemble : superposition médiane %.0f dB, attaque %.1f dB, tenue %.1f dB, relâche %.1f dB (%d notes)" % (np.median([r["reste"] for r in tout]), q([r["att"] for r in tout]), q([r["ten"] for r in tout]), q([r["rel"] for r in tout]), len(tout)))
        sg = {}
        for r in tout: sg.setdefault(r["n"], []).append(r["pol"])
        print("  polarité par note : " + " ".join("%d%s" % (n, "+" if min(l) > 0 else "-" if max(l) < 0 else "?") for n, l in sorted(sg.items())))
        for v in sorted({r["v"] for r in tout}): l = [r for r in tout if r["v"] == v]; print("  force %3d : superposition %.0f, attaque %.1f, tenue %.1f, relâche %.1f" % (v, np.median([r["reste"] for r in l]), q([r["att"] for r in l]), q([r["ten"] for r in l]), q([r["rel"] for r in l])))
        print("notes les plus éloignées (timbre de l'attaque et de la tenue) :")
        for r in sorted(tout, key=lambda r: -q([r["att"], r["ten"]]))[:10]: print("  %-32s %3d v%-3d super. %4.0f  attaque %.1f tenue %.1f relâche %.1f" % (r["id"][-32:], r["n"], r["v"], r["reste"], q([r["att"]]), q([r["ten"]]), q([r["rel"]])))
