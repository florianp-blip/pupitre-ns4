#!/usr/bin/env python3
"""Joue un plan de notes sur le Nord Stage 4 par MIDI et enregistre sa sortie audio.

  python nord.py appareils
  python nord.py jouer plan.json --entree "nom de l'entrée" --voies 1,2 --sortie prises/essai

Rien n'est enregistré dans le Nord : seuls partent des changements de programme, des notes et des
réglages de façade, qui vivent dans la mémoire de travail du clavier et disparaissent au programme suivant.
Aucun SysEx n'est possible : seules les fonctions ci-dessous envoient du MIDI.
"""
import argparse, json, os, sys, time, threading
import numpy as np

def port_midi(nom="nord"):
    import mido
    l = [p for p in mido.get_output_names() if nom.lower() in p.lower()]
    if not l: sys.exit("Aucun port MIDI « %s ». Ports vus : %s" % (nom, mido.get_output_names()))
    return mido.open_output(l[0])

class Nord:
    def __init__(s, port, canal=1):
        import mido
        s.M, s.p, s.c = mido.Message, port, canal - 1
        s.tenues, s.charge = set(), False
        s.mu = threading.Lock()
    def _e(s, *a, **k):
        with s.mu: s.p.send(s.M(*a, channel=s.c, **k))
    def programme(s, pos):
        """ pos : « A11 » à « H88 » """
        banque, place = "ABCDEFGH".index(pos[0]), (int(pos[1]) - 1) * 8 + int(pos[2]) - 1
        n = banque * 64 + place
        s._e("control_change", control=0, value=0); s._e("control_change", control=32, value=n >> 7)
        s._e("program_change", program=n & 127); s.charge = True; time.sleep(.7)
    def cc(s, n, v):
        # un réglage sans programme choisi avant pourrait s'écrire dans un emplacement Live : refusé
        if not s.charge: raise RuntimeError("choisir d'abord un programme")
        s._e("control_change", control=int(n), value=int(v)); time.sleep(.012)
    def nrpn(s, msb, lsb, v):
        for n, x in ((99, msb), (98, lsb), (6, int(v) >> 7), (38, int(v) & 127)): s.cc(n, x)
    def choix(s, msb, lsb, i, n):
        """ valeur i parmi n possibles ; le Nord répartit 0..127 en n parts égales """
        s.nrpn(msb, lsb, min(127, int((i + .5) * 128 / n)))
    def on(s, n, v): s.tenues.add(n); s._e("note_on", note=int(n), velocity=int(v))
    def off(s, n): s.tenues.discard(n); s._e("note_off", note=int(n), velocity=64)
    def pedale(s, v): s._e("control_change", control=64, value=int(v))
    def silence(s):
        for n in list(s.tenues): s.off(n)
        s.pedale(0); s._e("control_change", control=123, value=0)

# noms lisibles des réglages : [msb, lsb, nombre de choix] ou numéro de CC
NR = {"orgue.modele": (2, 16, 6), "orgue.vibrato": (2, 20, 2), "orgue.percussion": (2, 18, 2), "piano.type": (2, 32, 6), "piano.modele": (2, 33, None), "piano.variation": (2, 34, 4), "piano.unisson": (2, 40, 4),
      "piano.timbre": (2, 41, None), "piano.dyncomp": (2, 42, 4), "piano.toucher": (2, 43, 3), "piano.acoustique": (2, 44, None),
      "mod1": (2, 64, 2), "mod1.type": (2, 65, 12), "mod2": (2, 72, 2), "mod2.type": (2, 73, 12), "ampli": (2, 80, 2), "ampli.type": (2, 81, 10),
      "delay": (2, 88, 2), "delay.analog": (2, 89, 2), "delay.pingpong": (2, 91, 2), "comp": (2, 96, 2), "comp.fast": (2, 97, 2),
      "reverb": (2, 104, 2), "reverb.type": (2, 105, 12), "reverb.ton": (2, 106, 3), "delay.filtre": (2, 92, 4), "delay.effet": (2, 90, 12),
      "synth.banque": (3, 1, 4), "synth.famille": (3, 2, 8), "synth.onde": (3, 3, None), "synth.voix": (3, 16, 3), "synth.unisson": (3, 18, 4), "synth.vibrato": (3, 19, 6), "synth.filtre": (3, 48, 2), "synth.velocite": (3, 56, 4)}
CC = {"fx": 84, "orgue.1": 9, "orgue.2": 2, "piano.1": 33, "piano.2": 3, "synth.1": 42, "synth.2": 5, "scene": 8, "pianoA.niveau": 34, "pianoB.niveau": 63,
      "piano.couches1": 72, "piano.couches2": 88, "piano.focus1": 109, "piano.octave": 35,
      "mod1.amount": 85, "mod1.rate": 86, "mod2.amount": 89, "mod2.rate": 90, "delay.mix": 93, "delay.tempo": 94, "delay.feedback": 95,
      "ampli.drive": 101, "ampli.bass": 102, "ampli.mid": 103, "ampli.treble": 104, "ampli.freq": 107, "reverb.mix": 113, "comp.amount": 117,
      "rotor.vitesse": 108, "rotor.drive": 110, "synth.couches1": 61, "synth.focus1": 115, "synthA.niveau": 43, "synthA.pan": 40, "synth.ctrl": 56, "synth.fin": 47, "synth.demi": 55, "synth.glide": 48,
      "orgue.couches1": 80, "orgue.focus1": 82, "orgueA.niveau": 13, **{"orgue.tirette%d" % (k + 1): 16 + k for k in range(9)},
      "synth.attaque": 68, "synth.declin": 69, "synth.relache": 71, "synth.envosc": 58, "synth.lfo": 54, "synth.arp": 77, "synth.hold": 78, "fx.focus": 31}

def regler(nord, l):
    for k, v in l:
        if isinstance(k, int): nord.cc(k, v)
        elif k in CC: nord.cc(CC[k], v)
        elif k in NR:
            m, b, n = NR[k]
            if isinstance(v, list): nord.choix(m, b, v[0], v[1])
            elif n: nord.choix(m, b, v, n)
            else: nord.nrpn(m, b, v)
        else: raise KeyError(k)

def entree(nom):
    import sounddevice as sd
    l = [(i, d) for i, d in enumerate(sd.query_devices()) if d["max_input_channels"] > 0]
    if nom is None: sys.exit("Préciser --entree")
    for i, d in l:
        if str(i) == str(nom) or str(nom).lower() in d["name"].lower(): return i, d
    sys.exit("Entrée « %s » introuvable : %s" % (nom, [d["name"] for _, d in l]))

def appareils(_):
    import mido, sounddevice as sd
    print("MIDI sorties :", mido.get_output_names()); print("MIDI entrées :", mido.get_input_names())
    for i, d in enumerate(sd.query_devices()):
        if d["max_input_channels"]: print("audio %d : %s, %d voies, %d Hz" % (i, d["name"], d["max_input_channels"], d["default_samplerate"]))

def jouer(a):
    import sounddevice as sd, soundfile as sf
    plan = json.load(open(a.plan)); os.makedirs(a.sortie, exist_ok=True)
    i, d = entree(a.entree); sr = int(a.sr or d["default_samplerate"]); voies = [int(x) for x in a.voies.split(",")]
    nord = Nord(port_midi(a.midi), a.canal); fiche = {"sr": sr, "entree": d["name"], "plan": plan.get("nom", ""), "prises": []}
    try:
        for t in plan["prises"]:
            f = os.path.join(a.sortie, t["id"] + ".wav")
            if os.path.exists(f) and not a.refaire: fiche["prises"].append(json.load(open(f[:-4] + ".json"))); print("déjà là :", t["id"]); continue
            if t.get("programme"): nord.programme(t["programme"])
            regler(nord, t.get("reglages", []))
            if t.get("reglages"): time.sleep(t.get("attente", 1.0))
            ev = []
            for n in t["notes"]: ev += [(n["t"], 1, n["n"], n["v"]), (n["t"] + n["d"], 0, n["n"], 0)]
            for p in t.get("pedale", []): ev.append((p["t"], 2, p["x"], 0))
            for p in t.get("gestes", []): ev.append((p["t"], 3, [p["r"]], 0))
            ev.sort(key=lambda e: (e[0], e[1])); dur = max(e[0] for e in ev) + t.get("queue", 1.5)
            blocs = []; clips = [0]
            def cb(x, n, _t, etat):
                if etat: clips[0] += 1
                blocs.append(x.copy())
            with sd.InputStream(device=i, channels=max(voies), samplerate=sr, dtype="float32", callback=cb, blocksize=512):
                t0 = time.perf_counter()
                while not blocs:
                    if time.perf_counter() - t0 > 5: raise SystemExit("le flux audio s'est ouvert sans rien livrer : relancer la commande")
                    time.sleep(.005)
                h0 = time.perf_counter(); deb = len(blocs) * 512 / sr
                for e in ev:
                    w = h0 + e[0] - time.perf_counter()
                    if w > 0: time.sleep(w)
                    nord.on(e[2], e[3]) if e[1] == 1 else nord.off(e[2]) if e[1] == 0 else nord.pedale(e[2]) if e[1] == 2 else regler(nord, e[2])
                w = h0 + dur - time.perf_counter()
                if w > 0: time.sleep(w)
            x = np.concatenate(blocs)[:, [v - 1 for v in voies]]; pic = float(np.abs(x).max())
            sf.write(f, x, sr, subtype="PCM_24")
            r = {**t, "debut": deb, "pic": round(20 * np.log10(pic + 1e-9), 1), "pertes": clips[0]}
            json.dump(r, open(f[:-4] + ".json", "w"), ensure_ascii=False); fiche["prises"].append(r)
            print("%s : pic %.1f dBFS%s%s" % (t["id"], r["pic"], ", SATURE" if pic > .99 else "", ", %d pertes" % clips[0] if clips[0] else ""), flush=True)
    finally:
        nord.silence()
    json.dump(fiche, open(os.path.join(a.sortie, "fiche.json"), "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    s.add_parser("appareils").set_defaults(f=appareils)
    j = s.add_parser("jouer"); j.set_defaults(f=jouer); j.add_argument("plan"); j.add_argument("--entree"); j.add_argument("--voies", default="1,2")
    j.add_argument("--sortie", required=True); j.add_argument("--canal", type=int, default=1); j.add_argument("--midi", default="nord"); j.add_argument("--sr", type=int); j.add_argument("--refaire", action="store_true")
    a = p.parse_args(); a.f(a)
