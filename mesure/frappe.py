#!/usr/bin/env python3
"""Trouve quelle frappe de relâche le Nord a jouée, en la comparant à chacune de celles du piano.
  python frappe.py DOSSIER_NORD journal.jsonl RENDU_KF0 RENDU_KF1 …      (rendus faits avec KF=0, 1, 2…)
une ligne par note : ce que le moteur savait au lâcher, puis la frappe la plus proche et l'écart (dB) de chacune
"""
import json, os, sys
import numpy as np, soundfile as sf
from analyse import TIERS, dB, depart
def im(x, sr):
    N = 1024; H = 256; w = np.hanning(N); f = np.fft.rfftfreq(N, 1 / sr); B = np.array([(f >= c * 2 ** -.5) & (f < c * 2 ** .5) for c in (88, 125, 177, 250, 354, 500, 707, 1000, 1414, 2000, 2828, 4000, 5657, 8000)], float)
    return np.array([sum(B @ (np.abs(np.fft.rfft(x[i:i + N, c] * w)) ** 2) for c in (0, 1)) / (w @ w) / N for i in range(0, len(x) - N + 1, H)])
def prises(d, id_):
    j = os.path.join(d, id_ + ".json")
    if not os.path.exists(j): return None
    t = json.load(open(j)); x, sr = sf.read(j[:-5] + ".wav", always_2d=True); return t, x, sr
def part(t, x, sr, e, t0):
    m = x.mean(1); m = m if np.abs(m).max() > .2 * np.abs(x).max() else x[:, 0]; d = depart(m, sr, t0 + e["t"])
    if d is None: return None
    i = int((d + e["d"]) * sr); return im(x[i + int(.008 * sr):i + int(.24 * sr)], sr), float((x[i - int(.06 * sr):i] ** 2).mean())
if __name__ == "__main__":
    nord, jour, rk = sys.argv[1], [json.loads(l) for l in open(sys.argv[2])], sys.argv[3:]; cache = {}
    def lu(d, k):
        if (d, k) not in cache: cache[d, k] = prises(d, k)
        return cache[d, k]
    vus = {}
    for j in jour:
        A = lu(nord, j["id"])
        if not A: continue
        t, x, sr = A; c = vus.setdefault((j["id"], j["n"], j["v"]), 0); vus[j["id"], j["n"], j["v"]] += 1; l = [e for e in t["notes"] if e["n"] == j["n"] and e["v"] == j["v"]]
        if c >= len(l): continue
        e = l[c]; t0 = t.get("debut", 0); z = x[int(.02 * sr):int((t0 + .35) * sr)]; sol = im(z, sr).mean(0); a = part(t, x, sr, e, t0)
        if a is None: continue
        a, ref = a; u = a > sol * 6; u &= a > a.max() * 1e-5
        if u.sum() < 12: continue
        r = []
        for k, d in enumerate(rk[:len(j["t"])]):
            B = lu(d, j["id"]); b = B and part(*B, e, B[0].get("debut", 0))
            if not b: r.append((99, 0)); continue
            q = dB(np.maximum(b[0][:len(a)], sol / 60)) - dB(a[:len(b[0])]); w = q[u[:len(q)]]; g = float(np.median(w)); r.append((float(np.sqrt(np.minimum((w - g) ** 2, 400).mean())), g - float(dB(b[1]) - dB(ref))))
        o = int(np.argmin([v[0] for v in r])); s = {k: j[k] for k in ("n", "v", "r", "T", "X", "p5", "niv", "gp", "b", "bk", "a0")}
        print(json.dumps(dict(id=j["id"], **{k: round(v, 2) if isinstance(v, float) else v for k, v in s.items()}, t=j["t"], p=j["p"], a=j["a"], k=o, e=[round(v[0], 1) for v in r], g=round(r[o][1], 1)), separators=(",", ":")))
