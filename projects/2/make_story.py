"""Writes story.json for 'Kites Carry Your Wishes' (67 shots)."""
import json, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.abspath(os.path.join(HERE, "..", ".."))
EX = "/home/claude/rb/blocky-3d-story-video/skill/blocky-3d-story-video/references/long-story-example.py"
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(W[i]["t"] * 30)
shots = []
src = open(EX, encoding="utf-8").read()
exec(src[src.index("# ---------------------------------------------------------------- scenes"):src.index("def S(id, cue")], globals())

# ---------------------------------------------------------------- scenes
NIGHT_FOG = dict(NIGHT_L, fog={"color": "#b9a6aa", "density": 0.013})
DUSK_FOG = dict(DUSK, fog={"color": "#d8bcc4", "density": 0.007})
SCENES = {
    "aerial": dict(set="aerialKingdoms", look="DAY_SUN", shadow={"focus": [0, 0, -600], "extent": 700}),
    "street": SCENES["street"], "dusk": dict(set="fireStreet", setParams={"bowls": None, "houses": {"lit": 0.5}}, look="DUSK_MAGENTA", lookOverrides=DUSK_FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza": SCENES["plaza"], "kitchen": SCENES["kitchen"],
    "field": dict(set="nightField", look="NIGHT_EMBER", lookOverrides=NIGHT_FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "fieldDusk": dict(set="nightField", look="DUSK_MAGENTA", lookOverrides=DUSK_FOG, shadow={"focus": [0, 0, -8], "extent": 44}),
    "court": dict(set="fireCourtyard", look="NIGHT_EMBER", lookOverrides=NIGHT_FOG, shadow={"focus": [0, 0, -8], "extent": 50}),
}
def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sound=None, sfx=(), **over):
    for i, a in enumerate(actors):
        if a.get('talk') is False: del a['talk']
        elif 'talk' not in a and i == 0 and a['faces'][0]['v'] in TALKERS: a['talk'] = True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    if vfx: s["vfx"] = list(vfx)
    if crowds: s["crowds"] = list(crowds)
    if sound: s["sound"] = sound
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(s.get(k), dict): s[k] = {**s[k], **v}
        else: s[k] = v
    ok = [x for x in sfx if os.path.exists(os.path.join(STUDIO, "sfx", x["type"] + ".wav"))]
    if ok: s["sfx"] = ok
    shots.append(s)

# ---------------------------------------------------------------- props
def BELL(x, y, z, s=1.0, glow=0):
    g = {"glow": glow} if glow else {}
    return [dict(shape="box", pos=[x, y + 1.25 * s, z], size=[0.35 * s, 0.7 * s, 0.35 * s], color="#4a3a2a"),
            dict(shape="cyl", pos=[x, y + 0.1 * s, z], size=[1.0 * s, 1.5 * s], color="#e0a82a", **g),
            dict(shape="cyl", pos=[x, y - 0.75 * s, z], size=[1.3 * s, 0.3 * s], color="#c88f1c", **g),
            dict(shape="cyl", pos=[x, y - 1.1 * s, z], size=[0.28 * s, 0.4 * s], color="#5a3a14")]
def POSTBELL(x, z, h=8.0, s=1.0, glow=0, w=3.0):
    return [dict(shape="box", pos=[x - w / 2, h / 2, z], size=[0.5, h, 0.5], color="#6a4a32"), dict(shape="box", pos=[x + w / 2, h / 2, z], size=[0.5, h, 0.5], color="#6a4a32"),
            dict(shape="box", pos=[x, h, z], size=[w + 0.5, 0.5, 0.5], color="#6a4a32")] + BELL(x, h - 1.9 * s, z, s, glow)
def BELLROW(x0, x1, z, n, h=8.5, s=0.8, glow=0):
    it = [dict(shape="box", pos=[(x0 + x1) / 2, h, z], size=[abs(x1 - x0) + 2, 0.5, 0.5], color="#6a4a32"), dict(shape="box", pos=[x0 - 1, h / 2, z], size=[0.5, h, 0.5], color="#6a4a32"), dict(shape="box", pos=[x1 + 1, h / 2, z], size=[0.5, h, 0.5], color="#6a4a32")]
    for k in range(n): it += BELL(x0 + (x1 - x0) * k / max(1, n - 1), h - 1.9 * s, z, s, glow)
    return it
def DOG(x, z, glow=0):
    c = "#c89a5a"
    it = [dict(shape="box", pos=[x, 1.7, z], size=[3.0, 1.3, 1.3], color=c), dict(shape="box", pos=[x + 1.9, 2.4, z], size=[1.3, 1.2, 1.2], color="#d6ab6a"), dict(shape="box", pos=[x + 2.6, 2.2, z], size=[0.6, 0.5, 0.6], color="#3a2a20"),
          dict(shape="box", pos=[x + 1.7, 3.2, z - 0.4], size=[0.35, 0.7, 0.3], color="#8a5a30"), dict(shape="box", pos=[x + 1.7, 3.2, z + 0.4], size=[0.35, 0.7, 0.3], color="#8a5a30"),
          dict(shape="box", pos=[x - 1.7, 2.4, z], size=[0.3, 1.1, 0.3], color=c, rotZ=30)]
    for dx in (-1.1, 1.1):
        for dz in (-0.45, 0.45): it.append(dict(shape="box", pos=[x + dx, 0.55, z + dz], size=[0.4, 1.1, 0.4], color=c))
    return it + BELL(x + 1.9, 1.5, z, 0.22, glow)
def TUB(x, z): return [dict(shape="cyl", pos=[x, 0.8, z], size=[2.2, 1.6], color="#7a9ab8"), dict(shape="cyl", pos=[x, 1.62, z], size=[1.95, 0.1], color="#cfe4f0")]
def DITCH(x, z): return [dict(shape="box", pos=[x, 0.04, z], size=[7, 0.08, 4], color="#2a1c14"), dict(shape="box", pos=[x, 0.8, z + 2.4], size=[7.4, 1.6, 1.0], color="#4a3626"), dict(shape="box", pos=[x - 4, 0.6, z], size=[1.0, 1.2, 4.4], color="#4a3626"),
                          dict(shape="cyl", pos=[x + 5.5, 1.1, z - 1.5], size=[1.1, 0.35], color="#5a4030", rotX=90), dict(shape="box", pos=[x + 5.5, 0.4, z - 1.5], size=[2.2, 0.8, 1.6], color="#6a4a32")]
def STONEWALL(x, z, w=16): return [dict(shape="box", pos=[x, 1.2, z], size=[w, 2.4, 0.9], color="#8a8c96"), dict(shape="box", pos=[x, 2.5, z], size=[w + 0.4, 0.3, 1.2], color="#a0a2ac")]
def FOGB(z, x=0, n=18, size=11, op=0.3, color="#d8cfd2"): return {"type": "steam", "pos": [x, 1.0, z], "count": n, "spread": 14, "rise": 4, "size": size, "color": color, "opacity": op}
def CR(area, n, facing=0, pal=("water", "fire"), seed=1, **kw): return [crowd(area, n, p, facing, 0.0, seed + 5 * i, **kw) for i, p in enumerate(pal)]
def WALKAWAY(seed=2, mood="calm", z0=-44, z1=-16): return CR([-9, z0, 13, z1], 30, 180, seed=seed, mood=mood, walk=0.9, walkDir=180)
PLZ = lambda seed=1, n=16, mood="calm", **kw: [crowd([-12, -26, 12, -10], n, "water", 0, 0.0, seed, mood=mood, **kw)]
SHAKE = lambda n=40, a=(0.04, 0.12): [{"f0": 0, "f1": n, "ampDeg": list(a), "mode": "alt", "bursts": 4}]
TREM = [{"f0": 0, "f1": 45, "ampDeg": [0.25, 0.35], "mode": "random"}]
BELLS_FIELD = lambda glow=1.2: props(*(POSTBELL(-9, -8, 8, 1.1, glow) + POSTBELL(9, -10, 8, 1.1, glow) + POSTBELL(-4, -17, 9, 1.2, glow) + POSTBELL(5.5, -19, 9, 1.2, glow) + POSTBELL(0, -27, 10, 1.4, glow)))
RING = lambda at=0, g=-3: {"type": "bell_pop", "at": at, "gain": g}
TRANS = {"type": "transition", "at": 0, "gain": -6}
rel = lambda a, b: fr(a) - fr(b)


import random
# ---------------------------------------------------------------- kite props
def KITE(x, y, z, s=1.0, col="#e8472b", tilt=45, tail=5):
    it = [dict(shape="box", pos=[x, y, z], size=[1.4 * s, 1.4 * s, 0.12 * s], color=col, rotZ=tilt),
          dict(shape="box", pos=[x, y, z + 0.1 * s], size=[0.09 * s, 2.0 * s, 0.1 * s], color="#5a3a24", rotZ=tilt - 45 if tilt else 0),
          dict(shape="box", pos=[x, y, z + 0.1 * s], size=[2.0 * s, 0.09 * s, 0.1 * s], color="#5a3a24", rotZ=tilt - 45 if tilt else 0)]
    for k in range(tail):
        it.append(dict(shape="box", pos=[x + (0.35 if k % 2 else -0.35) * s, y - (1.3 + 0.55 * k) * s, z], size=[0.4 * s, 0.25 * s, 0.1 * s], color=["#2f7df0", "#f2c230", "#f4f2ee", "#2f9a5a", "#c43a8a"][k % 5]))
    return it
def ROPE(p0, p1, n=10, th=0.22):
    it = []
    for k in range(n):
        a = (k + 0.5) / n
        it.append(dict(shape="box", pos=[p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a, p0[2] + (p1[2] - p0[2]) * a], size=[th, th, math.dist(p0, p1) / n * 1.05], color="#c9b48a"))
    return it
def VOID(z0, z1): return [dict(shape="box", pos=[0, 0.06, (z0 + z1) / 2], size=[400, 0.12, abs(z1 - z0)], color="#07060a"), dict(shape="box", pos=[0, 0.1, z0 + 0.4], size=[400, 0.2, 0.8], color="#6a5a46")]
def FOUNTAIN(x, z): return [dict(shape="cyl", pos=[x, 0.7, z], size=[4.2, 1.4], color="#9a9ca8"), dict(shape="cyl", pos=[x, 1.42, z], size=[3.6, 0.1], color="#9fd0e8"), dict(shape="cyl", pos=[x, 2.0, z], size=[0.5, 2.6], color="#9a9ca8")]
def SOUP(x, y, z): return [dict(shape="cyl", pos=[x, y, z], size=[1.2, 0.7], color="#e8e0d0"), dict(shape="cyl", pos=[x, y + 0.36, z], size=[1.05, 0.1], color="#c8602a"), dict(shape="box", pos=[x + 0.4, y + 1.6, z], size=[0.25, 0.5, 0.25], color="#c8602a"), dict(shape="box", pos=[x - 0.5, y + 2.4, z], size=[0.25, 0.5, 0.25], color="#c8602a")]
def BEE(x, y, z): return [dict(shape="box", pos=[x, y, z], size=[0.9, 0.7, 0.7], color="#f2c230"), dict(shape="box", pos=[x - 0.15, y, z], size=[0.2, 0.74, 0.74], color="#1c1a1a"), dict(shape="box", pos=[x + 0.25, y, z], size=[0.2, 0.74, 0.74], color="#1c1a1a"), dict(shape="box", pos=[x, y + 0.55, z - 0.2], size=[0.8, 0.08, 0.5], color="#e8f0f8"), dict(shape="box", pos=[x, y + 0.55, z + 0.2], size=[0.8, 0.08, 0.5], color="#e8f0f8")]
def PONY(x, z, col="#b0703c"):
    it = [dict(shape="box", pos=[x, 2.6, z], size=[3.4, 1.7, 1.2], color=col), dict(shape="box", pos=[x + 2.0, 3.7, z], size=[0.9, 2.0, 0.9], color=col), dict(shape="box", pos=[x + 2.5, 4.5, z], size=[1.5, 1.0, 0.9], color=col), dict(shape="box", pos=[x + 1.7, 4.4, z], size=[0.35, 1.4, 0.5], color="#2a1c14"), dict(shape="box", pos=[x - 1.9, 2.6, z], size=[0.3, 1.6, 0.3], color="#2a1c14", rotZ=20)]
    for dx in (-1.2, 1.2):
        for dz in (-0.4, 0.4): it.append(dict(shape="box", pos=[x + dx, 0.9, z + dz], size=[0.4, 1.8, 0.4], color=col))
    return it
def CONF(n, x0, x1, z0, z1, y0=3, y1=16, seed=3):
    r = random.Random(seed); cs = ["#e8472b", "#2f7df0", "#f2c230", "#2f9a5a", "#c43a8a", "#f4f2ee"]
    return [dict(shape="box", pos=[r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1)], size=[0.45, 0.06, 0.3], color=r.choice(cs), rotZ=r.uniform(0, 90), rotX=r.uniform(0, 90)) for _ in range(n)]
def FEATH(n, x0, x1, z0, z1, seed=5):
    r = random.Random(seed)
    return [dict(shape="box", pos=[r.uniform(x0, x1), r.uniform(3, 14), r.uniform(z0, z1)], size=[0.18, 1.1, 0.05], color="#f4f2ee", rotZ=r.uniform(-50, 50)) for _ in range(n)]
def WIND(n, x0, x1, z0, z1, seed=7):
    r = random.Random(seed)
    return [dict(shape="box", pos=[r.uniform(x0, x1), r.uniform(1.5, 12), r.uniform(z0, z1)], size=[r.uniform(4, 9), 0.07, 0.07], color="#efe6dc") for _ in range(n)]
KS = ["#e8472b", "#2f7df0", "#f2c230", "#2f9a5a", "#c43a8a"]
def KITES(pts): return [d for k, (x, y, z, s) in enumerate(pts) for d in KITE(x, y, z, s, KS[k % 5], tilt=45 if k % 2 else 35)]
BIG = lambda x, y, z, s=6.0, tilt=45: KITE(x, y, z, s, "#e8472b", tilt, tail=7)
FLDC = lambda seed, mood="worried", n=26, **kw: CR([-12, -34, 12, -8], n, 180, seed=seed, mood=mood, **kw)

# ================================================================ A. the law (0-70)
S("world", 0, "street", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 40, 26], "target": [0, 10, -40]}, {"u": 1, "pos": [0, 14, 12], "target": [0, 10, -40], "ease": "easeOutQuad"}]},
  vfx=[props(*KITES([(-6, 22, -20, 1.8), (4, 27, -34, 2.2), (-3, 31, -50, 2.4), (8, 19, -12, 1.5)]))], crowds=TOWN(1))
S("carries", 11, "plaza", [A("crowd1", -3, -4, 15, "bigHappy", talk=False), A("crowd2", 3.2, -4, -15, "bigHappy")], med(0, -4, push=0.2), vfx=[props(*KITES([(-3, 8.8, -5, 1.1), (3.2, 9.2, -5, 1.1)]))], crowds=PLZ(3))
S("sun", 21, "plaza", [A("crowd3", 0, -4, 0, "scream", talk=False)], med(0, -4, push=0.2), vfx=[props(*KITE(0, 9.2, -5, 1.2, "#f2c230"))], crowds=PLZ(4, 10))
S("soup", 35, "plaza", [A("crowd1", 0, -4, 0, "worried", faces=[(40, "hollowShock")], talk=False)], close(0, -4, push=0.2), vfx=[props(*SOUP(0, 9.2, -4))])
S("rule", 46, "plaza", [A("mayor", 0, -3, 6, "angryTalk")], med(0, -3, push=0.2), crowds=PLZ(5, 10))
S("clearly", 51, "plaza", [A("crowd2", 0, -3, 6, "scream", clips=[("handUpQuick", 53)], talk=False)], close(0, -3, push=0.25))
S("shouts", 58, "plaza", [A("crowd1", -3, -4, 15, "scream", talk=False), A("crowd3", 3, -4, -15, "scream", talk=False)], wide(0, -8, dist=24, h=7, push=0.2), vfx=[props(*KITES([(-3, 9, -6, 1.1), (3, 9.6, -6, 1.1), (0, 13, -10, 1.3)]))], crowds=PLZ(6, 22, "cheer"))
S("lungs", 61, "plaza", [A("crowd1", -2.6, -4, 20, "scream", talk=False), A("crowd3", 2.6, -4, -20, "scream", talk=False)], close(0, -4, push=0.2, shake=SHAKE(30)))
S("weird", 71, "plaza", [A("mo", 0, -2, 10, "smug")], close(0, -2, push=0.25))
S("bigkite", 76, "plaza", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 3, 2], "target": [0, 10, -16]}, {"u": 1, "pos": [0, 3, 2], "target": [0, 26, -18], "ease": "easeInOutSine"}]}, vfx=[props(*BIG(0, 25, -18, 7))], crowds=PLZ(7, 10))
S("fountain", 89, "plaza", [], wide(0, -10, dist=28, h=8, push=0.2), vfx=[props(*(FOUNTAIN(0, -8) + BIG(0, 26, -26, 7)))], crowds=[crowd([-14, -22, 14, -4], 18, "water", 0, 0.0, 8, mood="calm")])

# ================================================================ B. Mo (100-175)
S("mo", 100, "plaza", [A("mo", 0, -2, 8, "neutralTalk")], med(0, -2, push=0.22), crowds=PLZ(8, 8))
S("mumble", 104, "plaza", [A("mo", 0, -2, 8, "worried")], close(0, -2, push=0.25))
S("volumes", 106, "plaza", [A("mo", -1.2, -3, 10, "deadpan", talk=False), A("crowd2", 3.4, -3.4, -75, "worried", talk=False)], med(0.6, -3, push=0.15), crowds=PLZ(9, 6))
S("bike", 116, "plaza", [A("mo", 0, -3, 5, "neutralTalk")], med(0, -3, push=0.2), vfx=[props(*(KITE(0, 9.4, -5, 1.2, "#2f7df0") + ROPE([0.6, 4.2, -3], [0, 9.4, -5], 6)))], crowds=PLZ(10, 6))
S("bi", 123, "plaza", [], cam([0, 6, -9], [0, 5.5, -2], push=0.25, shake=SHAKE(24)), vfx=[props(*KITE(0, 6, -9, 1.6, "#2f7df0"))], sfx=[{"type": "pop_soft", "at": 0, "gain": -4}])
S("bee", 127, "plaza", [A("mo", 0, -3, 0, "blank", talk=False)], close(0, -3, push=0.2), vfx=[props(*BEE(1.3, 4.7, -2.2))], sfx=[{"type": "pop_soft", "at": 0, "gain": -3}])
S("mumbles", 131, "plaza", [A("mo", 0, -3, 0, "deadpan", talk=False), A("crowd1", -3.5, -9, 12, "laugh", clips=[("handUpQuick", 134)], talk=False), A("crowd2", 3.5, -9, -12, "laugh", clips=[("handUpQuick", 135)], talk=False)], wide(0, -6, dist=20, h=6, push=0.22), crowds=PLZ(11, 10, "cheer"))
S("dax", 136, "plaza", [A("dax", 0, -3, 8, "laugh", faces=[(139, "scream")], talk=False)], med(0, -3, push=0.2), crowds=PLZ(12, 6))
S("ponies", 143, "plaza", [A("dax", 0, -3, 0, "bigHappy", talk=False)], wide(0, -6, dist=22, h=6.5, push=0.2), vfx=[props(*(PONY(-6, -6) + PONY(5, -6, "#d8b080") + PONY(-1, -11, "#8a5a3a")))])
S("ears", 151, "plaza", [A("mo", -1.7, -3, 75, "neutralTalk"), A("crowd1", 1.7, -3, -75, "hollowShock", talk=False)], close(0, -3, push=0.2))
S("gran", 158, "kitchen", [A("gran", -5, -4, 60, "dotSmile"), A("mo", -1.6, -4, -60, "neutralTalk", talk=False)], cam([-3.2, 4.3, -4], [6, 4.5, 6], push=0.12), sound="whoosh")
S("listens", 164, "kitchen", [A("gran", -4, -4, 40, "dotSmile")], cam([-4, 4.7, -4], [-0.5, 4.8, 3.8], push=0.05))
S("leanin", 171, "kitchen", [A("gran", -4, -4, 40, "happyArcs")], cam([-4, 4.7, -4], [-2.4, 4.8, 3.6], push=0.05))
S("understood0", 173, "kitchen", [A("mo", -4, -4, 30, "blank", faces=[(175, "worried")])], cam([-4, 4.7, -4], [0.5, 4.8, 4], push=0.05))

# ================================================================ C. the wind (176-260)
S("night", 176, "dusk", [A("mo", 0, -5, 0, "worried", look=[0, -0.04], talk=False)], wide(0, -8, dist=28, h=8, push=0.25), vfx=[props(*(KITES([(-6, 18, -14, 1.8), (6, 22, -26, 2.0)]) + WIND(14, -14, 14, -40, -6)))], crowds=TOWN(11, mood="worried"), sfx=[TRANS, {"type": "riser_fear", "at": 0, "gain": -6}])
S("howl", 183, "field", [], wide(0, -12, dist=28, h=8, push=0.2, shake=SHAKE(40, (0.05, 0.12))), vfx=[props(*(WIND(24, -16, 16, -50, -4) + KITES([(-8, 16, -24, 2.0), (7, 20, -34, 2.2)])))], crowds=CR([-12, -30, 12, -8], 20, 0, seed=30, mood="worried"), sound="whoosh")
S("tore", 188, "field", [], cam([0, 16, -40], [0, 6, -6], whip=6, push=0.2), vfx=[props(*(BIG(0, 17, -32, 5.5) + ROPE([0.8, 3.5, -4], [0.2, 16, -30], 10) + WIND(14, -10, 10, -40, -6)))], crowds=CR([-9, -14, 9, -4], 18, 180, seed=31, mood="panic", walk=0.8, walkDir=180, run=True), sound="whoosh")
S("holdon", 201, "field", [A("mayor", 0, -4, 0, "angryTalk", faces=[(204, "scream")], clips=[("reachForward", 203)])], med(0, -4, dist=13, h=4.6, push=0.2), vfx=[props(*(ROPE([0.8, 4.2, -3.6], [0, 16, -40], 10) + WIND(10, -10, 10, -30, -2)))], crowds=CR([-8, -16, 8, -8], 12, 0, seed=32, mood="worried"))
S("dragged", 209, "field", [], track([0, 4.8, -8], [3, 4.6, 8], [0, 0, -16]), vfx=[props(*(BIG(0, 18, -60, 6) + ROPE([0.5, 4, -10], [0, 17, -58], 14) + WIND(20, -14, 14, -60, -4)))], crowds=FLDC(33, "panic", 26, walk=1.0, walkDir=180, run=True), sound="whoosh")
S("cliff", 218, "field", [], cam([0, 4, -60], [0, 3.2, -4], push=0.3), vfx=[props(*(VOID(-52, -140) + BIG(0, 17, -48, 5.5) + WIND(12, -14, 14, -50, -4)))], crowds=CR([-10, -34, 10, -10], 22, 180, seed=34, mood="panic", walk=1.0, walkDir=180, run=True), sfx=[{"type": "riser", "at": 0, "lead": 1.6, "gain": -5}])
S("stop", 221, "field", [A("mayor", 0, -4, 0, "scream", clips=[("armsUp", 223)])], med(0, -4, dist=13, h=4.6, push=0.2), vfx=[props(*WIND(14, -10, 10, -30, -2))])
S("swallow1", 225, "field", [A("mayor", 0, -4, 0, "scream", talk=False)], close(0, -4, push=0.25, shake=SHAKE(40, (0.06, 0.14))), vfx=[props(*WIND(14, -3, 3, -10, -1))], sound="whoosh")
S("down", 229, "field", [A("dax", 0, -4, 8, "scream")], close(0, -4, push=0.2), vfx=[props(*WIND(10, -6, 6, -20, -1))])
S("swallow2", 232, "field", [A("dax", 0, -4, 8, "scream", talk=False)], close(0, -4, push=0.25, shake=SHAKE(40, (0.06, 0.14))), vfx=[props(*WIND(14, -3, 3, -10, -1))], sound="whoosh")
S("atonce", 237, "field", [A("crowd1", -3, -8, 30, "scream", talk=False), A("crowd2", 3, -9, -30, "scream", talk=False)], {"fov": 47, "keys": [{"u": 0, "pos": [14, 6, 6], "target": [0, 4, -8]}, {"u": 1, "pos": [-10, 6, 11], "target": [0, 4, -8], "ease": "easeInOutSine"}]}, vfx=[props(*(WIND(14, -12, 12, -30, -2) + BIG(0, 20, -50, 5)))], crowds=CR([-10, -22, 10, -4], 16, 0, seed=36, mood="panic", walk=0.5, bothWays=True, walkDir=0))
S("confetti", 242, "field", [A("crowd3", 0, -5, 0, "hollowShock", talk=False)], cam([0, 12, -12], [0, 3.5, 0], push=0.3), vfx=[props(*CONF(60, -10, 10, -22, -2))], crowds=CR([-10, -22, 10, -6], 12, 0, seed=37, mood="stunned"))
S("nothing", 255, "field", [A("mo", 0, -4, 0, "deadpan", talk=False)], med(0, -4, dist=14, h=4.8, push=0.15), vfx=[props(*(CONF(30, -8, 8, -14, -2, 0.5, 6) + WIND(8, -10, 10, -30, -2)))], crowds=CR([-9, -16, 9, -8], 14, 0, seed=38, mood="stunned"))
S("closer", 257, "field", [], cam([0, 4, -50], [0, 3.6, -4], push=0.35), vfx=[props(*(VOID(-34, -120) + BIG(0, 14, -40, 5)))], crowds=CR([-10, -26, 10, -12], 20, 180, seed=39, mood="panic", walk=1.0, walkDir=180, run=True))
S("daxhung", 261, "field", [A("dax", 0, -4, 15, "worried", clips=[("reachForward", 262)], talk=False)], close(0, -4, push=0.2), vfx=[props(*(ROPE([0.5, 4.4, -3.4], [0, 16, -40], 10) + WIND(8, -6, 6, -20, -1)))])
S("notlisten", 270, "field", [A("dax", 0, -4, -15, "nervous", faces=[(272, "worried")])], close(0, -4, push=0.2, shake=SHAKE(30, (0.04, 0.1))))
S("loud", 275, "field", [A("dax", 0, -4, 10, "scream")], close(0, -4, side=-1.6, push=0.2, shake=SHAKE(30, (0.04, 0.1))))
S("understood", 280, "field", [A("mo", 0, -4, 10, "worried", faces=[(283, "bigHappy"), (285, "dotSmile")])], close(0, -4, push=0.3), vfx=[props(*WIND(6, -6, 6, -16, -1))], sfx=[{"type": "riser_burst", "at": rel(283, 280), "lead": 2.31, "gain": -4}])

# ================================================================ D. the reframe (284-308)
S("flash", 284, "kitchen", [A("gran", -4, -4, 40, "dotSmile")], cam([-4, 4.7, -4], [-0.5, 4.8, 3.8], push=0.05), lookOverrides=LATE_IN, sfx=[TRANS])
S("flash2", 291, "kitchen", [A("gran", -4, -4, 40, "happyArcs")], cam([-4, 4.7, -4], [-2.4, 4.8, 3.6], push=0.05), lookOverrides=LATE_IN)
S("calm", 293, "field", [], cam([0, 22, -40], [0, 2.5, 4], push=0.25), vfx=[props(*BIG(0, 24, -40, 8))])
S("hear", 297, "field", [A("crowd1", -2.5, -6, 15, "scream", talk=False), A("crowd2", 2.5, -6, -15, "scream", talk=False)], cam([0, 0, -6], [0, 24, -34], push=0.2), vfx=[props(*BIG(0, 24, -40, 8))], crowds=CR([-10, -20, 10, -4], 24, 0, seed=40, mood="panic", walk=0.0))
S("voices", 302, "field", [A("crowd3", 0, -6, 0, "scream", talk=False)], {"fov": 47, "keys": [{"u": 0, "pos": [0, 5, 2], "target": [0, 4, -12]}, {"u": 1, "pos": [0, 30, 12], "target": [0, 4, -12], "ease": "easeInOutSine"}]}, vfx=[props(*BIG(0, 24, -40, 8))], crowds=CR([-12, -24, 12, -6], 30, 0, seed=41, mood="panic", walk=0.0))

# ================================================================ E. Mo climbs (309-364)
S("letgo", 309, "field", [A("mo", 0, -4, 0, "worried", clips=[("handUpQuick", 311)])], med(0, -4, dist=14, h=4.6, push=0.15), crowds=CR([-10, -20, 10, -8], 20, 180, seed=42, mood="panic", walk=1.0, walkDir=180, run=True), vfx=[props(*WIND(10, -10, 10, -30, -2))])
S("string", 316, "field", [A("mo", 0, -6, None, "neutralTalk", clips=[("walk", -1100)], to=[0, -26], talk=False)], track([0, 4.6, -6], [2.6, 4.8, 6], [0, 0, -20]), vfx=[props(*(ROPE([0, 3, -6], [0, 16, -50], 14) + BIG(0, 17, -52, 6) + WIND(18, -10, 10, -50, -4)))], crowds=CR([-10, -16, 10, -8], 14, 0, seed=43, mood="worried"))
S("roared", 331, "field", [A("mo", 0, -4, 0, "blank", talk=False)], close(0, -4, push=0.2, shake=SHAKE(40, (0.08, 0.18))), vfx=[props(*WIND(14, -5, 5, -14, -1))], sound="whoosh")
S("leanedin", 334, "field", [A("mo", 0, -6, 0, "neutralTalk")], cam([0, 8, -9], [2, 2.8, -1], push=0.1), vfx=[props(*BIG(0, 9.5, -9.5, 3.4))])
S("please", 344, "field", [A("mo", 0, -4, 20, "neutralTalk")], close(0, -4, push=0.2))
S("putdown", 345, "field", [A("mo", 0, -4, 20, "neutralTalk")], close(0, -4, side=-1.4, push=0.2))
S("sank", 348, "field", [], {"fov": 47, "keys": [{"u": 0, "pos": [0, 4, 8], "target": [0, 22, -26]}, {"u": 1, "pos": [0, 4, 8], "target": [0, 6, -26], "ease": "easeInOutSine"}]}, vfx=[props(*BIG(0, 14, -26, 6))])
S("feather", 354, "field", [], {"fov": 47, "keys": [{"u": 0, "pos": [-6, 5, 8], "target": [-2, 8, -20]}, {"u": 1, "pos": [6, 5, 8], "target": [2, 7, -20], "ease": "easeInOutSine"}]}, vfx=[props(*(FEATH(30, -12, 12, -24, -2) + BIG(0, 8, -28, 6)))])
S("landed", 358, "field", [], cam([0, 4, -40], [0, 3.2, -2], push=0.25), vfx=[props(*(VOID(-34, -120) + BIG(0, 5, -12, 4)))], crowds=CR([-10, -26, 10, -16], 24, 180, seed=44, mood="stunned", walk=0.0))

# ================================================================ F. the whisper (365-394)
S("grass", 365, "fieldDusk", [], wide(0, -10, dist=28, h=8, push=0.2), crowds=CR([-12, -24, 12, -6], 24, 0, seed=45, mood="stunned", walk=0.0), vfx=[props(*BIG(0, 5, -34, 5))])
S("crawl", 374, "fieldDusk", [A("dax", -8, -4, None, "worried", clips=[("walk", -1100)], to=[-2, -4], talk=False), A("mo", 1.4, -4, -70, "deadpan", talk=False)], med(-0.4, -4, push=0.15))
S("howdid", 379, "fieldDusk", [A("dax", 0, -4, 10, "nervous")], close(0, -4, push=0.2))
S("whispered", 384, "fieldDusk", [A("dax", 0, -4, -10, "worried", talk=False)], close(0, -4, side=-1.6, push=0.2))
S("first", 386, "fieldDusk", [A("mo", 0, -4, 8, "smug"), A("dax", 3.2, -4, -25, "worried", talk=False)], med(1.4, -4, push=0.2))

# ================================================================ G. coda (395-432)
S("walksup", 395, "street", [A("mo", 0, -5, None, "smug", clips=[("walk", -1100)], to=[0, -15], talk=False)], track([0, 4.6, -5], [3.4, 4.6, 6], [0, 0, -10]), vfx=[props(*BIG(1, 26, -40, 7))], crowds=WALKAWAY(21, "calm", -34, -12), sfx=[TRANS])
S("newrule", 408, "plaza", [A("mayor", 0, -3, 12, "smug")], med(0, -3, push=0.2), vfx=[props(dict(shape="box", pos=[-6, 3.0, -9], size=[0.4, 6, 0.4], color="#6a4a32"), dict(shape="box", pos=[-6, 6.2, -9], size=[5, 3, 0.4], color="#2f6a4a"), dict(shape="box", pos=[-6, 6.2, -8.75], size=[3.4, 0.5, 0.1], color="#f4f2ee"))], crowds=PLZ(22, 8))
S("nobody", 415, "plaza", [A("mo", 0, -3, 8, "smug")], med(0, -3, push=0.22), crowds=PLZ(23, 14))
S("leansin", 419, "plaza", [A("mo", 0, -3, 0, "dotSmile", talk=False), A("crowd1", -3.2, -5, 40, "happyArcs", talk=False), A("crowd2", 3.2, -5, -40, "happyArcs", talk=False), A("crowd3", 0, -6.5, 0, "happyArcs", talk=False)], wide(0, -5, dist=19, h=5.8, push=0.25), crowds=PLZ(24, 14, "cheer"))
S("mumblemore", 428, "plaza", [A("mo", 0, -3, 8, "deadpan")], close(0, -3, push=0.3), crowds=PLZ(25, 10))

for i, s in enumerate(shots):
    nxt = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W) - 1
    if fr(nxt) - fr(s["cue"]) < 34 or nxt - s["cue"] < 2: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": s["cue"] + (nxt - s["cue"] + 1) // 2, "v": PAIR[a["faces"][0]["v"]]})
            if nxt - s["cue"] >= 6: a["faces"].append({"word": nxt - 1, "v": a["faces"][0]["v"]})

story = {"audio": "audio/2.wav", "names": ["Mo", "Dax", "Mumbles", "Sunday"], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(f"{len(shots)} shots -> story.json")
