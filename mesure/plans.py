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
        for t in range(1, n): prise("timbre%d" % t, grille((36, 48, 60, 72, 84), (100,), 1.0, .6), [["piano.timbre", [t, 8]]], timbre=t)
    if p["nom"].startswith(("EP1", "White Grand")):
        vs = (10, 22, 34, 46, 58, 70, 82, 94, 106, 118, 127)
        for t, n in enumerate(("lourd", "normal", "leger")): prise("toucher-" + n, grille((60,), vs, .5, .5), [["piano.toucher", t]], toucher=t)
        for t in (1, 2, 3): prise("dyn%d" % t, grille((60,), vs, .5, .5), [["piano.dyncomp", t]], dyn=t)
        for t in (1, 2, 3): prise("unisson%d" % t, grille((48, 60, 72), (100,), 2.5, .6), [["piano.unisson", t]], unisson=t)
    return dict(nom=p["nom"], prises=P)
def source(progs):
    """ programme de départ pour les effets : synthé A analogique, seul, sans partage ni arpège """
    def cout(b): return 9 * bits(b, 1, 392) + 9 * bits(b, 1, 414) + 9 * (bits(b, 1, 3256) != 1) + 9 * bits(b, 1, 3336) + 9 * bits(b, 1, 3383) + 5 * (bits(b, 4, 3310) != 0) + 3 * (bits(b, 1, 670) != 1) + 3 * (bits(b, 4, 3306) != 15) + 2 * (bits(b, 2, 4482) != 0) + bits(b, 1, 699 - 0) * 0
    return min(progs, key=lambda p: cout(p["b"]))["pos"]
def effets(progs):
    pos = source(progs); P = []
    nu_ = [["scene", 0], ["orgue.1", 0], ["piano.1", 0], ["synth.1", 127], ["synth.couches1", 24], ["synth.focus1", 0], ["fx.focus", 107], ["fx", 127], ["synthA.niveau", 127], ["synthA.pan", 64], ["synth.banque", 0], ["synth.famille", 0],
           ["synth.ctrl", 0], ["synth.fin", 64], ["synth.demi", 64], ["synth.glide", 0], ["synth.attaque", 0], ["synth.declin", 127], ["synth.relache", 0], ["synth.envosc", 64], ["synth.lfo", 0], ["synth.arp", 0], ["synth.hold", 0],
           ["synth.voix", 0], ["synth.unisson", 0], ["synth.vibrato", 0], ["synth.filtre", 0], ["synth.velocite", 0], ["mod1", 0], ["mod2", 0], ["delay", 0], ["reverb", 0], ["comp", 0], ["ampli", 0], ["rotor.vitesse", 0]]
    son = {"bruit": (6, 60), "sinus": (0, 81), "scie": (2, 45)}
    def prise(nom, quoi, plus, fx, d=4.0, queue=1.0, notes=None, **k):
        o, n = son[quoi]; P.append(dict(id=nom + "-" + quoi, programme=pos, reglages=nu_ + [["synth.onde", o]] + plus, notes=notes or [dict(t=.5, n=n, v=100, d=d)], queue=queue,
            norrsken=dict(i=4, p=dict(osc=0, oc=0, ow=o, fon=0, ctrl=0, aa=0, ad=1, ar=0, vela=k.pop("vela", 0), **fx)), **k))
    V = lambda x: x / 127
    for q in son: prise("sec", q, [], {})
    for u, M, c in (("mod1", [2, 1, 3, 5, 4, 6], "m1"), ("mod2", [1, 3, 4, 2, 5, 6], "m2")):
        for t in range(12):
            for q, l in (("bruit", ((40, 110), (80, 110), (80, 50))), ("sinus", ((60, 110),))):
                for r, a in l: prise("%s-t%d-r%d-a%d" % (u, t, r, a), q, [[u + ".type", t], [u + ".rate", r], [u + ".amount", a], [u, 1]], {c: M[t >> 1], c + "v": t & 1, c + "rate": V(r), c + "amt": V(a)}, 6.0 if r < 60 else 4.0)
    for t in range(10):
        am = [0, 1, 1, 2, 2, 3, 3, 5, 6, 7][t]
        if am == 5: continue
        for d in (0, 50, 110):
            for q in ("bruit", "scie"): prise("ampli-t%d-d%d" % (t, d), q, [["ampli.type", t], ["ampli.drive", d], ["ampli.bass", 64], ["ampli.mid", 64], ["ampli.treble", 64], ["ampli.freq", 64], ["ampli", 1]], dict(eq=1, amp=am, ampv=1 if 0 < am < 4 and not t & 1 else 0, drive=V(d), bass=.5, mid=.5, treb=.5, midf=V(64)), 2.0)
    for n, b, m, h, f in (("bass+", 127, 64, 64, 64), ("bass-", 0, 64, 64, 64), ("treb+", 64, 64, 127, 64), ("treb-", 64, 64, 0, 64), ("mid+", 64, 127, 64, 64), ("mid-", 64, 0, 64, 64), ("mid+f20", 64, 127, 64, 20), ("mid+f110", 64, 127, 64, 110)):
        g = lambda v: max(0, min(1, .5 + max(-15, min(15, (v - 64) / 4)) / 30)); prise("eq-" + n, "bruit", [["ampli.type", 0], ["ampli.drive", 0], ["ampli.bass", b], ["ampli.mid", m], ["ampli.treble", h], ["ampli.freq", f], ["ampli", 1]], dict(eq=1, amp=0, drive=0, bass=g(b), mid=g(m), treb=g(h), midf=V(f)), 2.0)
    bref = [dict(t=.5, n=60, v=100, d=.06)]
    for t in range(12): prise("delay-e%d" % t, "bruit", [["delay.effet", t], ["delay.filtre", 0], ["delay.analog", 0], ["delay.pingpong", 0], ["delay.tempo", 70], ["delay.feedback", 80], ["delay.mix", 64], ["delay", 1]], dict(dl=1, dfx=[0, 0, 3, 3, 2, 2, 1, 1, 4, 4, 5, 5][t], dfv=t & 1 if t > 1 else 0, dtime=V(70), dfb=V(80), dmix=V(64)), notes=bref, queue=4.0)
    for n, x, y in (("lp", [["delay.filtre", 1]], dict(dfl=1)), ("hp", [["delay.filtre", 2]], dict(dfl=2)), ("bp", [["delay.filtre", 3]], dict(dfl=3)), ("ana", [["delay.analog", 1]], dict(dana=1)), ("pp", [["delay.pingpong", 1]], dict(dpp=1)), ("t30", [["delay.tempo", 30]], dict(dtime=V(30))), ("fb30", [["delay.feedback", 30]], dict(dfb=V(30))), ("fb110", [["delay.feedback", 110]], dict(dfb=V(110))), ("mix30", [["delay.mix", 30]], dict(dmix=V(30))), ("mix110", [["delay.mix", 110]], dict(dmix=V(110)))):
        prise("delay-" + n, "bruit", [["delay.effet", 0], ["delay.filtre", 0], ["delay.analog", 0], ["delay.pingpong", 0], ["delay.tempo", 70], ["delay.feedback", 80], ["delay.mix", 64]] + x + [["delay", 1]], dict(dict(dl=1, dtime=V(70), dfb=V(80), dmix=V(64)), **y), notes=bref, queue=4.0)
    RT = [6, 0, 1, 2, 3, 4]
    for t in range(12): prise("rev-t%d" % t, "bruit", [["reverb.type", t], ["reverb.ton", 0], ["reverb.mix", 127], ["reverb", 1]], dict(rv=1, rty=RT[t >> 1], rvv=t & 1, rmix=1, rtone=0), notes=bref, queue=3.5 if t < 6 else 7.0)
    for t in (0, 6, 8):
        for c in (1, 2): prise("rev-t%d-ton%d" % (t, c), "bruit", [["reverb.type", t], ["reverb.ton", c], ["reverb.mix", 127], ["reverb", 1]], dict(rv=1, rty=RT[t >> 1], rvv=0, rmix=1, rtone=c), notes=bref, queue=4.0)
    for m in (30, 64, 100): prise("rev-t8-m%d" % m, "bruit", [["reverb.type", 8], ["reverb.ton", 0], ["reverb.mix", m], ["reverb", 1]], dict(rv=1, rty=RT[4], rmix=V(m), rtone=0), notes=bref, queue=3.0)
    marches = [dict(t=.5 + .9 * j, n=45, v=v, d=.7) for j, v in enumerate((20, 50, 80, 110, 127))]
    prise("comp-0", "scie", [["synth.velocite", 3]], dict(), notes=marches, vela=3)
    for a in (40, 80, 127):
        for f in (0, 1): prise("comp-a%d-f%d" % (a, f), "scie", [["synth.velocite", 3], ["comp.amount", a], ["comp.fast", f], ["comp", 1]], dict(cp=1, comp=V(a), cpf=f), notes=marches, vela=3)
    for d in (0, 90):
        for q in son: prise("rotor-d%d" % d, q, [["rotor.drive", d], ["ampli.type", 7], ["ampli", 1]], dict(eq=1, amp=5, drive=V(d)), notes=[dict(t=4.0, n=son[q][1], v=100, d=14.0)], gestes=[dict(t=10.0, r=["rotor.vitesse", 127])], rotor=[[0, 1], [10.0, 2]])
    return dict(nom="effets", prises=P)
def complements(pianos, progs, ch):
    """ ce que les premiers plans n'ont pas dit : timbres électriques selon la force, Dyno 2, unisson du Clavinet, niveau de l'orgue """
    P = []
    for i, p in pianos.items():
        if i not in ch: continue
        _, pos, l, _, _ = ch[i]; e = nu(l); clav = p["classe"] == 4
        def prise(nom, notes, plus=(), **k): P.append(dict(id="%s-%s" % (court(p["nom"]), nom), programme=pos, reglages=e + [list(x) for x in plus], notes=notes, piano=p["nom"], classe=p["classe"], **k))
        if p["nom"].startswith("EP1"):
            prise("force0", grille((48, 60, 72), (30, 120), 1.0, .6))
            for t in range(1, 6): prise("force%d" % t, grille((48, 60, 72), (30, 120), 1.0, .6), [["piano.timbre", [t, 8]]])
            prise("dyno2", grille((36, 48, 60, 72, 84), (100,), 1.0, .6), [["piano.timbre", [5, 8]]])
            prise("lachers", [dict(t=.5, n=60, v=100, d=.3), dict(t=2.5, n=60, v=100, d=4.0), dict(t=8.5, n=43, v=100, d=.3), dict(t=10.5, n=43, v=100, d=6.0)])
        if clav:
            for t in (1, 3): prise("unisson%d" % t, grille((48, 60, 72), (100,), 2.5, .6), [["piano.variation", 2], ["piano.unisson", t]], variation=2, unisson=t)
    pos = source(progs)
    def orgue(nom, t, n): P.append(dict(id="niveau-orgue-" + nom, programme=pos, reglages=[["scene", 0], ["synth.1", 0], ["piano.1", 0], ["orgue.1", 127], ["orgue.couches1", 48], ["orgue.focus1", 0], ["fx", 0], ["orgueA.niveau", 127], ["orgue.modele", 0], ["orgue.vibrato", 0], ["orgue.percussion", 0], ["ampli", 0], ["reverb", 0], ["delay", 0], ["comp", 0], ["mod1", 0], ["mod2", 0]]
        + [["orgue.tirette%d" % (k + 1), round(127 * int(c) / 8)] for k, c in enumerate(t)], notes=[dict(t=.5 + 2.2 * j, n=x, v=100, d=1.6) for j, x in enumerate(n)], norrsken=dict(i=0, p=dict(model=0, perc=0, cv=0, **{"d%d" % k: int(c) for k, c in enumerate(t)}))))
    orgue("8pieds", "008000000", (48, 60, 72)); orgue("888", "888000000", (48, 60, 72)); orgue("plein", "888888888", (48, 60)); orgue("4", "004000000", (60,))
    return dict(nom="complements", prises=P)
def court(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

if __name__ == "__main__":
    pianos, progs = lire(sys.argv[1]); ch = choix(pianos, progs); l = sorted(pianos.items(), key=lambda x: (x[1]["type"], x[1]["place"]))
    if sys.argv[2] == "catalogue":
        print("%d pianos, %d programmes" % (len(pianos), len(progs)))
        for i, p in l:
            c = ch.get(i); q = {k: v for k, v in p.items() if k not in ("nom", "fichier")}
            print(p["nom"], "|", ("%s couche %s" % (c[1], "AB"[c[2]])) if c else "aucun programme", "|", json.dumps(q, separators=(",", ":")))
    elif sys.argv[2] == "effets":
        x = effets(progs); os.makedirs(sys.argv[3], exist_ok=True); json.dump(x, open(os.path.join(sys.argv[3], "effets.json"), "w"))
        print("%d prises, %.0f min" % (len(x["prises"]), sum(max(n["t"] + n["d"] for n in t["notes"]) + t["queue"] + 3.2 for t in x["prises"]) / 60))
    elif sys.argv[2] == "complements":
        x = complements(pianos, progs, ch); os.makedirs(sys.argv[3], exist_ok=True); json.dump(x, open(os.path.join(sys.argv[3], "complements.json"), "w"), ensure_ascii=False)
        print("%d prises, %.1f min" % (len(x["prises"]), sum(max(n["t"] + n["d"] for n in t["notes"]) + 3.3 for t in x["prises"]) / 60))
    else:
        os.makedirs(sys.argv[3], exist_ok=True); s = 0
        for i, p in l:
            if i in ch:
                x = plan(i, p, ch[i]); d = sum(max(n["t"] + n["d"] for n in t["notes"]) + 3.3 for t in x["prises"]); s += d
                json.dump(x, open(os.path.join(sys.argv[3], court(p["nom"]) + ".json"), "w"), ensure_ascii=False); print("%-32s %2d prises, %.1f min" % (p["nom"], len(x["prises"]), d / 60))
        print("total %.0f min" % (s / 60))
