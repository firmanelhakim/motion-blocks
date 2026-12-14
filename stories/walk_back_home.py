"""SHE BOUGHT A $5 ANTIQUE COMPASS—AND FOLLOWED IT TO A VAULT - One Strange Rule.

Fix round 1 restage: the hook opens on the lead holding a big proper
compass at chest height (round brass case, white dial, cardinal ticks
with a red north tick, red needle) - frame 0 the needle points straight
at the viewer (collapsed to the centre pin), then it swings wildly and
snaps toward the escaping sneakers inside the first second, "$5 compass!"
bubble beside it. The compass stays held in her hand in every scene,
needle rotating to point at the lost objects, the lost cat (poster +
empty cat bed, then the cat found), and the vault. The missing mayor is
found hiding behind a runaway couch (sash, gold chain, "MAYOR" bubble).
The trading post is a big round steel vault door with a wheel that
slides open onto gold. All cameras pulled back (z ~25-29) and shifted
away from the traffic light so whole bodies stay in frame. The loop
scene repeats the hook composition exactly; the needle spins and ends
pointing at the viewer, matching hook frame 0.

Caption note: beat b4 text already reads "padlock their" with the space;
no "padlocktheir" typo exists in the story text or the cues.

Build: python scripts/make_short.py stories/walk_back_home.py --skip-tts --stills
"""
import math

from shorts.scene import HALF, OFF, cover as _cover, face, hold, kf, shot  # noqa: F401


def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=2.0)


TITLE = "SHE BOUGHT A $5 ANTIQUE COMPASS—AND FOLLOWED IT TO A VAULT"

BEATS = [
    {"id": "b1", "text": "At 6 AM, your own sneakers tiptoe out the front door.", "pause": 0.10},
    {"id": "b2", "text": "In this world, everything you buy slowly walks back to the store it came from.", "pause": 0.08},
    {"id": "b3", "text": "And one woman just bought a five-dollar antique on purpose.", "pause": 0.10},
    {"id": "b4", "text": "Homeowners chain their fridges to the floor and padlock their shoes at night.", "pause": 0.08},
    {"id": "b5", "text": "Traffic stops every morning for herds of runaway couches.", "pause": 0.08},
    {"id": "b6", "text": "Thrift-shop items wander in confused circles.", "pause": 0.08},
    {"id": "b7", "text": "Everyone treats runaway gear like a curse.", "pause": 0.10},
    {"id": "b8", "text": "But she realized the rule has no expiration date.", "pause": 0.08},
    {"id": "b9", "text": "An item always remembers where it was first sold, even centuries later.", "pause": 0.10},
    {"id": "b10", "text": "She followed her compass for six miles into the woods,", "pause": 0.08},
    {"id": "b11", "text": "straight to a forgotten trading post, untouched for two hundred years.", "pause": 0.12},
    {"id": "b12", "text": "Because where everything walks back to its store, forgetting the chains means...", "pause": 0.30},
]

MUSIC = {"file": "music/stars-twinkle.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b7", "b8.end")]}

SFX = [
    ("b1", "ding_dong"),
    ("b1+0.7", "pop", {"f": 550}),
    ("b2+0.4", "whoosh"),
    ("b3+0.6", "sparkle"),
    ("b4", "thud"),
    ("b5+0.4", "whoosh"),
    ("b6+0.3", "pop", {"f": 650}),
    ("b7", "bell_low"),
    ("b8+0.4", "riser", {"dur": 1.8}),
    ("b10", "whoosh"),
    ("b11", "reveal"),
    ("b11+0.8", "sparkle"),
    ("b12+0.8", "twist"),
]

CAST = {
    "woman": {"extends": "teen_girl", "hair": {"style": "wavyLong", "color": "auburn"},
              "top": {"style": "jacket", "color": "mustard", "secondary": "brown"},
              "bottom": {"style": "jeans", "color": "darkDenim"}},
    "sleeper": {"extends": "dad", "hair": {"style": "messyFringe", "color": "darkBrown"},
                "top": {"style": "tshirt", "color": "sky", "secondary": "white"},
                "bottom": {"style": "shorts", "color": "navy"}},
    "keeper": {"extends": "grandma", "hair": {"style": "bun", "color": "gray"},
               "top": {"style": "blouse", "color": "lavender"}},
    "driver": {"extends": "builderman", "hair": {"style": "buzz", "color": "black"},
               "top": {"style": "polo", "color": "red"}},
    "mayor": {"extends": "principal", "hair": {"style": "slickBack", "color": "gray"},
              "top": {"style": "suit", "color": "charcoal", "secondary": "gold"}},
    "cat": {"kit": "cat"},
}


def cam(a, b, cx=0, dist=21.5, ty=3.5, fov=60):
    """Pulled-back wide shot (z=dist; farther hits foreground buildings)."""
    return shot(a, b, [cx, 6.4, dist], [cx, 6.1, dist - 0.8],
                [cx, ty, 0], [cx, ty, 0], fov)


def static_cam(a, b, cx=0, dist=19, ty=3.5):
    return shot(a, b, [cx, 6.4, dist], [cx, 6.4, dist],
                [cx, ty, 0], [cx, ty, 0], 60)


def box(fid, a, b, pos, size, color, rot=None, emissive=None, ei=0.6, rough=0.6):
    d = {"id": fid, "shape": "box", "size": size, "color": color, "roughness": rough,
         "keyframes": [{"frame": a, "position": list(pos)},
                       {"frame": b, "position": list(pos)}]}
    if rot:
        d["rotation"] = rot
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = ei
    return d


def walker(prefix, keys, body_size, body_color, leg_h=0.55, bob=0.16):
    """An item walking: body box + two tiny leg boxes, y-bob between keys."""
    fx = [{"id": prefix + "body", "shape": "box", "size": body_size,
           "color": body_color, "roughness": 0.7,
           "keyframes": [{"frame": f, "position": p} for f, p in keys]}]
    bw = body_size[0]
    for side, dx in enumerate([-bw * 0.28, bw * 0.28]):
        leg_keys = []
        for i, (f, p) in enumerate(keys):
            leg_keys.append({"frame": f, "position": [p[0] + dx, leg_h / 2, p[2]]})
            if i + 1 < len(keys):
                nf, np_ = keys[i + 1]
                leg_keys.append({"frame": (f + nf) // 2,
                                 "position": [(p[0] + np_[0]) / 2 + dx,
                                              leg_h / 2 + bob, (p[2] + np_[2]) / 2]})
        fx.append({"id": f"{prefix}leg{side}", "shape": "box",
                   "size": [0.24, leg_h, 0.24], "color": "#374151", "roughness": 0.8,
                   "keyframes": leg_keys})
    return fx


def sneakers(prefix, keys, z):
    """A pair of red sneakers tiptoeing; keys=[(frame, x), ...]."""
    fx = []
    for i, dz in enumerate([-0.55, 0.55]):
        wkeys = [(f, [x, 0.62, z + dz]) for f, x in keys]
        fx += walker(f"{prefix}{i}", wkeys, [1.25, 0.55, 0.6],
                     "#DC2626" if i == 0 else "#B91C1C", leg_h=0.42, bob=0.2)
        fx.append({"id": f"{prefix}{i}sole", "shape": "box", "size": [1.35, 0.18, 0.68],
                   "color": "#FFFFFF", "roughness": 0.6,
                   "keyframes": [{"frame": f, "position": [p[0], 0.42, p[2]]}
                                 for f, p in wkeys]})
    return fx


def _interp(keys, frame):
    """Linear interpolation over [(frame, value-or-vec), ...]."""
    if frame <= keys[0][0]:
        return keys[0][1]
    if frame >= keys[-1][0]:
        return keys[-1][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f0 <= frame <= f1:
            t = (frame - f0) / max(1, f1 - f0)
            if isinstance(v0, (list, tuple)):
                return [v0[i] + (v1[i] - v0[i]) * t for i in range(len(v0))]
            return v0 + (v1 - v0) * t
    return keys[-1][1]


def compass(prefix, center_keys, needle_keys, R=1.0):
    """Proper held compass facing the camera: round brass case, white dial,
    cardinal ticks (red north), red needle + dark tail rotating to targets.
    center_keys=[(frame,[x,y,z])]; needle_keys=[(frame, angle, scale)] with
    angle 0 = north (up), +pi/2 = east (screen right); scale 0 collapses
    the needle onto the centre pin = pointing straight at the viewer."""
    s = R
    frames = sorted({f for f, _ in center_keys} | {f for f, _, _ in needle_keys})

    def at(frame, dx, dy, dz):
        c = _interp(center_keys, frame)
        return [c[0] + dx * s, c[1] + dy * s, c[2] + dz * s]

    def part(fid, shape, dx, dy, dz, **kw):
        d = {"id": prefix + fid, "shape": shape,
             "keyframes": [{"frame": f, "position": at(f, dx, dy, dz)} for f in frames]}
        d.update(kw)
        return d

    fx = [
        # white dial (sphere silhouette = round face) inside a brass case ring
        part("dial", "sphere", 0, 0, -0.45, radius=0.86 * s, color="#FFFFFF", roughness=0.35),
        part("case", "ring", 0, 0, 0, radius=0.95 * s, tube=0.17 * s,
             color="#B45309", roughness=0.3, emissive="#92400E", emissiveIntensity=0.25,
             rotation=[0, 0, 0]),
        part("innerring", "ring", 0, 0, 0.3, radius=0.76 * s, tube=0.045 * s,
             color="#92400E", roughness=0.4, rotation=[0, 0, 0]),
        # crown loop + stem on top
        part("crown", "ring", 0, 1.28, 0, radius=0.2 * s, tube=0.06 * s,
             color="#B45309", roughness=0.3, rotation=[0, 0, 0]),
        part("stem", "box", 0, 1.05, 0, size=[0.16 * s, 0.3 * s, 0.16 * s],
             color="#92400E", roughness=0.35),
    ]
    # cardinal ticks N (red, bigger) / E / S / W + diagonal ticks
    ticks = [("n", 0, 0.64, [0.2, 0.38, 0.1], "#DC2626", None),
             ("s", 0, -0.64, [0.16, 0.3, 0.1], "#111827", None),
             ("e", 0.64, 0, [0.3, 0.16, 0.1], "#111827", None),
             ("w", -0.64, 0, [0.3, 0.16, 0.1], "#111827", None)]
    for name, dx, dy, size, color, _ in ticks:
        fx.append(part("tick" + name, "box", dx, dy, 0.36,
                       size=[v * s for v in size], color=color, roughness=0.4,
                       emissive="#7F1D1D" if name == "n" else None,
                       emissiveIntensity=0.5))
    for i, ang in enumerate([math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4]):
        fx.append(part(f"tickd{i}", "box", 0.64 * math.sin(ang), 0.64 * math.cos(ang), 0.36,
                       size=[0.13 * s, 0.24 * s, 0.1 * s], color="#6B7280",
                       roughness=0.4, rotation=[0, 0, -ang]))
    # needle: red segments + tip toward the target, dark tail opposite
    angle_keys = [(f, a) for f, a, _ in needle_keys]
    scale_keys = [(f, sc) for f, _, sc in needle_keys]

    def needle_part(fid, shape, dist, sign, **kw):
        kfs = []
        for f in frames:
            ang = _interp(angle_keys, f)
            sc = _interp(scale_keys, f)
            c = _interp(center_keys, f)
            r = dist * s * sc * sign
            kfs.append({"frame": f, "position": [
                c[0] + math.sin(ang) * r, c[1] + math.cos(ang) * r,
                c[2] + (0.42 + (1 - sc) * 0.4) * s]})
        d = {"id": prefix + fid, "shape": shape, "keyframes": kfs}
        d.update(kw)
        return d

    for i, (r, w) in enumerate([(0.24, 0.22), (0.46, 0.19), (0.66, 0.16)]):
        fx.append(needle_part(f"needle{i}", "box", r, 1,
                              size=[w * s, w * s, 0.12 * s], color="#DC2626",
                              roughness=0.35, emissive="#991B1B", emissiveIntensity=0.55))
    fx.append(needle_part("tip", "sphere", 0.84, 1, radius=0.17 * s, color="#EF4444",
                          roughness=0.3, emissive="#B91C1C", emissiveIntensity=0.7))
    for i, r in enumerate([0.24, 0.44]):
        fx.append(needle_part(f"tail{i}", "box", r, -1,
                              size=[0.17 * s, 0.17 * s, 0.12 * s], color="#111827",
                              roughness=0.4))
    fx.append(part("pin", "sphere", 0, 0, 0.46, radius=0.15 * s,
                   color="#92400E", roughness=0.3))
    return fx


WOMAN_HOOK = [-3.5, 0, 1.9]
COMPASS_HOOK = [-1.55, 3.45, 3.1]
CAT_HOOK = [5.3, 0, -0.9]


def hook_fx(prefix, start, end, needle_keys, shoe_keys, toaster_keys):
    return (compass(prefix + "compass", [(start, COMPASS_HOOK), (end, COMPASS_HOOK)],
                    needle_keys, R=1.0)
            + sneakers(prefix + "shoe", shoe_keys, 3.4)
            + walker(prefix + "toaster", toaster_keys, [1.15, 0.85, 0.8],
                     "#9CA3AF", leg_h=0.5, bob=0.14))


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b3"] - 1    # purchase (shop)
    S3 = B["b4"] - 1    # fridge chained (kitchen)
    S4 = B["b5"] - 1    # couch herd + mayor (crossroads)
    S5 = B["b6"] - 1    # thrift circles + lost cat poster (playground)
    S6 = B["b8"] - 1    # twist: compass points to lost objects, cat found
    S7 = B["b10"] - 1   # follow compass (street)
    S8 = B["b11"] - 1   # vault door (living room red)
    S9 = B["b12"] - 1   # loop hook mirror

    scenes = []

    # 1. HOOK - shop: lead holds the $5 compass, needle swings in the first
    # second and snaps at the escaping sneakers; cat watches.
    scenes.append({
        "id": "hook", "location": "shop",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": cover(0, S2, [lambda a, b: static_cam(a, b, cx=0.0, dist=21.5, ty=3.4)]),
        "fx": hook_fx("", 0, S2,
                      [(0, 0.0, 0.0), (7, -2.2, 0.7), (14, 1.9, 1.0), (21, -1.1, 1.0),
                       (28, 0.75, 1.0), (38, 1.4, 1.0), (90, 1.5, 1.0), (S2, 1.5, 1.0)],
                      [(6, 1.6), (S2, 5.0)],
                      [(6, [0.8, 0.85, 4.4]), (S2, [3.8, 0.85, 4.4])]),
        "characters": {
            "woman": [kf(0, WOMAN_HOOK, 0.25, "point", "shocked", bubble="$5 compass!"),
                      kf(S2, WOMAN_HOOK, 0.25, "point", "shocked", bubble="$5 compass!")],
            "cat": hold(0, S2, CAT_HOOK, -0.8, "idle", "smile"),
        },
    })

    # 2. PURCHASE - shop: she buys it on purpose, needle points at the keeper;
    # bubbles staggered so they never overlap.
    scenes.append({
        "id": "purchase", "location": "shop",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [lambda a, b: cam(a, b, cx=-0.4, dist=21.5, ty=3.5)]),
        "fx": compass("buycompass", [(S2, [-1.45, 3.45, 2.8]), (S3, [-1.45, 3.45, 2.8])],
                      [(S2, -0.8, 1.0), (S2 + 14, 1.2, 1.0), (S2 + 28, 0.4, 1.0),
                       (S3, 1.35, 1.0)], R=1.0),
        "characters": {
            "woman": [kf(S2, [-3.4, 0, 1.6], 0.3, "point", "smile", bubble="$5. Sold."),
                      kf(B["b3"] + 42, [-3.4, 0, 1.6], 0.3, "celebrate", "laugh"),
                      kf(S3, [-3.4, 0, 1.6], 0.3, "celebrate", "laugh")],
            "keeper": [kf(S2, [3.6, 0, 0.6], -0.35, "idle", "shocked"),
                       kf(B["b3"] + 42, [3.6, 0, 0.6], -0.35, "point", "shocked",
                          bubble="It walks, dear."),
                       kf(S3, [3.6, 0, 0.6], -0.35, "idle", "deadpan")],
        },
    })

    # 3. FRIDGE CHAIN - kitchen: chained fridge + padlocked sneakers.
    scenes.append({
        "id": "fridge", "location": "kitchen", "variant": "green",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [lambda a, b: cam(a, b, cx=0, dist=19.5, ty=3.5, fov=58)]),
        "fx": [
            box("fridge", S3, S4, [3.4, 2.35, -1.0], [2.4, 4.7, 2.1], "#E5E7EB", rough=0.35),
            box("fridgedoor", S3, S4, [3.4, 3.6, 0.08], [2.2, 0.1, 0.08], "#9CA3AF"),
            box("fridgehandle", S3, S4, [4.35, 2.9, 0.14], [0.16, 1.1, 0.14], "#6B7280"),
            {"id": "chain0", "shape": "ring", "radius": 1.92, "tube": 0.14,
             "color": "#374151", "roughness": 0.45, "rotation": [math.pi / 2, 0, 0],
             "keyframes": [{"frame": S3, "position": [3.4, 2.7, -1.0]},
                           {"frame": S4, "position": [3.4, 2.7, -1.0]}]},
            {"id": "chain1", "shape": "ring", "radius": 1.92, "tube": 0.14,
             "color": "#374151", "roughness": 0.45, "rotation": [math.pi / 2, 0, 0],
             "keyframes": [{"frame": S3, "position": [3.4, 1.35, -1.0]},
                           {"frame": S4, "position": [3.4, 1.35, -1.0]}]},
            box("padlock", S3, S4, [3.4, 2.05, 0.95], [0.68, 0.82, 0.36], "#F59E0B",
                emissive="#92400E", ei=0.35, rough=0.3),
            {"id": "shackle", "shape": "ring", "radius": 0.3, "tube": 0.09,
             "color": "#6B7280", "roughness": 0.35, "rotation": [0, 0, 0],
             "keyframes": [{"frame": S3, "position": [3.4, 2.62, 0.95]},
                           {"frame": S4, "position": [3.4, 2.62, 0.95]}]},
        ] + sneakers("lockshoe", [(S3, 0.2), (S4, 0.2)], 3.2) + [
            {"id": "shoechain", "shape": "ring", "radius": 1.05, "tube": 0.12,
             "color": "#374151", "roughness": 0.45, "rotation": [math.pi / 2, 0, 0],
             "keyframes": [{"frame": S3, "position": [0.2, 0.55, 3.2]},
                           {"frame": S4, "position": [0.2, 0.55, 3.2]}]},
            box("shoepadlock", S3, S4, [0.2, 0.72, 4.3], [0.55, 0.68, 0.3], "#F59E0B",
                emissive="#92400E", ei=0.35, rough=0.3),
        ],
        "characters": {
            "sleeper": [kf(S3, [-3.7, 0, 1.4], 0.55, "point", "angry", bubble="Stay. Put."),
                        kf(B["b4"] + 55, [-3.7, 0, 1.4], 0.55, "idle", "angry"),
                        kf(S4, [-3.7, 0, 1.4], 0.55, "idle", "angry")],
        },
    })

    # 4. COUCH HERD - crossroads, camera pulled back/left away from the
    # traffic light; the missing mayor is found hiding behind a couch.
    couches = []
    for i, (cz, col, x0, x1) in enumerate([(-2.6, "#7C3AED", -6.5, 1.5),
                                           (1.0, "#F97316", -4.5, 3.5),
                                           (-4.8, "#0EA5E9", -2.0, 5.0)]):
        keys = [(S4, [x0, 1.05, cz]), ((S4 + S5) // 2, [(x0 + x1) / 2, 1.05, cz]),
                (S5, [x1, 1.05, cz])]
        couches += walker(f"couch{i}", keys, [3.4, 1.15, 1.7], col, leg_h=0.55, bob=0.12)
        couches.append({"id": f"couch{i}back", "shape": "box", "size": [3.4, 1.5, 0.5],
                        "color": col, "roughness": 0.85,
                        "keyframes": [{"frame": f, "position": [p[0], 2.1, p[2] - 0.62]}
                                      for f, p in keys]})
        for j, dx in enumerate([-1.45, 1.45]):
            couches.append({"id": f"couch{i}arm{j}", "shape": "box", "size": [0.55, 1.5, 1.7],
                            "color": col, "roughness": 0.85,
                            "keyframes": [{"frame": f, "position": [p[0] + dx, 1.55, p[2]]}
                                          for f, p in keys]})
    mayor_keys = [(S4, -2.7), (S4 + 38, -2.7), (S4 + 54, 0.0), (S5, 0.0)]

    def mayor_fx(fid, shape, dx, dy, dz, **kw):
        d = {"id": fid, "shape": shape,
             "keyframes": [{"frame": f, "position": [-0.6 + dx, y + dy, -0.4 + dz]}
                           for f, y in mayor_keys]}
        d.update(kw)
        return d

    scenes.append({
        "id": "couches", "location": "crossroads",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, cx=0.9, dist=24, ty=3.3, fov=58)]),
        "fx": couches + [
            box("carbody", S4, S5, [5.0, 1.1, -4.9], [4.4, 1.25, 2.1], "#2563EB", rough=0.35),
            box("carcab", S4, S5, [4.8, 2.2, -4.9], [2.3, 1.05, 1.9], "#1E3A8A", rough=0.3),
            mayor_fx("sash", "box", 0, 2.95, 0.68, size=[0.58, 2.7, 0.18],
                     color="#DC2626", rotation=[0, 0, 0.72], roughness=0.6),
            mayor_fx("chain", "ring", 0, 4.05, 0.4, radius=0.54, tube=0.1,
                     color="#FBBF24", roughness=0.3, emissive="#92400E",
                     emissiveIntensity=0.4, rotation=[0.55, 0, 0]),
            mayor_fx("medal", "sphere", 0, 3.3, 0.82, radius=0.3,
                     color="#F59E0B", roughness=0.3, emissive="#92400E",
                     emissiveIntensity=0.45),
        ],
        "characters": {
            "driver": [kf(S4, [4.6, 0, 3.2], -0.6, "point", "shocked", bubble="Couch crossing!"),
                       kf(S4 + 45, [4.6, 0, 3.2], -0.6, "idle", "deadpan"),
                       kf(S5, [4.6, 0, 3.2], -0.6, "idle", "deadpan")],
            "mayor": [kf(f, [-0.6, y, -0.4], 0.1, "celebrate" if y == 0 else "idle",
                         "shocked" if y == 0 else "deadpan",
                         bubble="MAYOR" if y == 0 else None)
                      for f, y in mayor_keys],
        },
    })

    # 5. THRIFT CIRCLES - playground: compass needle tracks the circling
    # items; lost-cat poster and empty cat bed stage the missing cat.
    items = []
    for i, (col, size) in enumerate([("#EC4899", [1.3, 1.9, 1.3]),
                                     ("#22C55E", [1.6, 1.25, 1.6]),
                                     ("#EAB308", [1.15, 2.3, 1.15])]):
        keys = []
        steps = 8
        for s in range(steps + 1):
            f = S5 + round((S6 - S5) * s / steps)
            ang = i * 2.1 + s * (math.pi / 2)
            keys.append((f, [1.9 + 2.7 * math.cos(ang), size[1] / 2 + 0.5,
                             0.6 + 2.7 * math.sin(ang)]))
        items += walker(f"thrift{i}", keys, size, col, leg_h=0.5, bob=0.1)
    scenes.append({
        "id": "thrift", "location": "playground",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, cx=0.2, dist=21, ty=3.4)]),
        "fx": items + compass(
            "thriftcompass", [(S5, [-2.5, 3.45, 3.6]), (S6, [-2.5, 3.45, 3.6])],
            [(S5, 1.2, 1.0), (S5 + 24, 2.2, 1.0), (S5 + 48, 0.6, 1.0),
             (S5 + 72, 1.9, 1.0), (S5 + 96, 0.9, 1.0), (S6, 1.5, 1.0)], R=0.95) + [
            # lost-cat poster on a post
            box("posterpost", S5, S6, [6.8, 1.5, -3.7], [0.24, 3.0, 0.24], "#78350F"),
            box("poster", S5, S6, [6.8, 3.35, -3.6], [1.75, 2.15, 0.16], "#FFFFFF", rough=0.8),
            box("postercatbody", S5, S6, [6.8, 3.1, -3.48], [0.9, 0.75, 0.1], "#6B7280"),
            box("postercathead", S5, S6, [6.8, 3.78, -3.48], [0.58, 0.52, 0.1], "#6B7280"),
            box("postercatear0", S5, S6, [6.58, 4.14, -3.48], [0.22, 0.3, 0.1],
                "#6B7280", rot=[0, 0, 0.5]),
            box("postercatear1", S5, S6, [7.02, 4.14, -3.48], [0.22, 0.3, 0.1],
                "#6B7280", rot=[0, 0, -0.5]),
            box("posterbar", S5, S6, [6.8, 2.55, -3.48], [1.35, 0.3, 0.1], "#DC2626"),
            # empty cat bed
            {"id": "catbed", "shape": "ring", "radius": 0.95, "tube": 0.32,
             "color": "#EC4899", "roughness": 0.9, "rotation": [math.pi / 2, 0, 0],
             "keyframes": [{"frame": S5, "position": [4.6, 0.34, 3.1]},
                           {"frame": S6, "position": [4.6, 0.34, 3.1]}]},
            {"id": "catbedcushion", "shape": "sphere", "radius": 0.72,
             "color": "#FCE7F3", "roughness": 0.95,
             "keyframes": [{"frame": S5, "position": [4.6, 0.02, 3.1]},
                           {"frame": S6, "position": [4.6, 0.02, 3.1]}]},
        ],
        "characters": {
            "woman": [kf(S5, [-4.4, 0, 2.4], 0.45, "point", "deadpan", bubble="Poor things."),
                      kf(B["b7"], [-4.4, 0, 2.4], 0.45, "point", "shocked",
                         bubble="LOST CAT", bubble_anchor=[6.8, 4.85, -3.6]),
                      kf(S6, [-4.4, 0, 2.4], 0.45, "idle", "smile")],
        },
    })

    # 6. TWIST - living room: needle points at the lost objects, she follows
    # it, and the lost cat is found.
    scenes.append({
        "id": "twist", "location": "living_room", "variant": "yellow",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [lambda a, b: cam(a, b, cx=0, dist=19.5, ty=3.5, fov=58)]),
        "fx": compass("twistcompass",
                      [(S6, [-1.95, 3.45, 3.0]), (B["b9"], [-1.95, 3.45, 3.0]),
                       (S7, [0.95, 3.45, 3.2])],
                      [(S6, 2.0, 1.0), (S6 + 30, 1.2, 1.0), (B["b9"], 1.9, 1.0),
                       (B["b9"] + 45, 1.35, 1.0), (S7, 1.85, 1.0)], R=0.95)
              + walker("losttoaster", [(S6, [3.1, 0.85, -1.9]), (S7, [3.1, 0.85, -1.9])],
                       [1.3, 0.95, 0.9], "#9CA3AF", leg_h=0.5, bob=0.05)
              + sneakers("lostshoe", [(S6, 5.1), (S7, 5.1)], 0.6)
              + [{"id": "lostkeys", "shape": "ring", "radius": 0.34, "tube": 0.09,
                  "color": "#FBBF24", "roughness": 0.3, "rotation": [math.pi / 2, 0, 0],
                  "emissive": "#92400E", "emissiveIntensity": 0.4,
                  "keyframes": [{"frame": S6, "position": [2.4, 0.22, 3.9]},
                                {"frame": S7, "position": [2.4, 0.22, 3.9]}]},
                 box("lostkey0", S6, S7, [2.85, 0.16, 4.15], [0.55, 0.12, 0.22], "#F59E0B",
                     rot=[0, 0.6, 0]),
                 box("lostkey1", S6, S7, [2.0, 0.16, 4.3], [0.5, 0.12, 0.2], "#D97706",
                     rot=[0, -0.5, 0])],
        "characters": {
            "woman": [kf(S6, [-3.9, 0, 1.8], 0.4, "point", "smile",
                         bubble="No expiration date."),
                      kf(B["b9"], [-3.9, 0, 1.8], 0.6, "walk", "laugh"),
                      kf(B["b9"] + 50, [-2.2, 0, 1.95], 0.7, "point", "laugh",
                         bubble="Found!", bubble_anchor=[4.3, 3.1, 1.6]),
                      kf(S7, [-1.0, 0, 2.0], HALF, "walk", "laugh")],
            "cat": [kf(S6, [5.4, 0, -1.4], -0.7, "idle", "smile"),
                    kf(B["b9"] + 30, [5.4, 0, -1.4], -0.9, "walk", "smile"),
                    kf(S7, [3.9, 0, 2.9], -1.1, "idle", "smile")],
        },
    })

    # 7. FOLLOW - street: she walks holding the compass, needle pointing the
    # way, cat following whole in the foreground.
    scenes.append({
        "id": "follow", "location": "street",
        "startFrame": S7, "endFrame": S8,
        "cameraShots": cover(S7, S8, [lambda a, b: cam(a, b, cx=-0.4, dist=21.5, ty=3.4)]),
        "fx": compass("followcompass",
                      [(S7, [-0.9, 3.45, 2.35]), (S8, [4.6, 3.45, 2.35])],
                      [(S7, 1.5, 1.0), (S7 + 18, 1.22, 1.0), (S7 + 36, 1.78, 1.0),
                       (S7 + 54, 1.3, 1.0), (S8, 1.55, 1.0)], R=0.95),
        "characters": {
            "woman": [kf(S7, [-2.8, 0, 1.2], HALF, "walk", "smile"),
                      kf((S7 + S8) // 2, [-0.3, 0, 1.2], HALF, "walk", "smile",
                         bubble="Six miles..."),
                      kf(S8, [2.7, 0, 1.2], HALF, "walk", "laugh")],
            "cat": [kf(S7, [-5.4, 0, 5.2], HALF, "walk", "smile"),
                    kf(S8, [0.1, 0, 5.2], HALF, "walk", "smile")],
        },
    })

    # 8. VAULT - trading post: big round steel vault door with a wheel slides
    # open onto gold; lead + found cat whole in the foreground.
    door_keys = [(S8, 0.4), (S8 + 18, 0.4), (S8 + 54, -3.7), (S9, -3.7)]

    def door_part(fid, shape, dx, dy, dz, **kw):
        d = {"id": fid, "shape": shape,
             "keyframes": [{"frame": f, "position": [x + dx, 3.15 + dy, dz]}
                           for f, x in door_keys]}
        d.update(kw)
        return d

    vault_fx = [
        box("vaultframe", S8, S9, [0.4, 3.3, -3.7], [5.9, 6.7, 0.5], "#374151", rough=0.45),
        box("vaultglow", S8, S9, [0.4, 3.1, -3.38], [4.7, 5.5, 0.3], "#78350F",
            emissive="#B45309", ei=0.55, rough=0.7),
        door_part("vaultdisc", "sphere", 0, 0, -4.45, radius=2.08,
                  color="#4B5563", roughness=0.35),
        door_part("vaultring", "ring", 0, 0, -3.2, radius=2.08, tube=0.32,
                  color="#6B7280", roughness=0.3, rotation=[0, 0, 0]),
        door_part("vaultwheel", "ring", 0, 0, -2.78, radius=0.86, tube=0.15,
                  color="#D1D5DB", roughness=0.25, rotation=[0, 0, 0]),
        door_part("vaultspoke0", "box", 0, 0, -2.78, size=[1.6, 0.18, 0.14],
                  color="#D1D5DB", roughness=0.25),
        door_part("vaultspoke1", "box", 0, 0, -2.78, size=[0.18, 1.6, 0.14],
                  color="#D1D5DB", roughness=0.25),
        door_part("vaulthub", "sphere", 0, 0, -2.7, radius=0.3,
                  color="#F59E0B", roughness=0.3, emissive="#92400E",
                  emissiveIntensity=0.4),
    ]
    for i in range(8):
        ang = i * math.pi / 4
        vault_fx.append(door_part(f"vaultbolt{i}", "sphere",
                                  1.78 * math.sin(ang), 1.78 * math.cos(ang), -2.95,
                                  radius=0.17, color="#FBBF24", roughness=0.3))
    vault_fx.append(box("goldplatform", S8, S9, [0.55, 0.5, -2.9],
                        [4.5, 1.0, 1.3], "#78350F", rough=0.8))
    for i, (gx, gr) in enumerate([(-0.9, 1.05), (0.55, 1.4), (1.95, 0.95)]):
        vault_fx.append({"id": f"goldpile{i}", "shape": "facet", "radius": gr, "detail": 0,
                         "color": "#F59E0B", "roughness": 0.3,
                         "emissive": "#92400E", "emissiveIntensity": 0.45,
                         "keyframes": [{"frame": S8, "position": [gx, 1.0 + gr * 0.55, -2.85]},
                                       {"frame": S9, "position": [gx, 1.0 + gr * 0.55, -2.85]}]})
    for i, (cx, cy) in enumerate([(-5.7, 0.85), (-5.7, 2.55), (5.9, 0.85), (5.9, 2.55)]):
        vault_fx.append(box(f"crate{i}", S8, S9, [cx, cy, -2.9], [1.7, 1.7, 1.7],
                            "#92400E" if i % 2 else "#78350F", rough=0.95))
    scenes.append({
        "id": "vault", "location": "living_room", "variant": "red",
        "startFrame": S8, "endFrame": S9,
        "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, cx=0, dist=20, ty=3.9, fov=60)]),
        "fx": vault_fx + compass(
            "vaultcompass", [(S8, [-2.0, 3.5, 3.9]), (S9, [-2.0, 3.5, 3.9])],
            [(S8, 0.9, 1.0), (S8 + 30, 1.25, 1.0), (S9, 0.95, 1.0)], R=0.9),
        "characters": {
            "woman": [kf(S8, [-3.9, 0, 2.7], 0.3, "celebrate", "laugh",
                         bubble="200 years untouched!"),
                      kf(S9, [-3.9, 0, 2.7], 0.3, "dance", "laugh")],
            "cat": hold(S8, S9, [4.2, 0, 2.9], -0.5, "idle", "smile"),
        },
    })

    # 9. LOOP - exact hook composition; needle spins and ends pointing at
    # the viewer, sneakers tiptoe back to their frame-0 spots.
    scenes.append({
        "id": "loop", "location": "shop",
        "startFrame": S9, "endFrame": END,
        "cameraShots": cover(S9, END, [lambda a, b: static_cam(a, b, cx=0.0, dist=21.5, ty=3.4)]),
        "fx": hook_fx("loop", S9, END,
                      [(S9, 1.5, 1.0), (S9 + 20, 1.5 + 2 * math.pi, 1.0),
                       (S9 + 44, 1.5 + 4 * math.pi, 1.0),
                       (S9 + 72, 1.5 + 5.3 * math.pi, 0.55),
                       (END, 1.5 + 6 * math.pi, 0.0)],
                      [(S9, 5.0), (S9 + 55, 5.6), (END, 1.6)],
                      [(S9, [3.8, 0.85, 4.4]), (END, [0.8, 0.85, 4.4])]),
        "characters": {
            "woman": [kf(S9, WOMAN_HOOK, 0.25, "point", "shocked", bubble="$5 compass!"),
                      kf(END, WOMAN_HOOK, 0.25, "point", "shocked", bubble="$5 compass!")],
            "cat": hold(S9, END, CAT_HOOK, -0.8, "idle", "smile"),
        },
    })

    return scenes
