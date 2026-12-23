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


HERO_HOME = [-1.9, 0, 0.5]    # hook pose: hand on the spoon bowl, about to recoil
HERO_LAND = [-2.45, 0, 0.5]     # short recoil, stays whole inside the push frame
FRIEND_P = [2.7, 0, 0.9]      # whole, in front of the wooden table (right)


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


def segment(fid, a, b, p1, p2, width, depth, color, rough=0.25):
    """Box stretched between two points (spoon neck/handle): no gaps."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    length = math.hypot(dx, dy)
    # local +Y after rz=theta maps to (-sin, cos); aim it from p2 back to p1
    theta = math.atan2(dx, -dy)
    return box(fid, a, b, [(p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, p1[2]],
               [width, length + width * 0.6, depth], color,
               rotation=[0, 0, theta], rough=rough)


def spoon_fx(a, b, cx, cy, z, r, handle_end, tag="spoon"):
    """Giant spoon that reads as a spoon: ELONGATED oval bowl (3 stacked
    spheres, darker inner oval toward camera), a connected neck tapering
    into a narrow handle that ends ON the floor. Frost sits on the inner
    bowl / handle, never as a ring around the rim."""
    fx = []
    # elongated oval bowl from horizontal slices following an ellipse
    # profile - smooth silhouette, reads as a spoon bowl at phone size
    for i in range(21):
        t = -1.0 + i * 0.1                       # -1 .. 1 down the bowl
        w = 2.0 * r * math.sqrt(max(0.04, 1.0 - t * t))
        fx.append(box(f"{tag}-bowl{i}", a, b, [cx, cy + t * 1.85 * r, z],
                      [w, 0.24 * r, 0.34 * r], "#E5E7EB", rough=0.25))
    for i in range(17):
        t = -1.0 + i * 0.125
        w = 1.44 * r * math.sqrt(max(0.04, 1.0 - t * t))
        fx.append(box(f"{tag}-inner{i}", a, b, [cx, cy + t * 1.42 * r, z + 0.20 * r],
                      [w, 0.23 * r, 0.20 * r], "#93A1B3", rough=0.35))
    bowl_bottom = [cx + 0.15 * r, cy - 1.70 * r, z + 0.10 * r]
    neck_end = [bowl_bottom[0] + (handle_end[0] - bowl_bottom[0]) * 0.38,
                bowl_bottom[1] + (handle_end[1] - bowl_bottom[1]) * 0.38,
                z + 0.18 * r]
    fx.append(segment(f"{tag}-neck", a, b, bowl_bottom, neck_end,
                      0.62 * r, 0.34 * r, "#AEB8C4"))
    fx.append(segment(f"{tag}-handle", a, b, neck_end,
                      [handle_end[0], handle_end[1], z + 0.18 * r],
                      0.46 * r, 0.32 * r, "#C3CAD4"))
    # frost clings to the handle, not dotted over the bowl
    for i, t in enumerate((0.25, 0.55, 0.85)):
        fx.append(ball(f"{tag}-frost{i}", a, b,
                       [neck_end[0] + (handle_end[0] - neck_end[0]) * t,
                        neck_end[1] + (handle_end[1] - neck_end[1]) * t,
                        z + 0.40 * r], 0.11 * r, "#BAE6FD", emissive="#BAE6FD"))
    return fx


def thermometer_fx(a, b, x, y, z, tag):
    """Wall-mounted thermometer card; identical mid-height column on both
    (70F is the point - neither reads hot or cold)."""
    return [
        box(f"{tag}-back", a, b, [x, y, z - 0.06], [1.05, 2.5, 0.12], "#1E40AF"),
        box(f"{tag}-card", a, b, [x, y, z], [0.85, 2.3, 0.16], "#FFFFFF"),
        box(f"{tag}-col", a, b, [x, y - 0.05, z + 0.12], [0.26, 0.85, 0.1], "#EF4444",
            emissive="#DC2626"),
        ball(f"{tag}-bulb", a, b, [x, y - 0.72, z + 0.14], 0.34, "#EF4444", emissive="#DC2626"),
    ]


def table_fx(a, b):
    """Wooden table right of the spoon, behind the friend: top, front apron
    with grain stripes and legs all read as wood at phone size."""
    fx = [box("table-top", a, b, [1.35, 2.32, -0.4], [3.0, 0.36, 2.1], "#B45309", rough=0.85),
          box("table-apron", a, b, [1.35, 1.55, 0.52], [3.0, 1.25, 0.22], "#92400E", rough=0.9)]
    for i, (x, z) in enumerate([(-0.05, -1.15), (2.75, -1.15), (-0.05, 0.35), (2.75, 0.35)]):
        fx.append(box(f"table-leg{i}", a, b, [x, 1.05, z], [0.36, 2.1, 0.36], "#78350F"))
    for i, dy in enumerate([-0.24, 0.05, 0.34]):
        fx.append(box(f"table-grain{i}", a, b, [1.35, 1.55 + dy, 0.66],
                      [3.15, 0.10, 0.06], "#D97706"))
    for i, dz in enumerate([-0.6, 0.0, 0.6]):
        fx.append(box(f"table-topgrain{i}", a, b, [1.35, 2.52, -0.4 + dz],
                      [3.15, 0.05, 0.16], "#92400E"))
    return fx


def kitchen_fx(a, b):
    return (spoon_fx(a, b, cx=-0.45, cy=5.6, z=0.9, r=1.05,
                     handle_end=[0.50, 0.22], tag="spoon")
            + table_fx(a, b)
            + thermometer_fx(a, b, -3.55, 8.0, -7.85, "therm-spoon")
            + thermometer_fx(a, b, 3.55, 8.0, -7.85, "therm-table"))


def hook_scene(a, b):
    """Kitchen hook: hero hand on the giant spoon bowl (left), calm friend
    whole in front of the wooden table (right). HOOK PUSH arm: 2.0s push
    fov 42, camera drifting left with the short recoil so hero AND friend
    stay whole; then cover(1.9) close -> medium."""
    push_end = a + 60  # 2.0s Hook Push
    shots = [shot(a, push_end, [0.0, 6.8, 24.3], [-0.05, 6.5, 22.3],
                  [0.0, 4.6, 0], [-0.05, 4.6, 0], 42)]
    shots += cover(push_end, b, [
        lambda x, y: shot(x, y, [-1.7, 5.6, 11.5], [-1.7, 5.4, 10.2],
                          [-1.7, 4.3, 0.3], [-1.7, 4.3, 0.3], 44),
        lambda x, y: shot(x, y, [0.0, 6.8, 22.5], [0.0, 6.5, 21.2],
                          [0.0, 4.4, 0], [0.0, 4.4, 0], 48),
    ])
    hero = [
        kf(a, HERO_HOME, 0.35, "point", "shocked", bubble="70°F. BOTH?!"),
        kf(a + 20, HERO_HOME, 0.35, "point", "shocked"),      # bubble cleared
        kf(a + 34, [-2.25, 1.12, 0.5], 0.2, "jump", "shocked", rz=0.16),
        kf(a + 47, HERO_LAND, 0.3, "idle", "shocked", rz=0.08),
        kf(a + 63, HERO_LAND, 0.45, "point", "shocked", rz=0),
        kf(b, HERO_LAND, 0.45, "point", "shocked"),
    ]
    return {
        "id": "hook", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "characters": {
            "hero": hero,
            "friend": hold(a, b, FRIEND_P, -0.25, "idle", "smile"),
        },
        "fx": kitchen_fx(a, b),
    }


def return_scene(a, b, bubble_frame):
    """Kitchen return (b10 tail + b11 loop): same framing/pose as frame 1,
    bubble back for b11, final wide echoes the opener."""
    shots = cover(a, b, [
        lambda x, y: shot(x, y, [-1.7, 5.6, 11.5], [-1.7, 5.4, 10.2],
                          [-1.7, 4.3, 0.3], [-1.7, 4.3, 0.3], 44),
        lambda x, y: shot(x, y, [0.0, 6.8, 22.5], [0.0, 6.5, 21.2],
                          [0.0, 4.4, 0], [0.0, 4.4, 0], 48),
        lambda x, y: shot(x, y, [0.0, 6.8, 24.3], [0.0, 6.6, 23.0],
                          [0.0, 4.6, 0], [0.0, 4.6, 0], 42),
    ])
    hero = [
        kf(a, HERO_HOME, 0.35, "point", "shocked"),
        kf(bubble_frame, HERO_HOME, 0.35, "point", "shocked", bubble="70°F. BOTH?!"),
        kf(b, HERO_HOME, 0.35, "point", "shocked"),
    ]
    return {
        "id": "loop", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "characters": {
            "hero": hero,
            "friend": hold(a, b, FRIEND_P, -0.25, "idle", "smile"),
        },
        "fx": kitchen_fx(a, b),
    }


def arrow_parts(fid, keys, direction, shaft_color, head_color):
    """One heat arrow: shaft + chevron head (two angled bars meeting at the
    tip) + tail fin. Reads as an arrow, not a diamond/bunting.
    keys = [(frame, [x, y, z]), ...] shaft-centre positions."""
    def shifted(dx, dy):
        return [{"frame": f, "position": [p[0] + dx, p[1] + dy, p[2]]}
                for f, p in keys]
    d = direction
    return [
        {"id": fid, "shape": "box", "size": [0.85, 0.24, 0.24], "color": shaft_color,
         "emissive": shaft_color, "emissiveIntensity": 1.0, "rotation": [0, 0, 0],
         "keyframes": shifted(0, 0)},
        {"id": f"{fid}-headU", "shape": "box", "size": [0.66, 0.21, 0.21],
         "color": head_color, "emissive": head_color, "emissiveIntensity": 1.0,
         "rotation": [0, 0, -d * 0.72], "keyframes": shifted(d * 0.62, 0.20)},
        {"id": f"{fid}-headL", "shape": "box", "size": [0.66, 0.21, 0.21],
         "color": head_color, "emissive": head_color, "emissiveIntensity": 1.0,
         "rotation": [0, 0, d * 0.72], "keyframes": shifted(d * 0.62, -0.20)},
        {"id": f"{fid}-tail", "shape": "box", "size": [0.20, 0.58, 0.20],
         "color": "#FDE047", "emissive": "#FACC15", "emissiveIntensity": 0.9,
         "rotation": [0, 0, 0], "keyframes": shifted(-d * 0.48, 0)},
    ]


def heat_arrows(a, b):
    """Fast arrows stream hand -> spoon (rightward, above the arm); ONE pale
    arrow crawls friend's hand -> wood plank (leftward, barely moving)."""
    fx = []
    period = 54
    for i in range(3):
        keys = []
        t = a + i * (period // 3)
        while t < b:
            t2 = min(t + period, b)
            keys.append((t, [-2.80, 4.65, 1.9]))
            keys.append((t2, [-1.45, 4.65, 1.9]))
            if t2 < b:
                keys.append((t2 + 1, [-2.80, 4.65, 1.9]))
            t = t2 + 1
        fx += arrow_parts(f"heat{i}", keys, +1, "#F97316", "#DC2626")
    fx += arrow_parts("heat-slow",
                      [(a, [2.80, 4.65, 1.9]), (b, [2.42, 4.65, 1.9])],
                      -1, "#FDBA74", "#F97316")
    return fx


def classroom_scene(a, b, scene_id, B):
    """Mechanism: actors at the edges (x +-3.6, z 2.5 between desk rows),
    low spoon + wood planks centre, so medium/wide shots read the WHOLE
    board - nothing crosses the text, captions sit below it."""
    shots = cover(a, b, [
        lambda x, y: shot(x, y, [-2.6, 5.8, 12.0], [-2.6, 5.6, 10.8],
                          [-2.6, 4.4, 1.6], [-2.6, 4.4, 1.6], 44),
        lambda x, y: shot(x, y, [0, 7.8, 23.0], [0, 7.5, 21.8],
                          [0, 4.9, -1], [0, 4.9, -1], 50),
        lambda x, y: shot(x, y, [0, 8.6, 26.0], [0, 8.3, 24.8],
                          [0, 5.0, -1], [0, 5.0, -1], 54),
    ])
    hero = [kf(a, [-3.6, 0, 2.5], 0.55, "point", "shocked"),
            kf(b, [-3.6, 0, 2.5], 0.55, "point", "shocked")]
    friend = [kf(a, [3.6, 0, 2.5], -0.55, "point", "smile"),
              kf(b, [3.6, 0, 2.5], -0.55, "point", "smile")]
    fx = (spoon_fx(a, b, cx=-1.35, cy=3.15, z=1.2, r=0.82,
                   handle_end=[-0.55, 0.20], tag="class-spoon")
          + [box("wood-plank", a, b, [1.22, 2.2, 1.2], [0.62, 4.4, 0.9], "#B45309", rough=0.9),
             box("wood-plank2", a, b, [1.88, 2.2, 1.2], [0.62, 4.4, 0.9], "#92400E", rough=0.9)]
          + [box(f"plank-grain{i}", a, b, [1.55, 0.9 + i * 0.85, 1.68],
                 [1.15, 0.10, 0.06], "#D97706") for i in range(4)]
          + heat_arrows(a, b))
    return {
        "id": scene_id, "location": "classroom",
        "boardText": ["SAME TEMPERATURE", "METAL = HEAT HIGHWAY",
                      "WOOD = DIRT ROAD", "FAST HEAT LOSS = COLD"],
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "characters": {"hero": hero, "friend": friend},
        "fx": fx,
    }


def bench_fx(a, b, cx, tag, slat, dark, frosty):
    """Park bench, front view: 3 back slats, seat slats, armrests, legs."""
    fx = []
    for i, y in enumerate((3.78, 3.22, 2.66)):
        fx.append(box(f"{tag}-back{i}", a, b, [cx, y, -0.15], [3.3, 0.42, 0.28], slat, rough=0.4 if frosty else 0.9))
    for i, dz in enumerate((-0.35, 0.25, 0.85)):
        fx.append(box(f"{tag}-seat{i}", a, b, [cx, 1.68, dz], [3.3, 0.24, 0.52], slat, rough=0.4 if frosty else 0.9))
    for i, dx in enumerate((-1.5, 1.5)):
        fx.append(box(f"{tag}-post{i}", a, b, [cx + dx, 1.95, -0.15], [0.26, 3.9, 0.26], dark))
        fx.append(box(f"{tag}-legF{i}", a, b, [cx + dx, 0.8, 0.95], [0.26, 1.6, 0.26], dark))
        fx.append(box(f"{tag}-arm{i}", a, b, [cx + dx, 2.45, 0.4], [0.30, 0.20, 1.5], dark))
    if frosty:
        for i, dx in enumerate((-1.1, -0.2, 0.8)):
            fx.append(ball(f"{tag}-frost{i}", a, b, [cx + dx, 1.95, 0.35], 0.24,
                           "#E0F2FE", emissive="#BAE6FD"))
    else:
        for i, y in enumerate((3.78, 3.22, 2.66)):
            fx.append(box(f"{tag}-grain{i}", a, b, [cx, y, 0.02], [3.05, 0.09, 0.05], "#D97706"))
    return fx


def bench_scene(a, b):
    """b6b gets its benches: frosty metal bench (hero, shocked) vs wooden
    bench (friend, calm), house yard in snow."""
    shots = cover(a, b, [
        lambda x, y: shot(x, y, [-2.9, 5.6, 12.0], [-2.9, 5.4, 10.8],
                          [-2.9, 4.2, 0.3], [-2.9, 4.2, 0.3], 44),
        lambda x, y: shot(x, y, [0, 7.2, 24.0], [0, 6.9, 22.8],
                          [0, 4.1, 0], [0, 4.1, 0], 52),
    ])
    return {
        "id": "benches", "location": "house", "variant": "white", "skyColor": "#BFDBFE",
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "characters": {
            "hero": hold(a, b, [-4.2, 0, 0.4], 0.55, "point", "shocked"),
            "friend": hold(a, b, [4.2, 0, 0.4], -0.55, "point", "smile"),
        },
        "fx": [box("bench-snow", a, b, [0, 0.09, 0.8], [19, 0.18, 9], "#F1F5F9")]
              + bench_fx(a, b, -1.85, "metal-bench", "#CBD5E1", "#475569", True)
              + bench_fx(a, b, 1.85, "wood-bench", "#B45309", "#78350F", False),
    }


def car_scene(a, b, grab):
    """Frozen car door handle: compact SUV side profile, door + window +
    chrome handle on the door at hand height. Hero walks in, hand ON the
    handle, recoils exactly on 'Ouch!' (grab frame), lands whole."""
    fx = [
        box("snow-ground", a, b, [0.5, 0.09, 0.8], [20, 0.18, 9], "#F1F5F9"),
        box("car-body", a, b, [2.7, 2.6, -1.2], [5.2, 3.0, 2.9], "#2563EB", rough=0.35),
        box("car-cabin", a, b, [2.5, 5.0, -1.2], [3.6, 1.8, 2.7], "#1D4ED8", rough=0.35),
        box("car-window-door", a, b, [1.35, 5.0, 0.18], [1.7, 1.3, 0.10], "#BAE6FD", rough=0.15),
        box("car-window-rear", a, b, [3.35, 5.0, 0.18], [1.5, 1.3, 0.10], "#BAE6FD", rough=0.15),
        box("car-door", a, b, [1.35, 2.62, 0.28], [2.0, 2.75, 0.10], "#3B82F6", rough=0.4),
        box("car-door-seamL", a, b, [0.38, 2.62, 0.34], [0.10, 2.75, 0.06], "#172554"),
        box("car-door-seamR", a, b, [2.32, 2.62, 0.34], [0.10, 2.75, 0.06], "#172554"),
        box("car-doorline-top", a, b, [1.35, 4.02, 0.34], [2.05, 0.10, 0.06], "#172554"),
        box("car-handle-back", a, b, [1.65, 3.55, 0.40], [1.45, 0.46, 0.18], "#172554"),
        box("car-handle", a, b, [1.65, 3.55, 0.52], [1.30, 0.28, 0.30], "#E5E7EB",
            emissive="#9CA3AF", rough=0.2),
        box("car-handle-ice", a, b, [1.65, 3.32, 0.46], [1.40, 0.16, 0.22], "#BAE6FD",
            emissive="#7DD3FC", rough=0.15),
        box("car-headlight", a, b, [5.05, 3.35, 0.30], [0.45, 0.55, 0.12], "#FEF9C3",
            emissive="#FDE047"),
        box("car-taillight", a, b, [0.28, 3.35, 0.30], [0.35, 0.55, 0.12], "#EF4444",
            emissive="#DC2626"),
        box("car-bumper", a, b, [2.7, 1.25, 0.30], [5.3, 0.42, 0.14], "#1E3A8A"),
        box("car-snowroof", a, b, [2.5, 5.98, -1.2], [3.8, 0.30, 2.9], "#FFFFFF"),
        box("car-snowhood", a, b, [4.85, 4.22, -1.2], [1.0, 0.26, 2.8], "#FFFFFF"),
        ball("wheel-f", a, b, [4.35, 1.0, 0.30], 1.0, "#111827"),
        ball("wheel-r", a, b, [1.05, 1.0, 0.30], 1.0, "#111827"),
        ball("hub-f", a, b, [4.35, 1.0, 1.05], 0.45, "#D1D5DB"),
        ball("hub-r", a, b, [1.05, 1.0, 1.05], 0.45, "#D1D5DB"),
    ]
    for i, x in enumerate((1.15, 1.65, 2.15)):
        fx.append(ball(f"handle-frost{i}", a, b, [x, 3.78, 0.58], 0.15, "#FFFFFF",
                       emissive="#BAE6FD"))
    shots = cover(a, b, [
        lambda x, y: shot(x, y, [-0.7, 5.6, 15.5], [-0.7, 5.4, 14.3],
                          [-0.7, 4.2, 0.3], [-0.7, 4.2, 0.3], 46),
        lambda x, y: shot(x, y, [0.6, 6.8, 21.5], [0.6, 6.5, 20.3],
                          [0.6, 4.2, -0.3], [0.6, 4.2, -0.3], 52),
    ])
    walk_start = grab - 55          # 888: stride walk 2.15u in 24f (2.69 u/s)
    touch = grab - 31               # 912: hand lands on the handle
    hero = [
        kf(a, [-3.30, 0, 0.55], 0.9, "idle", "smile"),
        kf(walk_start, [-3.30, 0, 0.55], 1.35, "walk", "smile"),
        kf(touch, [-1.15, 0, 0.55], 0.55, "point", "smile"),
        kf(grab - 13, [-1.15, 0, 0.55], 0.55, "point", "shocked"),
        kf(grab, [-1.15, 0, 0.55], 0.55, "point", "panic"),   # 'Ouch!' - recoil starts
        kf(grab + 11, [-2.05, 1.12, 0.55], 0.3, "jump", "panic", rz=0.18),
        kf(grab + 23, [-2.85, 0, 0.55], 0.35, "idle", "panic", rz=0.08),
        kf(b, [-2.85, 0, 0.55], 0.5, "point", "shocked", rz=0),
    ]
    return {
        "id": "car_handle", "location": "house", "variant": "white", "skyColor": "#BFDBFE",
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "characters": {"hero": hero},
        "fx": fx,
    }


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b3"] - 1      # classroom mechanism b3-b6
    S_BENCH = B["b6b"] - 1
    S_CLASS2 = B["b7"] - 1
    S_CAR = B["b9"] - 1
    grab = B["b9"] + 94   # 'Ouch!' caption/voice starts f943
    S_RETURN = grab + 29  # recoil landed, back to the spoon for b10 tail/b11

    return [
        hook_scene(0, S2),
        classroom_scene(S2, S_BENCH, "mechanism", B),
        bench_scene(S_BENCH, S_CLASS2),
        classroom_scene(S_CLASS2, S_CAR, "mechanism2", B),
        car_scene(S_CAR, S_RETURN, grab),
        return_scene(S_RETURN, END, B["b11"] - 1),
    ]
