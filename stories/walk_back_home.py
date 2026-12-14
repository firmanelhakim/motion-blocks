"""SHE BOUGHT A $5 ANTIQUE COMPASS—AND FOLLOWED IT TO A VAULT - One Strange Rule.

Script 10 of 10 (the maintainer, 2026-12-14): possessions walk back to their store;
a woman follows a $5 antique compass to a forgotten 1800s trading post.

Cast (fresh): lead = R6 woman (wavy auburn hair, mustard jacket) + the cat
earns its place watching sneakers escape and following the compass.
Hook/loop sleeper = dad preset. Shopkeeper + driver support.

Staging: walking items = fx boxes with tiny leg boxes and y-bob tiptoe
keyframes (sneakers, toaster, couches, thrift items circling); compass =
brass ring + needle box rolling upright; fridge chained with a torus ring;
vault = living-room trading post with gold facet piles and antique crates.
Loop ending mirrors the hook bedroom framing.

Build: python scripts/make_short.py stories/walk_back_home.py --stills
"""
import math

from shorts.scene import HALF, OFF, cover, face, hold, kf, medium, shot, static_shot, wide  # noqa: F401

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
    "cat": {"kit": "cat"},
}


def walker(prefix, keys, body_size, body_color, leg_h=0.55, bob=0.16):
    """An item walking: body box + two tiny leg boxes, y-bob between keys.
    keys: [(frame, [x, y, z]), ...] with y = body centre height."""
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


def sneakers(prefix, start, end, x0, x1, z):
    """A pair of red sneakers tiptoeing from x0 to x1."""
    fx = []
    for i, dz in enumerate([-0.55, 0.55]):
        mid = (start + end) // 2
        keys = [(start, [x0, 0.62, z + dz]),
                (mid, [(x0 + x1) / 2, 0.62, z + dz]),
                (end, [x1, 0.62, z + dz])]
        fx += walker(f"{prefix}{i}", keys, [1.25, 0.55, 0.6],
                     "#DC2626" if i == 0 else "#B91C1C", leg_h=0.42, bob=0.2)
        # white sole
        fx.append({"id": f"{prefix}{i}sole", "shape": "box", "size": [1.35, 0.18, 0.68],
                   "color": "#FFFFFF", "roughness": 0.6,
                   "keyframes": [{"frame": f, "position": [p[0], 0.42, p[2]]}
                                 for f, p in keys]})
    return fx


def compass(prefix, keys):
    """Brass ring + needle, rolling upright along keys [(frame, [x,y,z])]."""
    return [
        {"id": prefix + "ring", "shape": "ring", "radius": 0.62, "tube": 0.14,
         "color": "#92400E", "roughness": 0.35, "rotation": [0, 0, 0],
         "keyframes": [{"frame": f, "position": p} for f, p in keys]},
        {"id": prefix + "needle", "shape": "box", "size": [0.14, 1.0, 0.1],
         "color": "#111827", "roughness": 0.4, "rotation": [0, 0, 0.7],
         "keyframes": [{"frame": f, "position": p} for f, p in keys]},
    ]


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # rule + antique purchase (shop)
    S3 = B["b4"] - 1    # fridge chained (kitchen)
    S4 = B["b5"] - 1    # couch herd (crossroads)
    S5 = B["b6"] - 1    # thrift circles (playground)
    S6 = B["b8"] - 1    # twist: compass on floor (living room)
    S7 = B["b10"] - 1   # follow compass (street)
    S8 = B["b11"] - 1   # trading post vault (living room red)
    S9 = B["b12"] - 1   # loop bedroom mirror

    WOMAN_P = [-2.4, 0, 1.0]
    scenes = []

    # 1. HOOK - bedroom dawn: sneakers tiptoe out, toaster follows, cat watches
    scenes.append({
        "id": "hook", "location": "bedroom", "variant": "yellow", "isNight": True,
        "startFrame": 0, "endFrame": S2,
        "cameraShots": cover(0, S2, [
            lambda a, b: static_shot(a, b, [0, 6.2, 17.5], [0, 3.2, 0.5], 54),
            lambda a, b: shot(a, b, [2, 5.2, 13], [1.7, 5.0, 12.2], [0, 2.6, 1.2], [0, 2.6, 1.2], 50),
        ]),
        "fx": sneakers("shoe", 6, S2, -3.2, 4.4, 3.8)
              + walker("toaster", [(6, [-5.2, 0.85, 3.8]),
                                   ((6 + S2) // 2, [-0.6, 0.85, 3.8]),
                                   (S2, [3.4, 0.85, 3.8])],
                       [1.15, 0.85, 0.8], "#9CA3AF", leg_h=0.5, bob=0.14),
        "characters": {
            "sleeper": [kf(0, [-3.6, 0, 0.2], 0.7, "idle", "sleeping"),
                        kf(B["b1"] + 30, [-3.6, 0, 0.2], 0.8, "point", "shocked",
                           bubble="My sneakers?!"),
                        kf(S2, [-3.6, 0, 0.2], 0.8, "idle", "shocked")],
            "cat": hold(0, S2, [3.4, 0, 5.8], -0.7, "idle", "smile"),
        },
    })

    # 2. STAKES - shop: woman buys the $5 compass on purpose
    scenes.append({
        "id": "purchase", "location": "shop",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: shot(a, b, [-6.5, 7.0, 16.5], [-6.0, 6.7, 15.8], [0.2, 3.0, 0.6], [0.2, 3.0, 0.6], 54),
            lambda a, b: medium(a, b, WOMAN_P, dist=12),
        ]),
        "fx": compass("buycompass", [(S2, [-0.7, 1.5, 0.6]), (S3, [-0.7, 1.5, 0.6])]),
        "characters": {
            "woman": [kf(S2, WOMAN_P, 0.6, "point", "smile", bubble="$5. Sold."),
                      kf(S3, WOMAN_P, 0.6, "celebrate", "laugh")],
            "keeper": [kf(S2, [2.4, 0, 0.6], -0.6, "idle", "shocked", bubble="It walks, dear."),
                       kf(S3, [2.4, 0, 0.6], -0.6, "idle", "deadpan")],
        },
    })

    # 3. FRIDGE CHAIN - kitchen: fridge ringed with a chain torus + padlock
    scenes.append({
        "id": "fridge", "location": "kitchen", "variant": "green",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda a, b: static_shot(a, b, [0, 6.2, 17], [0, 3.6, 0], 54),
            lambda a, b: medium(a, b, [-2.8, 0, 0.8], dist=12.5),
        ]),
        "fx": [
            {"id": "fridge", "shape": "box", "size": [2.3, 4.6, 2.0], "color": "#E5E7EB",
             "roughness": 0.4,
             "keyframes": [{"frame": S3, "position": [2.8, 2.3, -0.8]},
                           {"frame": S4, "position": [2.8, 2.3, -0.8]}]},
            {"id": "chain", "shape": "ring", "radius": 1.85, "tube": 0.13,
             "color": "#374151", "roughness": 0.5, "rotation": [math.pi / 2, 0, 0],
             "keyframes": [{"frame": S3, "position": [2.8, 2.5, -0.8]},
                           {"frame": S4, "position": [2.8, 2.5, -0.8]}]},
            {"id": "padlock", "shape": "box", "size": [0.55, 0.7, 0.3], "color": "#F59E0B",
             "roughness": 0.35,
             "keyframes": [{"frame": S3, "position": [2.8, 2.0, 1.15]},
                           {"frame": S4, "position": [2.8, 2.0, 1.15]}]},
        ],
        "characters": {
            "sleeper": [kf(S3, [-2.8, 0, 0.8], 0.65, "point", "angry", bubble="Stay. Put."),
                        kf(S4, [-2.8, 0, 0.8], 0.65, "idle", "angry")],
        },
    })

    # 4. COUCH HERD - crossroads: three couches march, car stopped
    couches = []
    for i, (cz, col) in enumerate([(-2.6, "#7C3AED"), (1.4, "#0EA5E9"), (5.4, "#F97316")]):
        keys = [(S4, [-9.5 - i * 1.5, 1.05, cz]),
                ((S4 + S5) // 2, [-1.5 - i * 1.5, 1.05, cz]),
                (S5, [6.5 - i * 1.5, 1.05, cz])]
        couches += walker(f"couch{i}", keys, [3.4, 1.15, 1.7], col, leg_h=0.55, bob=0.12)
        couches.append({"id": f"couch{i}back", "shape": "box", "size": [3.4, 1.5, 0.5],
                        "color": col, "roughness": 0.85,
                        "keyframes": [{"frame": f, "position": [p[0], 2.1, p[2] - 0.62]}
                                      for f, p in keys]})
    scenes.append({
        "id": "couches", "location": "crossroads",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: shot(a, b, [-2.5, 7.2, 19.5], [-2.0, 6.9, 18.8], [0.5, 2.6, 1.0], [0.5, 2.6, 1.0], 54),
            lambda a, b: shot(a, b, [-5, 6, 17], [-4.5, 5.7, 16], [0, 3.2, 1], [0, 3.2, 1], 54),
        ]),
        "fx": couches + [
            {"id": "carbody", "shape": "box", "size": [4.6, 1.3, 2.2], "color": "#2563EB",
             "roughness": 0.35,
             "keyframes": [{"frame": S4, "position": [5.4, 1.15, -5.4]},
                           {"frame": S5, "position": [5.4, 1.15, -5.4]}]},
            {"id": "carcab", "shape": "box", "size": [2.4, 1.1, 2.0], "color": "#1E3A8A",
             "roughness": 0.3,
             "keyframes": [{"frame": S4, "position": [5.2, 2.3, -5.4]},
                           {"frame": S5, "position": [5.2, 2.3, -5.4]}]},
        ],
        "characters": {
            "driver": [kf(S4, [5.6, 0, -1.4], -0.5, "point", "shocked", bubble="Couch crossing!"),
                       kf(S5, [5.6, 0, -1.4], -0.5, "idle", "deadpan")],
        },
    })

    # 5. THRIFT CIRCLES - playground: items wander in confused circles
    items = []
    for i, (col, size) in enumerate([("#EC4899", [1.4, 2.0, 1.4]),
                                     ("#22C55E", [1.7, 1.3, 1.7]),
                                     ("#EAB308", [1.25, 2.5, 1.25])]):
        keys = []
        steps = 8
        for s in range(steps + 1):
            f = S5 + round((S6 - S5) * s / steps)
            ang = i * 2.1 + s * (math.pi / 2)
            keys.append((f, [3.3 * math.cos(ang), size[1] / 2 + 0.5,
                             1.2 + 3.3 * math.sin(ang)]))
        items += walker(f"thrift{i}", keys, size, col, leg_h=0.5, bob=0.1)
    scenes.append({
        "id": "thrift", "location": "playground",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: wide(a, b, [0, 0, 1.2], 22),
            lambda a, b: medium(a, b, [-4.6, 0, 3.4], dist=13),
        ]),
        "fx": items,
        "characters": {
            "woman": [kf(S5, [-4.6, 0, 3.4], 0.6, "idle", "deadpan", bubble="Poor things."),
                      kf(S6, [-4.6, 0, 3.4], 0.6, "idle", "smile")],
        },
    })

    # 6. TWIST - living room: compass set free on the floor, door open
    scenes.append({
        "id": "twist", "location": "living_room", "variant": "yellow",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: static_shot(a, b, [0, 6.2, 17.5], [0, 3.4, 0.5], 54),
            lambda a, b: medium(a, b, WOMAN_P, dist=12),
        ]),
        "fx": compass("floorcompass",
                      [(S6, [0.4, 0.78, 2.2]), (B["b9"], [0.4, 0.78, 2.2]),
                       (S7, [3.6, 0.78, 2.6])]),
        "characters": {
            "woman": [kf(S6, WOMAN_P, 0.55, "point", "smile", bubble="No expiration date."),
                      kf(B["b9"] + 20, WOMAN_P, 0.7, "idle", "laugh"),
                      kf(S7, [-0.6, 0, 1.4], HALF, "walk", "laugh")],
            "cat": hold(S6, S7, [-5.4, 0, 4.6], 0.6, "idle", "smile"),
        },
    })

    # 7. FOLLOW - street: compass rolls ahead, woman + cat follow
    scenes.append({
        "id": "follow", "location": "street",
        "startFrame": S7, "endFrame": S8,
        "cameraShots": cover(S7, S8, [
            lambda a, b: wide(a, b, [0, 0, 1.2], 23),
            lambda a, b: shot(a, b, [-3, 5.6, 15.5], [-2.5, 5.3, 14.8], [0.5, 3.0, 1], [0.5, 3.0, 1], 52),
        ]),
        "fx": compass("rollcompass",
                      [(S7, [-5.6, 0.78, 2.6]), ((S7 + S8) // 2, [0.2, 0.78, 2.6]),
                       (S8, [6.2, 0.78, 2.6])]),
        "characters": {
            "woman": [kf(S7, [-8.2, 0, 1.2], HALF, "walk", "smile"),
                      kf((S7 + S8) // 2, [-2.6, 0, 1.2], HALF, "walk", "smile",
                         bubble="Six miles..."),
                      kf(S8, [3.4, 0, 1.2], HALF, "walk", "laugh")],
            "cat": [kf(S7, [-8.4, 0, 6.2], HALF, "walk", "smile"),
                    kf(S8, [3.2, 0, 6.2], HALF, "walk", "smile")],
        },
    })

    # 8. VAULT - trading post interior: gold piles, antique crates, compass home
    gold = []
    for i, (gx, gz, r) in enumerate([(-4.6, -1.6, 1.5), (-2.6, -2.4, 1.15),
                                     (4.4, -1.8, 1.4), (2.6, -2.6, 1.0)]):
        gold.append({"id": f"goldpile{i}", "shape": "facet", "radius": r, "detail": 0,
                     "color": "#F59E0B", "roughness": 0.3,
                     "emissive": "#92400E", "emissiveIntensity": 0.35,
                     "keyframes": [{"frame": S8, "position": [gx, r * 0.55, gz]},
                                   {"frame": S9, "position": [gx, r * 0.55, gz]}]})
    crates = [{"id": f"crate{i}", "shape": "box", "size": [1.7, 1.7, 1.7],
               "color": "#92400E" if i % 2 else "#78350F", "roughness": 0.95,
               "keyframes": [{"frame": S8, "position": [cx, cy, -3.2]},
                             {"frame": S9, "position": [cx, cy, -3.2]}]}
              for i, (cx, cy) in enumerate([(-6.4, 0.85), (-6.4, 2.55), (6.4, 0.85), (6.4, 2.55)])]
    scenes.append({
        "id": "vault", "location": "living_room", "variant": "red",
        "startFrame": S8, "endFrame": S9,
        "cameraShots": cover(S8, S9, [
            lambda a, b: static_shot(a, b, [0, 6.4, 18], [0, 3.4, 0], 54),
            lambda a, b: medium(a, b, [0, 0, 1.2], dist=13),
        ]),
        "fx": gold + crates + compass("homecompass",
                                     [(S8, [0, 0.78, 3.4]), (S9, [0, 0.78, 3.4])]),
        "characters": {
            "woman": [kf(S8, [0, 0, 0.6], 0.15, "celebrate", "laugh",
                         bubble="200 years untouched!"),
                      kf(S9, [0, 0, 0.6], 0.15, "dance", "laugh")],
            "cat": hold(S8, S9, [4.2, 0, 3.6], -0.5, "idle", "smile"),
        },
    })

    # 9. LOOP - bedroom mirror: sneakers tiptoe again at 6 AM
    scenes.append({
        "id": "loop", "location": "bedroom", "variant": "yellow", "isNight": True,
        "startFrame": S9, "endFrame": END,
        "cameraShots": cover(S9, END, [
            lambda a, b: static_shot(a, b, [0, 6.2, 17.5], [0, 3.2, 0.5], 54),
            lambda a, b: shot(a, b, [2, 5.2, 13], [1.7, 5.0, 12.2], [0, 2.6, 1.2], [0, 2.6, 1.2], 50),
        ]),
        "fx": sneakers("loopshoe", S9 + 16, END, -3.2, 3.6, 3.8),
        "characters": {
            "sleeper": [kf(S9, [-3.6, 0, 0.2], 0.7, "idle", "sleeping"),
                        kf(B["b12"] + 40, [-3.6, 0, 0.2], 0.8, "point", "shocked"),
                        kf(END, [-3.6, 0, 0.2], 0.8, "idle", "shocked")],
            "cat": hold(S9, END, [3.4, 0, 5.8], -0.7, "idle", "smile"),
        },
    })

    return scenes
