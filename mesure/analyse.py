#!/usr/bin/env python3
"""Mesure les notes d'une ou plusieurs prises : hauteur, niveau, déclin, spectre, stéréo, relâche.
  python analyse.py mesurer DOSSIER...                 écrit mesures.json dans chaque dossier, affiche un tableau court
  python analyse.py comparer DOSSIER_NORD DOSSIER_NORRSKEN   écarts note par note, après retrait d'un écart de niveau commun
"""
import glob, json, os, re, sys
import numpy as np, soundfile as sf
TIERS = [round(1000 * 2 ** (k / 3)) for k in range(-14, 13)]   # 39 Hz à 16 kHz
dB = lambda x: 10 * np.log10(np.maximum(x, 1e-16))
mt = lambda n: 440 * 2 ** ((n - 69) / 12)

def depart(m, sr, attendu, avant=.05, apres=.35):
    """ instant où la note commence vraiment (latence MIDI et audio comprises) """
    a, b = int((attendu - avant) * sr), int((attendu + apres) * sr); a = max(0, a); x = m[a:b]; w = int(.002 * sr)
    e = np.convolve(x * x, np.ones(w) / w, "same"); pic = e.max()
    if pic < 1e-10: return None
    return (a + int(np.argmax(e > pic * .02))) / sr
def spectre(x, sr):
    n = len(x); N = max(8192, 1 << int(np.ceil(np.log2(n)))); w = np.hanning(n); X = np.abs(np.fft.rfft(x * w, N)) ** 2 / (w @ w) * 2 / n * 1.0
    return np.fft.rfftfreq(N, 1 / sr), X * n / N * 1.0
def bandes(f, P):
    r = []
    for c in TIERS: k = (f >= c * 2 ** (-1 / 6)) & (f < c * 2 ** (1 / 6)); r.append(float(P[k].sum()))
    return np.array(r)
def hauteur(x, sr, n):
    f0 = mt(n); N = 1 << 18; X = np.abs(np.fft.rfft(x * np.hanning(len(x)), N)); fr = sr / N; best = (0, 0)
    for o in (1, 2):          # fondamental, sinon deuxième harmonique
        a, b = int(f0 * o * .94 / fr), int(f0 * o * 1.06 / fr); k = a + int(np.argmax(X[a:b])); 
        if 0 < k < len(X) - 1:
            y = np.log(X[k - 1:k + 2] + 1e-12); d = (y[0] - y[2]) / (2 * (y[0] - 2 * y[1] + y[2]) + 1e-12); s = (X[k], 1200 * np.log2((k + d) * fr / (f0 * o)))
            if s[0] > best[0]: best = s
    return float(best[1])
def harmoniques(f, P, f0, n=12):
    r = []
    for h in range(1, n + 1):
        k = (f > f0 * (h - .25)) & (f < f0 * (h + .25)); r.append(float(P[k].sum()) if k.any() else 0.)
    return np.array(r)

def note(x, sr, e, t0, bruit):
    m = x.mean(1); s = x if x.shape[1] > 1 else np.repeat(x, 2, 1); t = depart(m if np.abs(m).max() > .2 * np.abs(s).max() else s[:, 0], sr, t0 + e["t"])
    if t is None: return None
    i = int(t * sr); d = e["d"]; seg = lambda a, b: s[i + int(a * sr):i + int(b * sr)]
    pui = lambda y: float((y ** 2).mean()) if len(y) else 0.
    r = dict(n=e["n"], v=e["v"], retard=round((t - t0 - e["t"]) * 1000, 1), cents=round(hauteur(seg(.08, min(d, .9))[:, 0] + seg(.08, min(d, .9))[:, 1] * (1 if np.corrcoef(seg(.08, .5).T)[0, 1] > -.5 else 0), sr, e["n"]), 1))
    pas = .02; r["niv"] = {str(k): round(float(dB(pui(seg(k, k + .06)))), 1) for k in (0, .03, .06, .12, .25, .5, 1, 1.4, 2, 3, 4, 5, 5.8) if k + .06 <= d}
    for nom, a, b in (("att", 0, .12), ("corps", .15, min(.75, d)), ("fin", d - .45, d)):
        y = seg(a, b); F, P0 = spectre(y[:, 0], sr); _, P1 = spectre(y[:, 1], sr); P = (P0 + P1) / 2; B = bandes(F, P); r[nom] = [round(float(v), 1) for v in dB(B)]
        if nom == "corps": r["harm"] = [round(float(v), 1) for v in dB(harmoniques(F, P, mt(e["n"])))]
    y = seg(.05, d); g, dr = pui(y[:, 0]), pui(y[:, 1]); r["lr"] = round(float(dB(g) - dB(dr)), 1); r["corr"] = round(float((y[:, 0] * y[:, 1]).mean() / (np.sqrt(g * dr) + 1e-16)), 3)
    # relâche : puissance par pas de 5 ms après le lâcher, retard compris
    q = [pui(seg(d + k * .005, d + k * .005 + .01)) for k in range(0, 90)]; ref = pui(seg(d - .06, d)); q = np.array([dB(v / (ref + 1e-16)) for v in q]); q0 = [float(v) for v in q[[0, 2, 4, 6, 8, 10, 14, 20, 30, 40, 60, 80]]]; r["rel"] = [round(v, 1) for v in q0]
    for c in (-10, -20, -40): k = np.nonzero(q < c)[0]; r["t%d" % -c] = int(k[0] * 5) if len(k) else None
    r["pic"] = round(float(20 * np.log10(np.abs(s[i:i + int(d * sr)]).max() + 1e-9)), 1); return r

def mesurer(dossier):
    out = {}
    for f in sorted(glob.glob(os.path.join(dossier, "*.json"))):
        if os.path.basename(f) in ("fiche.json", "mesures.json"): continue
        t = json.load(open(f)); w = f[:-5] + ".wav"
        if "notes" not in t or not os.path.exists(w): continue
        x, sr = sf.read(w, always_2d=True); t0 = t.get("debut", 0); bruit = float((x[:int((t0 + .3) * sr)] ** 2).mean())
        z = x[int(.02 * sr):int((t0 + .35) * sr)]; F, P0 = spectre(z[:, 0], sr); bb = [round(float(v), 1) for v in dB(bandes(F, (P0 + spectre(z[:, 1], sr)[1]) / 2))]; out[t["id"]] = dict(bruit=round(float(dB(bruit)), 1), pic=t.get("pic"), souffle=bb, notes=[note(x, sr, e, t0, bruit) for e in t["notes"]])
    json.dump(out, open(os.path.join(dossier, "mesures.json"), "w")); return out

def court(d):
    for k, t in d.items():
        print("## %s  bruit %s pic %s" % (k, t["bruit"], t["pic"]))
        for r in t["notes"]:
            if not r: print("  note absente"); continue
            print("  %3d v%-3d %+6.1fc pic %5.1f | niv %s | LR %+.1f c%.2f | harm %s | t10/20/40 %s/%s/%s" % (r["n"], r["v"], r["cents"], r["pic"], " ".join("%.0f" % v for v in r["niv"].values()), r["lr"], r["corr"], " ".join("%.0f" % v for v in r["harm"]), r["t10"], r["t20"], r["t40"]))

def comparer(a, b):
    A, B = mesurer(a), mesurer(b); D = []
    for k in B:
        if k in A:
            for p, q in zip(A[k]["notes"], B[k]["notes"]):
                if p and q: D.append((k, p, q, np.array(A[k].get("souffle", [-200] * len(TIERS))) + 8))
    if not D: return print("rien à comparer")
    g = float(np.median([np.median([q["niv"][x] - p["niv"][x] for x in p["niv"]]) for _, p, q, _ in D])); print("écart de niveau commun (Norrsken moins Nord) : %+.1f dB" % g); tot = {}
    for k, p, q, so in D:
        niv = {x: q["niv"][x] - p["niv"][x] - g for x in p["niv"] if p["niv"][x] > A[k]["bruit"] + 12}; e = np.array(q["corps"]) - np.array(p["corps"]) - g; u = (np.array(p["corps"]) > max(p["corps"]) - 50) & (np.array(p["corps"]) > so)
        ea = np.array(q["att"]) - np.array(p["att"]) - g; ua = (np.array(p["att"]) > max(p["att"]) - 45) & (np.array(p["att"]) > so); coul = float(np.sqrt((e[u] ** 2).mean())); tot.setdefault(k, []).append((coul, np.sqrt((ea[ua] ** 2).mean()), np.mean(np.abs(list(niv.values())))))
        print("%-38s %3d v%-3d %+5.1fc niv %s | couleur %.1f : %s | LR %+.1f/%+.1f c %.2f/%.2f | t20 %s/%s" % (k, p["n"], p["v"], q["cents"] - p["cents"], " ".join("%+.0f" % v for v in niv.values()), coul, " ".join(("%+.0f" % v) if o else "·" for v, o in zip(e, u)), p["lr"], q["lr"], p["corr"], q["corr"], p["t20"], q["t20"]))
    print("\nrésumé : prise, écart de couleur (dB), écart de l'attaque (dB), écart de niveau (dB)")
    for k, v in tot.items(): print("%-38s %.1f  %.1f  %.1f" % (k, *np.mean(v, 0)))
    print("moyenne : %.1f  %.1f  %.1f" % tuple(np.mean([np.mean(v, 0) for v in tot.values()], 0)))

def relache(dossier, forces=(80, 100, 120)):
    """ durée de la chute après le lâcher : instants (ms) où la note a perdu 3, 6, 10, 15, 20, 30 et 40 dB """
    for f in sorted(glob.glob(os.path.join(dossier, "*-base.json"))):
        t = json.load(open(f)); x, sr = sf.read(f[:-5] + ".wav", always_2d=True); t0 = t.get("debut", 0); m = x.mean(1); print("##", t["id"])
        for e in t["notes"]:
            if e["v"] not in forces: continue
            u = depart(m, sr, t0 + e["t"])
            if u is None: continue
            w = int(max(.006, 1.5 / mt(e["n"])) * sr); i = int((u + e["d"] - .06) * sr); y = m[i:i + int(.75 * sr)]; c = np.concatenate([[0], np.cumsum(y * y)]); p = (c[w:] - c[:-w]) / w; r = dB(p / p[:int(.04 * sr)].mean()); q = []
            for s in (3, 6, 10, 15, 20, 30, 40): k = np.nonzero(r < -s)[0]; q.append("%.0f" % ((k[0] + w / 2) / sr * 1000 - 60) if len(k) else "-")
            print("%d v%d %s | à 60/120/250/500 ms %s" % (e["n"], e["v"], " ".join(q), " ".join("%.0f" % r[min(len(r) - 1, int((z + .06) * sr))] for z in (.06, .12, .25, .5))))
if __name__ == "__main__":
    if sys.argv[1] == "queue":   # niveau après le lâcher, en dB sous la note tenue : N = Nord, R = Norrsken
        A, B = mesurer(sys.argv[2]), mesurer(sys.argv[3]); print("ms        " + " ".join("%4d" % v for v in (0, 10, 20, 30, 40, 50, 70, 100, 150, 200, 300, 400)))
        for k in A:
            if k not in B or not (k.endswith(("-base", "-mute")) if len(sys.argv) < 5 else re.search(sys.argv[4], k)): continue
            if len(sys.argv) > 4: print("##", k)
            for p, q in zip(A[k]["notes"], B[k]["notes"]):
                if p and q: bas = A[k]["bruit"] - list(p["niv"].values())[-1] + 8; print("%3d v%-3d N " % (p["n"], p["v"]) + " ".join("%4.0f" % v if v > bas else "   ·" for v in p["rel"]) + "\n         R " + " ".join("%4.0f" % v if v > bas else "   ·" for v in q["rel"]))
        sys.exit()
    if sys.argv[1] == "ecartqueue":   # DOSSIER_NORD RENDU... : Norrsken moins Nord de 10 à 50 ms après le lâcher, une ligne par rendu et par piano
        A = mesurer(sys.argv[2])
        for d in sys.argv[3:]:
            B = mesurer(d); print("##", d); S, Q = {}, {}
            for k in A:
                if k not in B or not k.endswith(("-base", "-mute")): continue
                for p, q in zip(A[k]["notes"], B[k]["notes"]):
                    if not (p and q): continue
                    bas = A[k]["bruit"] - list(p["niv"].values())[-1] + 8; e = [b - a for a, b in list(zip(p["rel"], q["rel"]))[1:6] if a > bas]; Q.setdefault(k, []).extend(max(b, bas) - max(a, bas) for a, b in list(zip(p["rel"], q["rel"]))[2:] if max(a, b) > bas)
                    if len(e) > 1: S.setdefault(k, []).append((p["n"], p["v"], sum(e) / len(e)))
            for k, l in S.items():
                m = sorted(x[2] for x in l); print("%-24s écart quadratique %.1f moyenne %+.1f | médiane %+5.1f  étendue %+5.1f %+5.1f | " % (k, (sum(x * x for x in Q[k]) / len(Q[k])) ** .5, sum(Q[k]) / len(Q[k]), m[len(m) // 2], m[0], m[-1]) + " ".join("%d/%d:%+.0f" % x for x in l))
        sys.exit()
    if sys.argv[1] == "relache":
        for d in sys.argv[2:]: relache(d)
        sys.exit()
    if sys.argv[1] == "mesurer":
        for d in sys.argv[2:]: court(mesurer(d))
    else: comparer(sys.argv[2], sys.argv[3])
