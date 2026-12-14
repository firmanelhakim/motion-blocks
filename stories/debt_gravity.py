"""HOW A $1 MILLION LOAN DROPPED THE MAYOR THROUGH HIS OWN STAGE
One Strange Rule batch A, script 1. Hook-first fiction; loop ending mirrors hook.
Lead: CasualMan as the mayor. Debt counters ride in chat bubbles; stage is
stacked plank boxes the mayor sinks through (y keyframes)."""
from shorts.scene import HALF, OFF, cover as _cover, face, hold, kf, shot  # noqa: F401

def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=2.0)


TITLE = "HOW A $1 MILLION LOAN DROPPED THE MAYOR THROUGH HIS OWN STAGE"

BEATS = [
    {"id": "b1", "text": "Your shoes crack the sidewalk before you even take a step.", "pause": 0.08},
    {"id": "b2", "text": "In this town, every dollar of debt adds real gravity to your body.", "pause": 0.08},
    {"id": "b3", "text": "And today, the mayor gives the biggest speech of his life.", "pause": 0.08},
    {"id": "b4", "text": "Zero-debt millionaires wear lead ankle weights just to stay grounded.", "pause": 0.08},
    {"id": "b5", "text": "One mortgage pins you flat to your couch.", "pause": 0.08},
    {"id": "b6", "text": "Student loans make every staircase feel like Everest.", "pause": 0.10},
    {"id": "b7", "text": "Everyone thought the mayor was untouchable, because he owed exactly nothing.", "pause": 0.10},
    {"id": "b8", "text": "But his rival secretly transferred a million-dollar loan into his name, mid-speech.", "pause": 0.10},
    {"id": "b9", "text": "The second it cleared, he weighed as much as a city bus,", "pause": 0.08},
    {"id": "b10", "text": "and dropped straight through the stage floor.", "pause": 0.12},
    {"id": "b11", "text": "Because where debt adds gravity, one loan hitting your account means...", "pause": 0.30},
]

MUSIC = {"file": "music/earth-stopped.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b9", "b10.end")]}
SFX = [("b1", "thud"), ("b3+0.5", "pop", {"f": 600}), ("b5", "thud"),
       ("b8+0.4", "riser", {"dur": 1.8}), ("b9", "impact"), ("b10", "thud"),
       ("b11+0.5", "twist")]

CAST = {
    "mayor": {"kit": "casualman"},
    "kid": {"extends": "kid_boy", "hair": {"style": "curly", "color": "black"},
            "top": {"style": "tshirt", "color": "yellow", "secondary": "red"}, "scale": 0.8},
    "rich": {"extends": "dad", "hair": {"style": "slickBack", "color": "gray"},
             "top": {"style": "suit", "color": "charcoal", "secondary": "gold"}},
    "rival": {"extends": "bully", "hair": {"style": "spikyAnime", "color": "purple"},
              "top": {"style": "jacket", "color": "darkRed", "secondary": "black"}},
    "fan1": {"extends": "teen_girl", "hair": {"style": "ponytail", "color": "auburn"},
             "top": {"style": "hoodie", "color": "teal", "secondary": "white"}},
    "fan2": {"extends": "nerd", "hair": {"style": "sidePart", "color": "brown"},
             "top": {"style": "sweater", "color": "mustard", "secondary": "cream"}},
}


def box(fid, a, b, pos, size, color, pos2=None, opacity=None, rotation=None, kfs=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": kfs or [{"frame": a, "position": pos},
                              {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if rotation:
        d["rotation"] = rotation
    return d


def pavement_crack_fx(a, b, mx=-3.4, mz=0.5):
    """Light sidewalk slab (top at y=0) with joints + curb, and a jagged
    multi-segment crack star radiating from the mayor's shoes. The inner
    star is already visible at frame a; outer segments pop up in the first
    ~1.2 s so the crack visibly grows under his step."""
    import math
    fx = [box("sidewalk", a, b, [0, 0.06, 0.8], [19, 0.2, 7.5], "#E5E7EB"),
          box("curb", a, b, [0, 0.08, 4.75], [19, 0.4, 0.5], "#6B7280"),
          box("grass-strip", a, b, [0, 0.08, -3.7], [19, 0.16, 1.7], "#4ADE80")]
    for i, x in enumerate([-6.5, -2.2, 2.2, 6.5]):
        fx.append(box(f"joint{i}", a, b, [x, 0.18, 0.8], [0.16, 0.05, 7.5], "#9CA3AF"))
    fx.append(box("joint-h", a, b, [0, 0.18, 2.9], [19, 0.05, 0.16], "#9CA3AF"))
    # (angle_deg, radial_distance, length, width, yaw_jitter, lateral_offset)
    segs = []
    for ang in (5, 55, 95, 150, 185, 235, 275, 325):
        segs.append((ang, 0.95, 1.9, 0.46, 0.06, 0.0))          # inner, up at a
        segs.append((ang + 9, 2.35, 1.7, 0.34, -0.14, 0.18))    # mid, grows
        segs.append((ang - 7, 3.65, 1.55, 0.24, 0.18, -0.15))   # outer, grows
    # a few short branch cracks off the main arms
    segs += [(30, 2.8, 1.2, 0.22, 0.7, 0.5), (120, 2.9, 1.2, 0.22, -0.7, 0.45),
             (210, 2.8, 1.2, 0.22, 0.65, -0.5), (300, 2.9, 1.2, 0.22, -0.65, -0.45)]
    for i, (ang, dist, length, width, jit, lat) in enumerate(segs):
        rad = math.radians(ang)
        cx = mx + dist * math.cos(rad) - lat * math.sin(rad)
        cz = mz + dist * math.sin(rad) + lat * math.cos(rad)
        if i % 3 == 0 and i < 24:
            kfs = [{"frame": a, "position": [cx, 0.22, cz]},
                   {"frame": b, "position": [cx, 0.22, cz]}]
        else:
            rise = a + 8 + (i % 12) * 3
            kfs = [{"frame": a, "position": [cx, -0.45, cz]},
                   {"frame": rise, "position": [cx, -0.45, cz]},
                   {"frame": rise + 4, "position": [cx, 0.22, cz]},
                   {"frame": b, "position": [cx, 0.22, cz]}]
        fx.append(box(f"crack{i}", a, b, [cx, 0.22, cz], [length, 0.12, width],
                      "#111827", rotation=[0, -rad + jit, 0], kfs=kfs))
    # dark depression right under the shoes
    fx.append(box("crack-core", a, b, [mx, 0.2, mz], [3.1, 0.1, 2.6], "#1F2937",
                  rotation=[0, 0.4, 0]))
    return fx


def cam(a, b, cx=0, dist=19, ty=3.4, static=False):
    if static:
        return shot(a, b, [cx, 6.2, dist + 8], [cx, 6.2, dist + 8],
                    [cx, ty, 0], [cx, ty, 0], 54)
    return shot(a, b, [cx, 6.2, dist + 9], [cx, 5.9, dist + 7.5], [cx, ty, 0], [cx, ty, 0], 54)


def hook_scene(sid, start, end, mayor_bubble):
    """Hook staging, reused verbatim for the loop: static camera, mayor
    sunk on the cracked sidewalk, kid floating with a bob that returns to
    its start height, so the final frame matches frame 0."""
    mid = (start + end) // 2
    return {
        "id": sid, "location": "crossroads", "startFrame": start, "endFrame": end,
        "cameraShots": cover(start, end, [lambda a, b: cam(a, b, 0, 16, 2.9, static=True)]),
        "characters": {
            "mayor": [kf(start, [-3.4, 0.04, 0.5], 0.3, "idle", "panic", bubble=mayor_bubble),
                      kf(end, [-3.4, 0.04, 0.5], 0.3, "idle", "panic")],
            "kid": [kf(start, [3.4, 1.45, 0.5], -0.3, "jump", "laugh", bubble="$0"),
                    kf(mid, [3.4, 1.8, 0.5], -0.3, "jump", "laugh"),
                    kf(end, [3.4, 1.45, 0.5], -0.3, "jump", "laugh")],
        },
        "fx": pavement_crack_fx(start, end),
    }


def stage_fx(a, b, split=False):
    # plank platform top at y=1.2; split slides halves apart/down at payoff
    if not split:
        return [box("stage-l", a, b, [-2.6, 0.6, 0], [5.2, 1.2, 4.4], "#B45309"),
                box("stage-r", a, b, [2.6, 0.6, 0], [5.2, 1.2, 4.4], "#92400E")]
    mid = a + (b - a) // 3
    return [
        {"id": "stage-l", "shape": "box", "size": [5.2, 1.2, 4.4], "color": "#B45309",
         "keyframes": [{"frame": a, "position": [-2.6, 0.6, 0]},
                       {"frame": mid, "position": [-2.6, 0.6, 0]},
                       {"frame": b, "position": [-5.2, -0.4, 0]}]},
        {"id": "stage-r", "shape": "box", "size": [5.2, 1.2, 4.4], "color": "#92400E",
         "keyframes": [{"frame": a, "position": [2.6, 0.6, 0]},
                       {"frame": mid, "position": [2.6, 0.6, 0]},
                       {"frame": b, "position": [5.2, -0.4, 0]}]},
    ]


def scenes(T):
    B, END = T.B, T.END
    S2, S3 = B["b3"] - 1, B["b4"] - 1
    S4, S5 = B["b5"] - 1, B["b6"] - 1
    S6, S7 = B["b7"] - 1, B["b8"] - 1
    S8, S9 = B["b9"] - 1, B["b11"] - 1
    MAYOR_STAGE = [0, 1.2, 0]
    return [
        hook_scene("hook", 0, S2, "$900,000"),
        {   # STAKES: mayor on stage, $0, crowd
            "id": "speech", "location": "crossroads", "startFrame": S2, "endFrame": S3,
            "cameraShots": cover(S2, S3, [lambda a, b: cam(a, b, 0, 22, 3.8)]),
            "characters": {
                "mayor": [kf(S2, MAYOR_STAGE, 0, "wave", "smile", bubble="$0"),
                          kf(S3, MAYOR_STAGE, 0, "wave", "smile")],
                "fan1": hold(S2, S3, [-4.6, 0, 2.5], 0.4, "celebrate", "laugh"),
                "fan2": hold(S2, S3, [4.6, 0, 2.5], -0.4, "celebrate", "smile"),
            },
            "fx": stage_fx(S2, S3),
        },
        {   # millionaire floats, ankle weights (dark boxes at feet)
            "id": "rich", "location": "house", "variant": "white", "startFrame": S3, "endFrame": S4,
            "cameraShots": cover(S3, S4, [lambda a, b: cam(a, b, 0, 18, 3.8)]),
            "characters": {
                "rich": [kf(S3, [-2.5, 1.0, 0.5], 0.3, "jump", "panic", bubble="$0"),
                         kf(S4, [-2.5, 0.35, 0.5], 0.3, "idle", "deadpan")],
                "kid": hold(S3, S4, [3.5, 1.2, 0.5], -0.3, "point", "laugh"),
            },
            "fx": [box("weight-l", S3, S4, [-3.1, 0.55, 0.5], [0.8, 0.7, 0.8], "#111827",
                       pos2=[-3.1, 0.2, 0.5]),
                   box("weight-r", S3, S4, [-1.9, 0.55, 0.5], [0.8, 0.7, 0.8], "#111827",
                       pos2=[-1.9, 0.2, 0.5])],
        },
        {   # mortgage pins him FLAT into the couch: clear of the coffee
            # table (x=-3.4), he sinks ~1.3 studs into the cushions over
            # the beat, leaning back, cushion slabs compressing beside him
            "id": "couch", "location": "living_room", "variant": "blue", "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, -0.8, 14, 2.9)]),
            "characters": {
                "rich": [kf(S4, [-3.4, 1.55, -4.4], 0, "sit", "panic", bubble="$400,000"),
                         kf(S4 + 18, [-3.4, 1.45, -4.5], 0, "sit", "panic"),
                         kf(S5 - 16, [-3.4, 0.45, -4.8], 0, "sit", "panic", rx=-0.3, rz=0.12),
                         # flattened: arms splayed up/out, body sunk into cushions
                         kf(S5 - 15, [-3.4, -1.05, -4.8], 0, "celebrate", "panic", rx=-0.32, rz=0.12),
                         kf(S5, [-3.4, -1.1, -4.8], 0, "celebrate", "panic", rx=-0.34, rz=0.13)],
                "kid": hold(S4, S5, [2.9, 0, 0.6], -0.4, "point", "shocked"),
            },
            "fx": [
                # seat cushion under him: starts proud, ends squashed down/out
                box("cushion-l", S4, S5, [-4.55, 1.95, -4.9], [1.5, 0.55, 2.6], "#2563EB",
                    kfs=[{"frame": S4, "position": [-4.55, 1.95, -4.9]},
                         {"frame": S4 + 18, "position": [-4.55, 1.95, -4.9]},
                         {"frame": S5, "position": [-4.85, 1.25, -4.9]}]),
                box("cushion-r", S4, S5, [-2.25, 1.95, -4.9], [1.5, 0.55, 2.6], "#2563EB",
                    kfs=[{"frame": S4, "position": [-2.25, 1.95, -4.9]},
                         {"frame": S4 + 18, "position": [-2.25, 1.95, -4.9]},
                         {"frame": S5, "position": [-1.95, 1.25, -4.9]}]),
                # dark depression that opens under his hips as he sinks
                box("cushion-dip", S4, S5, [-3.4, 0.6, -4.9], [2.6, 0.5, 2.7], "#172554",
                    kfs=[{"frame": S4, "position": [-3.4, 0.6, -4.9]},
                         {"frame": S4 + 18, "position": [-3.4, 0.6, -4.9]},
                         {"frame": S5, "position": [-3.4, 1.35, -4.9]}]),
                # downward pressure chevrons above him, dropping as he flattens
                box("press1", S4, S5, [-4.3, 6.6, -4.6], [1.15, 0.32, 0.32], "#DC2626",
                    rotation=[0, 0, -0.65],
                    kfs=[{"frame": S4, "position": [-4.3, 7.4, -4.6]},
                         {"frame": S5, "position": [-4.3, 5.6, -4.6]}]),
                box("press2", S4, S5, [-2.5, 6.6, -4.6], [1.15, 0.32, 0.32], "#DC2626",
                    rotation=[0, 0, 0.65],
                    kfs=[{"frame": S4, "position": [-2.5, 7.4, -4.6]},
                         {"frame": S5, "position": [-2.5, 5.6, -4.6]}]),
            ],
        },
        {   # student loans: crawling up school steps area
            "id": "stairs", "location": "school_exterior", "startFrame": S5, "endFrame": S6,
            "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, 0, 19, 3.2)]),
            "characters": {
                "fan2": [kf(S5, [-4, 0, 2.0], HALF, "walk", "panic", bubble="$80,000"),
                         kf(S6, [-0.5, 1.35, 2.0], HALF, "walk", "panic")],
                "fan1": hold(S5, S6, [4.5, 0, 0.5], -0.4, "wave", "smile"),
            },
            "fx": [box("step1", S5, S6, [-3.6, 0.18, 2.0], [1.4, 0.36, 2.2], "#9CA3AF"),
                   box("step2", S5, S6, [-2.4, 0.45, 2.0], [1.4, 0.9, 2.2], "#6B7280"),
                   box("step3", S5, S6, [-1.2, 0.72, 2.0], [1.4, 1.44, 2.2], "#9CA3AF"),
                   box("step4", S5, S6, [0.0, 0.99, 2.0], [1.4, 1.98, 2.2], "#6B7280")],
        },
        {   # untouchable mayor, rival lurking with phone
            "id": "untouchable", "location": "crossroads", "startFrame": S6, "endFrame": S7,
            "cameraShots": cover(S6, S7, [lambda a, b: cam(a, b, 0, 22, 3.8)]),
            "characters": {
                "mayor": [kf(S6, MAYOR_STAGE, 0, "celebrate", "cool", bubble="$0"),
                          kf(S7, MAYOR_STAGE, 0, "celebrate", "cool")],
                "rival": hold(S6, S7, [4.6, 0, 2.5], -0.5, "point", "angry"),
                "fan1": hold(S6, S7, [-4.6, 0, 2.5], 0.4, "celebrate", "laugh"),
            },
            "fx": stage_fx(S6, S7),
        },
        {   # TWIST: rival taps phone, counter flips
            "id": "transfer", "location": "crossroads", "startFrame": S7, "endFrame": S8,
            "cameraShots": cover(S7, S8, [lambda a, b: cam(a, b, 0.5, 21, 3.8)]),
            "characters": {
                "mayor": [kf(S7, MAYOR_STAGE, 0, "wave", "smile", bubble="$0"),
                          kf(B["b8"] + 45, MAYOR_STAGE, 0, "idle", "shocked", bubble="-$1,000,000"),
                          kf(S8, MAYOR_STAGE, 0, "idle", "panic")],
                "rival": [kf(S7, [4.6, 0, 2.5], -0.5, "point", "cool", bubble="Approve?"),
                          kf(B["b8"] + 45, [4.6, 0, 2.5], -0.5, "celebrate", "laugh"),
                          kf(S8, [4.6, 0, 2.5], -0.5, "celebrate", "laugh")],
                "fan1": hold(S7, S8, [-4.6, 0, 2.5], 0.4, "idle", "shocked"),
            },
            "fx": stage_fx(S7, S8),
        },
        {   # PAYOFF: stage splits, mayor drops through
            "id": "drop", "location": "crossroads", "startFrame": S8, "endFrame": S9,
            "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, 0, 22, 3.4)]),
            "characters": {
                "mayor": [kf(S8, MAYOR_STAGE, 0, "idle", "panic", bubble="-$1,000,000"),
                          kf(B["b10"], [0, 0.2, 0], 0, "jump", "panic"),
                          kf(S9, [0, -4.5, 0], 0, "jump", "panic")],
                "rival": hold(S8, S9, [4.6, 0, 2.5], -0.5, "celebrate", "laugh"),
                "fan1": hold(S8, S9, [-4.6, 0, 2.5], 0.4, "jump", "shocked"),
            },
            "fx": stage_fx(S8, S9, split=True),
        },
        hook_scene("loop", S9, END, "-$1,000,000"),
    ]
