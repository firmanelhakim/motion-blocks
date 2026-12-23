"""WHY DOES METAL FEEL COLDER THAN WOOD? - Science seven, 2 Jan 2027.

HOOK PUSH camera arm: 2.0s push-in opener (manual shot() equivalent aimed
between hero and giant spoon, per BRIEFS.md - close_up dist 8.5/fov 42 is
only ~3.7 studs wide in portrait and would crop the spoon out), then
cover(target_sec=1.9) close -> medium -> wide, wide never twice in a row.
Frame 1: giant frosty spoon filling the right half, hero recoiling shocked,
"70°F. BOTH?!" bubble. No aerial opener, no premise restatement.
Lead: CasualMan kit + kid_girl friend. Music: sky-blue.wav.
Binary comment Q (packaging): "Metal spoon or wooden spoon - which do you grab first?"
"""
import math

from shorts.scene import HALF, OFF, close_up, cover as _cover, face, hold, kf, medium, shot, wide  # noqa: F401


def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=1.9)


TITLE = "WHY DOES METAL FEEL COLDER THAN WOOD?"

BEATS = [
    {"id": "b1", "text": "Why does metal feel colder than wood?", "pause": 0.10},
    {"id": "b2", "text": "Touch both on a freezing morning. The spoon bites. The table does not.", "pause": 0.10},
    {"id": "b3", "text": "But here is the trick. Both are exactly the same temperature.", "pause": 0.10},
    {"id": "b4", "text": "Your hand is warmer than both, so heat flows out of your skin.", "pause": 0.10},
    {"id": "b5", "text": "Metal is a heat highway. It pulls your warmth away fast.", "pause": 0.10},
    {"id": "b6", "text": "Wood is a dirt road. Heat crawls out slowly, so it feels gentle.", "pause": 0.10},
    {"id": "b6b", "text": "A metal bench feels brutal. A wooden bench feels fine.", "pause": 0.10},
    {"id": "b7", "text": "That fast escape is what your skin reads as freezing cold.", "pause": 0.10},
    {"id": "b8", "text": "Scientists call it thermal conductivity. Metal wins by a mile.", "pause": 0.10},
    {"id": "b9", "text": "Same trick on a frozen car door handle in January. Ouch!", "pause": 0.10},
    {"id": "b10", "text": "So the spoon never lied. It just stole your heat faster.", "pause": 0.10},
    {"id": "b11", "text": "Which is why, on a freezing morning...", "pause": 0.30},
]

MUSIC = {"file": "music/sky-blue.wav", "under_voice": 0.022, "gaps": 0.05}

SFX = [
    ("b1", "pop", {"f": 600}),
    ("b2+1.2", "pop_down"),
    ("b3", "sparkle"),
    ("b4+0.5", "whoosh"),
    ("b5", "whoosh"),
    ("b6", "pop", {"f": 450}),
    ("b7", "reveal"),
    ("b8+1.0", "ding_dong"),
    ("b9+2.2", "impact", {"vol": 0.5}),
    ("b10", "reveal"),
    ("b11+0.5", "twist"),
]

CAST = {
    "hero": {"kit": "casualman"},
    "friend": {"extends": "kid_girl", "hair": {"style": "ponytail", "color": "darkBrown"},
               "top": {"style": "hoodie", "color": "teal", "secondary": "white"},
               "bottom": {"style": "jeans", "color": "denim"},
               "shoes": {"color": "white", "sole": "white"}},
}

HERO_HOME = [-2.0, 0, 0.5]     # hook pose: touching the spoon, about to recoil
HERO_LAND = [-3.15, 0, 0.5]
FRIEND_P = [4.7, 0, -0.6]


def box(fid, a, b, pos, size, color, pos2=None, opacity=None, emissive=None, rotation=None, rough=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": [{"frame": a, "position": pos},
                       {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.9
    if rotation:
        d["rotation"] = rotation
    if rough is not None:
        d["roughness"] = rough
    return d


def ball(fid, a, b, pos, r, color, pos2=None, emissive=None, opacity=None):
    d = {"id": fid, "shape": "sphere", "radius": r, "color": color,
         "keyframes": [{"frame": a, "position": pos},
                       {"frame": b, "position": pos2 or pos}]}
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.7
    if opacity is not None:
        d["opacity"] = opacity
    return d


def spoon_fx(a, b, cx=0.95, cy=4.95, z=-0.1, s=1.0, tag="spoon"):
    """Giant silver spoon: flattened-look bowl (bright rim sphere + darker
    inner sphere toward camera), long diagonal handle, frost sparkles."""
    fx = [
        ball(f"{tag}-bowl", a, b, [cx, cy, z], 1.62 * s, "#E5E7EB", emissive="#9CA3AF"),
        ball(f"{tag}-inner", a, b, [cx, cy + 0.08 * s, z + 0.55 * s], 1.24 * s, "#9CA3AF"),
        box(f"{tag}-handle", a, b, [cx + 1.45 * s, cy - 2.35 * s, z + 0.3 * s],
            [0.62 * s, 4.7 * s, 0.34 * s], "#E5E7EB", rotation=[0, 0, -0.52], rough=0.2),
        box(f"{tag}-neck", a, b, [cx + 0.85 * s, cy - 1.55 * s, z],
            [0.72 * s, 1.7 * s, 0.38 * s], "#E5E7EB", rotation=[0, 0, -0.60], rough=0.25),
    ]
    frost = [(-1.15, 1.05), (-0.35, 1.5), (0.65, 1.35), (1.25, 0.65), (-1.45, 0.1), (1.5, -0.35)]
    for i, (dx, dy) in enumerate(frost):
        fx.append(ball(f"{tag}-frost{i}", a, b,
                       [cx + dx * s, cy + dy * s, z + 1.15 * s], 0.22 * s, "#FFFFFF",
                       emissive="#BAE6FD"))
    return fx


def thermometer_fx(a, b, x, y, z, tag):
    """White thermometer card with red bulb + column (no fx text exists;
    the 70F bubble carries the number)."""
    return [
        box(f"{tag}-card", a, b, [x, y, z], [0.85, 2.3, 0.16], "#FFFFFF"),
        box(f"{tag}-col", a, b, [x, y + 0.15, z + 0.12], [0.26, 1.35, 0.1], "#EF4444",
            emissive="#DC2626"),
        ball(f"{tag}-bulb", a, b, [x, y - 0.72, z + 0.14], 0.34, "#EF4444", emissive="#DC2626"),
    ]


def table_fx(a, b):
    """Wooden table the calm friend stands behind (right side of kitchen)."""
    fx = [box("table-top", a, b, [4.7, 2.25, 0.95], [4.6, 0.38, 2.3], "#B45309", rough=0.85),
          box("table-edge", a, b, [4.7, 2.02, 0.95], [4.6, 0.16, 2.3], "#92400E", rough=0.85)]
    for i, (x, z) in enumerate([(2.75, 0.15), (6.65, 0.15), (2.75, 1.75), (6.65, 1.75)]):
        fx.append(box(f"table-leg{i}", a, b, [x, 1.0, z], [0.34, 2.0, 0.34], "#78350F"))
    # wood grain stripes on top
    for i, dz in enumerate([-0.65, 0.0, 0.65]):
        fx.append(box(f"table-grain{i}", a, b, [4.7, 2.46, 0.95 + dz],
                      [4.3, 0.05, 0.16], "#92400E"))
    return fx


def hook_scene(a, b, scene_id, loop=False):
    """Kitchen hook (and loop mirror): giant spoon right, hero recoils left
    with an airborne jump by ~1s, calm friend behind the wooden table.
    Opener = 2.0s Hook Push (manual equivalent, dist ~13.5 -> 11, fov 42);
    then cover(1.9) close -> medium -> wide."""
    d = b - a
    # recoil timing (frames from scene start); loop scene is shorter
    t_touch = a + min(20, d // 4)
    t_apex = a + min(34, d // 2)
    t_land = a + min(47, (3 * d) // 4)
    if loop:
        shots = [shot(a, b, [-0.2, 5.8, 16.5], [-0.2, 5.6, 14.2],
                      [-0.2, 4.4, 0], [-0.2, 4.4, 0], 44)]
        hero = [kf(a, HERO_HOME, 0.35, "point", "shocked", bubble="70°F. BOTH?!"),
                kf(b, HERO_HOME, 0.35, "point", "shocked")]
    else:
        push_end = a + 60  # 2.0s Hook Push
        shots = [shot(a, push_end, [0.0, 5.8, 16.5], [-0.45, 5.6, 14.8],
                      [0.0, 4.4, 0], [-0.45, 4.4, 0], 44)]
        shots += cover(push_end, b, [
            lambda x, y: close_up(x, y, HERO_LAND, scale=1.5, dist=8.5, push=1.6, fov=42),
            lambda x, y: medium(x, y, [0.6, 0, 0.2], dist=17.5, fov=50),
            lambda x, y: shot(x, y, [0, 6.8, 21], [0, 6.5, 19.5], [0.3, 4.2, 0], [0.3, 4.2, 0], 54),
        ])
        hero = [
            kf(a, HERO_HOME, 0.35, "point", "shocked", bubble="70°F. BOTH?!"),
            kf(t_touch, HERO_HOME, 0.35, "point", "shocked"),          # bubble cleared
            kf(t_apex, [-2.7, 1.15, 0.5], 0.2, "jump", "shocked", rz=0.16),
            kf(t_land, HERO_LAND, 0.3, "idle", "shocked", rz=0.08),
            kf(t_land + 16, HERO_LAND, 0.45, "point", "shocked", rz=0),
            kf(b, HERO_LAND, 0.45, "point", "shocked"),
        ]
    return {
        "id": scene_id, "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "characters": {
            "hero": hero,
            "friend": hold(a, b, FRIEND_P, -0.25, "idle", "smile"),
        },
        "fx": spoon_fx(a, b) + table_fx(a, b)
              + thermometer_fx(a, b, 3.35, 7.15, -0.6, "therm-spoon")
              + thermometer_fx(a, b, 6.55, 4.35, -0.6, "therm-table"),
    }


def heat_arrows(a, b):
    """Emissive heat arrows streaming from hero's hand (x~-1.6) into the
    classroom spoon (x~0.9): 4 staggered travellers with reset jumps.
    One slow arrow crawls toward the wood plank on the right."""
    fx = []
    period = 66
    for i in range(4):
        keys = []
        t = a + i * (period // 4)
        while t < b:
            t2 = min(t + period, b)
            keys.append({"frame": t, "position": [-1.55, 4.35, 0.9]})
            keys.append({"frame": t2, "position": [0.75, 4.35, 0.9]})
            if t2 < b:
                keys.append({"frame": t2 + 1, "position": [-1.55, 4.35, 0.9]})
            t = t2 + 1
        fx.append({"id": f"heat{i}", "shape": "box", "size": [0.85, 0.34, 0.34],
                   "color": "#F97316", "emissive": "#EA580C", "emissiveIntensity": 1.0,
                   "rotation": [0, 0, 0], "keyframes": keys})
        fx.append({"id": f"heat{i}-tip", "shape": "box", "size": [0.4, 0.62, 0.4],
                   "color": "#FDBA74", "emissive": "#F97316", "emissiveIntensity": 1.0,
                   "rotation": [0, 0, math.pi / 4],
                   "keyframes": [{"frame": k["frame"],
                                  "position": [k["position"][0] + 0.6, 4.35, 0.9]}
                                 for k in keys]})
    # slow crawl toward wood: barely moves across the whole scene
    fx.append(box("heat-slow", a, b, [2.55, 4.35, 0.9], [0.85, 0.34, 0.34], "#F97316",
                  pos2=[3.15, 4.35, 0.9], emissive="#EA580C"))
    return fx


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b3"] - 1     # classroom mechanism b3-b8
    S3 = B["b9"] - 1     # frozen car handle b9-b10
    S4 = B["b11"] - 1    # loop

    classroom = {
        "id": "mechanism", "location": "classroom",
        "boardText": ["SAME TEMPERATURE", "METAL = HEAT HIGHWAY",
                      "WOOD = DIRT ROAD", "FAST HEAT LOSS = COLD"],
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda x, y: close_up(x, y, [-3.1, 0, 0.5], scale=1.5, dist=8.5, push=1.6, fov=42),
            lambda x, y: medium(x, y, [0.4, 0, 0.2], dist=18, fov=50),
            lambda x, y: shot(x, y, [0, 7.2, 22], [0, 6.9, 20.5], [0.2, 4.6, -1], [0.2, 4.6, -1], 54),
        ]),
        "characters": {
            "hero": [kf(S2, [-3.1, 0, 0.5], 0.55, "point", "shocked"),
                     kf(B["b5"], [-3.1, 0, 0.5], 0.55, "point", "panic"),
                     kf(B["b7"], [-3.1, 0, 0.5], 0.35, "idle", "shocked"),
                     kf(S3, [-3.1, 0, 0.5], 0.35, "idle", "shocked")],
            "friend": [kf(S2, [4.4, 0, 0.5], -0.4, "point", "smile"),
                       kf(B["b6"], [4.4, 0, 0.5], -0.55, "idle", "smile"),
                       kf(B["b8"], [4.4, 0, 0.5], -0.2, "celebrate", "laugh"),
                       kf(S3, [4.4, 0, 0.5], -0.2, "celebrate", "laugh")],
        },
        "fx": spoon_fx(S2, S3, cx=1.55, cy=4.5, z=-0.7, s=0.78, tag="class-spoon")
              + [box("wood-plank", S2, S3, [5.85, 3.1, -1.2], [0.55, 6.2, 1.5], "#B45309",
                     rotation=[0, 0, 0.10], rough=0.9),
                 box("wood-plank2", S2, S3, [6.55, 3.1, -1.2], [0.55, 6.2, 1.5], "#92400E",
                     rotation=[0, 0, 0.10], rough=0.9)]
              + heat_arrows(S2, S3),
    }

    # Frozen car door handle: simple fx car, chrome handle, hero grabs + recoils.
    car_fx = [
        box("snow-ground", S3, S4, [0, 0.09, 0.6], [19, 0.18, 8.5], "#F1F5F9"),
        box("car-body", S3, S4, [3.1, 1.75, -1.6], [7.6, 1.9, 3.1], "#2563EB", rough=0.35),
        box("car-cabin", S3, S4, [3.3, 3.45, -1.6], [4.3, 1.7, 2.9], "#1D4ED8", rough=0.35),
        box("car-window", S3, S4, [3.3, 3.55, -0.08], [3.7, 1.15, 0.14], "#BAE6FD", rough=0.15),
        box("car-doorline", S3, S4, [1.15, 1.75, -0.02], [0.12, 1.8, 0.1], "#1E3A8A"),
        box("car-handle", S3, S4, [0.35, 2.72, 0.12], [1.5, 0.3, 0.24], "#E5E7EB",
            emissive="#9CA3AF", rough=0.2),
        ball("wheel-f", S3, S4, [5.9, 0.85, -0.05], 0.88, "#111827"),
        ball("wheel-r", S3, S4, [0.6, 0.85, -0.05], 0.88, "#111827"),
        ball("hub-f", S3, S4, [5.9, 0.85, 0.55], 0.42, "#D1D5DB"),
        ball("hub-r", S3, S4, [0.6, 0.85, 0.55], 0.42, "#D1D5DB"),
        box("car-snowtop", S3, S4, [3.3, 4.45, -1.6], [4.5, 0.32, 3.0], "#FFFFFF"),
    ]
    for i, (x, y) in enumerate([(-0.25, 3.05), (0.35, 3.12), (0.95, 3.02)]):
        car_fx.append(ball(f"handle-frost{i}", S3, S4, [x, y, 0.3], 0.24, "#FFFFFF",
                           emissive="#BAE6FD"))
    grab = B["b9"] + 55          # "Ouch!" recoil moment
    car = {
        "id": "car_handle", "location": "house", "variant": "white", "skyColor": "#BFDBFE",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda x, y: close_up(x, y, [-2.4, 0, 0.6], scale=1.5, dist=8.5, push=1.6, fov=42),
            lambda x, y: medium(x, y, [-0.6, 0, 0], dist=18, fov=50),
            lambda x, y: shot(x, y, [-0.4, 6.6, 21.5], [-0.4, 6.3, 20], [-0.2, 3.9, -0.5], [-0.2, 3.9, -0.5], 54),
            lambda x, y: close_up(x, y, [-4.7, 0, 0.6], scale=1.5, dist=8.5, push=1.6, fov=42),
        ]),
        "characters": {
            "hero": [
                kf(S3, [-2.4, 0, 0.6], 0.6, "point", "smile"),
                kf(grab, [-2.4, 0, 0.6], 0.6, "point", "shocked"),
                kf(grab + 13, [-3.6, 1.15, 0.6], 0.3, "jump", "panic", rz=0.18),
                kf(grab + 26, [-4.7, 0, 0.6], 0.35, "idle", "panic", rz=0.08),
                kf(grab + 42, [-4.7, 0, 0.6], 0.5, "point", "shocked", rz=0),
                kf(S4, [-4.7, 0, 0.6], 0.5, "point", "shocked"),
            ],
        },
        "fx": car_fx,
    }

    return [hook_scene(0, S2, "hook"), classroom, car, hook_scene(S4, END, "loop", loop=True)]
