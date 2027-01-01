#!/usr/bin/env python3
"""Retrouve les filtres du Nord en comparant des prises qui jouent les mêmes notes.
  python filtre.py ecart DOSSIER REF PRISE...            réponse de chaque prise par rapport à REF (ou autre/dossier/REF), harmonique par harmonique
  python filtre.py canaux NORD REND0 REND1 PRISE...      part de chaque canal du son d'origine dans chaque prise du Nord
REND0 et REND1 : les mêmes prises rendues par Norrsken avec un seul canal (VAR=0 NU=1, puis VAR=1 NU=1)
"""
import json, os, sys
import numpy as np, soundfile as sf
from scipy.linalg import solve
from analyse import depart, mt, dB
def ouvre(dos, k):
    t = json.load(open(os.path.join(dos, k + ".json"))); x, sr = sf.read(os.path.join(dos, k + ".wav"), always_2d=True); return t, x, sr
def morceaux(dos, k, dur=.9):
    t, x, sr = ouvre(dos, k); t0 = t.get("debut", 0); r = []
    for e in t["notes"]:
        u = depart(np.abs(x).max(1), sr, t0 + e["t"]); d = min(dur, e["d"] - .03); i = int((u - .004) * sr) if u else 0; r.append(x[i:i + int(d * sr)] if u else None)
    return t, r, sr
def raies(y, sr, f0, hmax=40):
    """ amplitude complexe de chaque harmonique par fenêtres de 60 ms """
    N, H = int(.06 * sr), int(.03 * sr); w = np.hanning(N); n = (len(y) - N) // H; hs = np.arange(1, min(hmax, int(.42 * sr / f0)) + 1); tt = np.arange(N) / sr
    E = np.exp(-2j * np.pi * np.outer(hs * f0, tt)) * w * 2 / w.sum(); o = np.stack([E @ y[j * H:j * H + N] * np.exp(-2j * np.pi * hs * f0 * j * H / sr) for j in range(n)], 1); return hs * f0, o
def tiers(f, g, p, pas=6):
    b = np.round(pas * np.log2(f / 1000)); return [(round(1000 * 2 ** (k / pas)), float(np.average(g[b == k], weights=p[b == k])), float(np.ptp(g[b == k])), int((b == k).sum())) for k in sorted(set(b))]
def ecart(dos, ref, prises):
    t, A, sr = morceaux(*(os.path.split(ref) if os.sep in ref else (dos, ref))); T = {}
    for k in prises:
        u, B, _ = morceaux(dos, k); F, G, W = [], [], []; ou = {(e["n"], e["v"]): a for e, a in zip(t["notes"], A)}
        for e, a, b in ((e, ou.get((e["n"], e["v"])), b) for e, b in zip(u["notes"], B)):
            if a is None or b is None: continue
            f0 = mt(e["n"]); f, X = raies(a.mean(1), sr, f0); _, Y = raies(b.mean(1), sr, f0); px, py = (np.abs(X[:, 2:14]) ** 2).mean(1), (np.abs(Y[:, 2:14]) ** 2).mean(1); ok = (px > max(px.max() * 1e-6, 1e-10)) & (py > 1e-10); F += list(f[ok]); G += list(dB(py / px)[ok]); W += list(np.ones(ok.sum()))
        T[k] = tiers(np.array(F), np.array(G), np.array(W))
    fr = sorted({r[0] for v in T.values() for r in v}); print("Hz    " + " ".join("%7s" % k.split("-")[-1][-7:] for k in prises) + "   (dispersion)")
    for f in fr: q = {k: {r[0]: r for r in v}.get(f) for k, v in T.items()}; print("%5d " % f + " ".join("%+7.1f" % q[k][1] if q[k] else "      ·" for k in prises) + "   " + " ".join("%.1f" % q[k][2] if q[k] else "·" for k in prises))

def derive(y, xs, sr, f0):
    """ écart de vitesse entre deux prises de la même note, par la rotation de phase des harmoniques """
    f, Y = raies(y, sr, f0, 24); num = den = 0
    for x in xs:
        _, X = raies(x, sr, f0, 24); q = Y * np.conj(X); r = (q[:, 2:] * np.conj(q[:, 1:-1])); n = min(r.shape[1], 14); s = r[:, :n].sum(1); ph = np.angle(s); w = np.abs(s) * f ** 2; w[f > 4000] = 0; num += (w * ph / (2 * np.pi * f * .03)).sum(); den += w.sum()
    return num / den
def decale(x, r, tau, n):
    """ x relu à la vitesse (1 + r) avec un retard tau, en échantillons """
    N = len(x); X = np.fft.rfft(x, 2 * N); up = np.fft.irfft(np.concatenate([X, np.zeros(6 * N)]) , 16 * N)[:8 * N] * 8; p = (np.arange(n) * (1 + r) - tau) * 8; return np.interp(p, np.arange(8 * N), up, 0, 0)
def resoudre(D, L, av, tours, d0):
    """ cherche ensemble le retard de chaque note et les deux filtres ; d0 : mélange de départ """
    idx = np.subtract.outer(np.arange(L), np.arange(L)); h = np.zeros(2 * L); h[av], h[L + av] = d0; tau = np.zeros(len(D)); S = []
    for y, a, b in D:
        N = 1 << int(np.ceil(np.log2(2 * len(y) + 2 * L))); S.append((N, np.fft.rfft(y, N), np.fft.rfft(a, N), np.fft.rfft(b, N), np.arange(N // 2 + 1) * 2j * np.pi / N, 1 / (y ** 2).sum()))
    for tour in range(tours):
        H0, H1 = {}, {}; R = np.zeros((2 * L, 2 * L)); v = np.zeros(2 * L)
        for q, (N, Y, A, B, w, g) in enumerate(S):
            if N not in H0: H0[N], H1[N] = np.fft.rfft(h[:L], N), np.fft.rfft(h[L:], N)
            C = np.roll(np.fft.irfft(Y * np.conj(A * H0[N] + B * H1[N]), N), 600)[:1200]; lim = C if tour == 0 else C[max(0, int(tau[q] + 600) - 30):int(tau[q] + 600) + 31]; i = int(np.argmax(lim)) + (0 if tour == 0 else max(0, int(tau[q] + 600) - 30)); i = min(max(i, 1), 1198); tau[q] = i - 600 + (C[i - 1] - C[i + 1]) / (2 * (C[i - 1] - 2 * C[i] + C[i + 1]) + 1e-30)
        tau2 = tau - (np.median(tau) if tour else 0) * 0
        for q, (N, Y, A, B, w, g) in enumerate(S):
            d = np.exp(-w * tau2[q]); U, W = A * d, B * d; t = lambda X: np.fft.irfft(X, N); R[:L, :L] += g * t(np.abs(U) ** 2)[idx % N]; R[L:, L:] += g * t(np.abs(W) ** 2)[idx % N]; R[:L, L:] += g * t(W * np.conj(U))[(-idx.T) % N if False else idx % N] * 0 + g * t(np.conj(U) * W)[idx % N]
            v[:L] += g * t(Y * np.conj(U))[:L]; v[L:] += g * t(Y * np.conj(W))[:L]
        R[L:, :L] = R[:L, L:].T; h = solve(R + np.eye(2 * L) * np.trace(R) / (2 * L) * 1e-6, v, assume_a="pos")
    res = []
    for q, (N, Y, A, B, w, g) in enumerate(S): d = np.exp(-w * tau[q]); e = np.fft.irfft(Y - (A * np.fft.rfft(h[:L], N) + B * np.fft.rfft(h[L:], N)) * d, N); res.append(float(dB((e ** 2).sum() * g)))
    return res, h
def canaux(nord, r0, r1, prises, L=512, av=48):
    for k in prises:
        t, Y, sr = morceaux(nord, k); _, xa, _ = ouvre(r0, k); _, xb, _ = ouvre(r1, k); D = []; vit = []
        for e, y in zip(t["notes"], Y):
            if y is None: continue
            u = depart(np.maximum(np.abs(xa), np.abs(xb)).max(1), sr, e["t"]); i = int((u - .004) * sr); m = len(y); a, b = xa[i:i + m].mean(1), xb[i:i + m].mean(1); y = y.mean(1)[:len(a)]; r = derive(y, (a, b), sr, mt(e["n"])); vit.append((e["n"], round(r * 1e6))); D.append((y, decale(a, r, 0, len(y)), decale(b, r, 0, len(y))))
        best = None
        for d0 in ((1, 0), (0, 1), (1, 1), (1, -1), (-1, 0), (0, -1), (-1, -1), (-1, 1)):
            x = resoudre(D, L, av, 4, d0) + (d0,)
            if best is None or np.mean(x[0]) < np.mean(best[0]): best = x
        print("départ retenu :", best[2]); res, h = resoudre(D, L, av, 14, best[2]); print("vitesse (ppm) :", " ".join("%d:%+d" % q for q in vit))
        f = [60, 90, 130, 200, 300, 450, 650, 900, 1300, 1900, 2700, 3900, 5500, 7800]; E = np.exp(-2j * np.pi * np.outer(f, np.arange(L) - av) / sr); a, b = E @ h[:L], E @ h[L:]
        print("## %s  reste %s dB" % (k, " ".join("%.0f" % v for v in res))); print("  Hz      " + " ".join("%6d" % v for v in f)); print("  canal 0 " + " ".join("%6.1f" % (2 * dB(abs(v)) ) for v in a)); print("  canal 1 " + " ".join("%6.1f" % (2 * dB(abs(v))) for v in b)); print("  phase 1-0 " + " ".join("%5.0f°" % np.degrees(np.angle(v * np.conj(u))) for u, v in zip(a, b)))
if __name__ == "__main__":
    if sys.argv[1] == "ecart": ecart(sys.argv[2], sys.argv[3], sys.argv[4:])
    else: canaux(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:])
