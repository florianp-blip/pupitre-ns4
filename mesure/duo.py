#!/usr/bin/env python3
"""Ajuste finement les deux voix de l'unisson sur le Nord : vitesse, retard et place de chacune.
  python duo.py DOSSIER_NORD RENDU_SEULE RENDU_DESSUS PRISE…
     RENDU_SEULE  : rendre.mjs avec UNI=0          RENDU_DESSUS : rendre.mjs avec UNI=0 VOISIN=1
"""
import json, os, re, sys
import numpy as np, soundfile as sf
from scipy.optimize import least_squares
from analyse import dB, depart, mt
from son import sur, lit
if __name__ == "__main__":
    nord, seule, dessus = sys.argv[1:4]
    for p in sys.argv[4:]:
        t = json.load(open(os.path.join(nord, p + ".json"))); X = [sf.read(os.path.join(d, p + ".wav"), always_2d=True) for d in (nord, seule, dessus)]; sr = X[0][1]; u0 = int(re.search(r"(\d)$", p).group(1)); ck = -.57 / 1731.2
        for e in t["notes"]:
            dn = depart(X[0][0].mean(1), sr, t.get("debut", 0) + e["t"]); ds = depart(X[1][0].mean(1), sr, e["t"])
            if dn is None or ds is None: continue
            L = int((min(e["d"], 2.4) - .05) * sr); q = int(.05 * sr); i, j = int(dn * sr), int(ds * sr); a = X[0][0][i:i + L]; base = np.arange(L) + q; V = [sur(x[0][j - q:j + L + q]) for x in X[1:]]; ar = np.arange(L); E = float((a * a).sum())
            S = 1e5 * sr / 44100
            def voix(v): return [lit(V[w], base + v[2 * w] * 10 + v[2 * w + 1] / S * ar) for w in (0, 1)]
            def gains(z): return [np.linalg.lstsq(np.stack([z[0][:, c], z[1][:, c]], 1), a[:, c], rcond=None)[0] for c in (0, 1)]
            def reste(v):
                z = voix(v); g = gains(z); return np.concatenate([a[:, c] - z[0][:, c] * g[c][0] - z[1][:, c] * g[c][1] for c in (0, 1)])[::3] / np.sqrt(E / 3)
            def essai(d): return [d / 10, (ck + u0 / 1731.2) * S, d / 10, (ck - u0 / 1731.2) * S]
            pas = .00008 * sr; cout = [(float((reste(np.array(essai(d))) ** 2).sum()), d) for d in np.arange(-.006 * sr, .006 * sr, pas)]; best = None
            for _, d in sorted(cout)[:2]:
                v0 = essai(d); r = least_squares(reste, v0, method="lm", diff_step=1e-3, max_nfev=80)
                if best is None or r.cost < best[0].cost: best = r, v0
            r, v0 = best; z = voix(r.x); g = gains(z); o = lambda w: (r.x[2 * w + 1] / S - ck) * 1731.2
            print("%s %d : reste %.1f dB (départ %.1f) | voix %+.2f c, gauche %+.2f droite %+.2f | ajoutée %+.2f c, retard %+.3f ms, gauche %+.2f droite %+.2f" % (p[-8:], e["n"], float(dB((reste(r.x) ** 2).sum())), float(dB((reste(np.array(v0)) ** 2).sum())), o(0), g[0][0], g[1][0], o(1), (r.x[2] - r.x[0]) * 10 / sr * 1000 * -1, g[0][1], g[1][1]), flush=True)
