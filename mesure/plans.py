#!/usr/bin/env python3
"""Lit un backup .ns4b (lecture seule) et prépare les plans de mesure.
  python plans.py backup.ns4b catalogue            liste des pianos et du programme qui servira à chacun
  python plans.py backup.ns4b pianos DOSSIER       un plan par piano, dans DOSSIER
"""
import json, os, re, struct, sys, unicodedata, zipfile

def bits(b, w, o):
    v = 0
    for k in range(o, o + w): v = v * 2 + (b[k >> 3] >> (7 - (k & 7)) & 1)
    return v
def numero(nom):
    d = [ord(c) & 255 for c in nom]; m, N, M = 0x5bd1e995, len(d), 0xffffffff; h, i = N, 0
    while N - i >= 4:
        k = (d[i] << 24 | d[i + 1] << 16 | d[i + 2] << 8 | d[i + 3]); k = k * m & M; k = (k ^ k >> 24) * m & M; h = (h * m & M) ^ k; i += 4
    q = N - i
    if q == 3: h ^= d[i + 2] << 16
    if q >= 2: h ^= d[i + 1] << 8
    if q >= 1: h = (h ^ d[i]) * m & M
    h ^= h >> 13; h = h * m & M; return (h ^ h >> 15) or 1

def lire(chemin):
    z = zipfile.ZipFile(chemin); pianos, progs = {}, []
    for e in z.infolist():
        n = unicodedata.normalize("NFC", e.filename)
        if "__MACOSX" in n or "/._" in n: continue
        if n.lower().endswith(".npno"):
            with z.open(e) as f: t = f.read(0x44 + 0x800)
            c = t[0x2c:]; nom = n.split("/")[-1][:-5].replace("_", " ")
            pianos[numero(nom)] = dict(nom=nom, type=t[0x0c] | t[0x0d] << 8, place=t[0x0e] | t[0x0f] << 8, taille=e.file_size, classe=c[0x18], desaccent=c[0x89], relache=c[0x49c],
                top=c[0x40d], b3=struct.unpack("b", c[0x40c:0x40d])[0], voies=c[0x61e] << 8 | c[0x61f], version=c[4] << 8 | c[5], doux=c[0x410],
                codes=[c[0x20c + k] for k in (36, 60, 84)], b1=[struct.unpack("b", c[0x10c + k:0x10d + k])[0] for k in (36, 48, 60, 72, 84)], bas=min([k for k in range(128) if c[0x8c + k] != 255], default=0), haut=max([k for k in range(128) if c[0x8c + k] != 255], default=127), fichier=n)
        elif n.lower().endswith(".ns4p"):
            b = z.read(e)
            if len(b) < 868: continue
            k, s = b[12] | b[13] << 8, b[14] | b[15] << 8
            if k > 7 or s > 63: continue
            progs.append(dict(pos="ABCDEFGH"[k] + str((s >> 3) + 1) + str((s & 7) + 1), nom=n.split("/")[-1][:-5], b=b))
    return pianos, progs

def choix(pianos, progs):
    """ pour chaque piano, le programme le plus simple où il est sur la couche A : sans partage, ni transposition, ni octave """
    r = {}
    for p in progs:
        b = p["b"]
        for l in (0, 1):
            i = bits(b, 32, 1956 + 96 * l)
            if i not in pianos: continue
            oct_ = bits(b, 4, 1940 + 96 * l); cout = 8 * bits(b, 1, 392) + 8 * bits(b, 1, 414) + 6 * (oct_ != 0) + 3 * l + 2 * (bits(b, 1, 674) != 0) + (bits(b, 4, 1936 + 96 * l) != 15) * 2 + (not bits(b, 1, 669))
            if i not in r or cout < r[i][0]: r[i] = (cout, p["pos"], l, p["nom"], bits(b, 2, 1954 + 96 * l))
    return r

# état nu : le piano seul, sur la couche voulue, sans effet ni réglage de timbre
def nu(l):
    return [["scene", 0], ["orgue.1", 0], ["synth.1", 0], ["piano.1", 127], ["piano.couches1", 48 if l == 0 else 80], ["piano.focus1", 0 if l == 0 else 127], ["fx", 0],
            ["pianoB.niveau" if l else "pianoA.niveau", 127], ["mod1", 0], ["mod2", 0], ["delay", 0], ["reverb", 0], ["comp", 0], ["ampli", 0],
            ["piano.timbre", 0], ["piano.unisson", 0], ["piano.dyncomp", 0], ["piano.toucher", 1]]
def grille(ns, vs, on, ecart):
    t, o = .5, []
    for n in ns:
        for v in vs: o.append(dict(t=round(t, 3), n=n, v=v, d=on)); t += on + ecart
    return o

def plan(i, p, c):
    _, pos, l, _, _ = c; e = nu(l); P = []; elec, clav = p["type"] == 2, p["classe"] == 4
    ns = [n for n in (31, 43, 55, 67, 79, 91) if p["bas"] <= n <= p["haut"]]
    def prise(nom, notes, plus=(), **k): P.append(dict(id="%s-%s" % (court(p["nom"]), nom), programme=pos, reglages=e + [list(x) for x in plus], notes=notes, piano=p["nom"], classe=p["classe"], **k))
    if clav:
        for v, n in enumerate(("CA", "CB", "DA", "DB")): prise("mic" + n, grille((36, 48, 60, 72, 84), (40, 100), 1.0, .45), [["piano.variation", v]], variation=v)
        for t in range(1, 8): prise("timbre%d" % t, grille((36, 48, 60, 72, 84), (100,), 1.0, .45), [["piano.variation", 2], ["piano.timbre", [t, 8]]], variation=2, timbre=t)
    prise("base", grille(ns, (35, 80, 120), 1.5, .6), variation=c[4] if clav else None)
    prise("tenue", grille([43, 67], (100,), 6.0, 1.0), variation=c[4] if clav else None)
    if elec or p["nom"].lower().startswith(("white grand", "amber", "dx7")):
        n = 6 if elec else 4
        for t in range(1, n): prise("timbre%d" % t, grille((36, 48, 60, 72, 84), (100,), 1.0, .6), [["piano.timbre", [t, n]]], timbre=t)
    if p["nom"].startswith(("EP1", "White Grand")):
        vs = (10, 22, 34, 46, 58, 70, 82, 94, 106, 118, 127)
        for t, n in enumerate(("lourd", "normal", "leger")): prise("toucher-" + n, grille((60,), vs, .5, .5), [["piano.toucher", t]], toucher=t)
        for t in (1, 2, 3): prise("dyn%d" % t, grille((60,), vs, .5, .5), [["piano.dyncomp", t]], dyn=t)
        for t in (1, 2, 3): prise("unisson%d" % t, grille((48, 60, 72), (100,), 2.5, .6), [["piano.unisson", t]], unisson=t)
    return dict(nom=p["nom"], prises=P)
def court(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

if __name__ == "__main__":
    pianos, progs = lire(sys.argv[1]); ch = choix(pianos, progs); l = sorted(pianos.items(), key=lambda x: (x[1]["type"], x[1]["place"]))
    if sys.argv[2] == "catalogue":
        print("%d pianos, %d programmes" % (len(pianos), len(progs)))
        for i, p in l:
            c = ch.get(i); q = {k: v for k, v in p.items() if k not in ("nom", "fichier")}
            print(p["nom"], "|", ("%s couche %s" % (c[1], "AB"[c[2]])) if c else "aucun programme", "|", json.dumps(q, separators=(",", ":")))
    else:
        os.makedirs(sys.argv[3], exist_ok=True); s = 0
        for i, p in l:
            if i in ch:
                x = plan(i, p, ch[i]); d = sum(max(n["t"] + n["d"] for n in t["notes"]) + 3.3 for t in x["prises"]); s += d
                json.dump(x, open(os.path.join(sys.argv[3], court(p["nom"]) + ".json"), "w"), ensure_ascii=False); print("%-32s %2d prises, %.1f min" % (p["nom"], len(x["prises"]), d / 60))
        print("total %.0f min" % (s / 60))
