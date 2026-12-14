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


def box(fid, a, b, pos, size, color, pos2=None, opacity=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": [{"frame": a, "position": pos},
                       {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    return d


def cam(a, b, cx=0, dist=19, ty=3.4):
    return shot(a, b, [cx, 6.2, dist + 9], [cx, 5.9, dist + 7.5], [cx, ty, 0], [cx, ty, 0], 54)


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
        {   # HOOK: heavy mayor cracks sidewalk, debt-free kid floats
            "id": "hook", "location": "crossroads", "startFrame": 0, "endFrame": S2,
            "cameraShots": cover(0, S2, [lambda a, b: cam(a, b, -0.5, 18)]),
            "characters": {
                "mayor": [kf(0, [-4, -0.15, 0.5], 0.3, "idle", "panic", bubble="$900,000"),
                          kf(S2, [-4, -0.3, 0.5], 0.3, "idle", "panic")],
                "kid": [kf(0, [3.5, 1.3, 0.5], -0.3, "jump", "laugh", bubble="$0"),
                        kf(S2, [3.5, 1.7, 0.5], -0.3, "jump", "laugh")],
            },
            "fx": [box("crack1", 0, S2, [-4, 0.08, 0.5], [4.4, 0.14, 0.65], "#000000"),
                   box("crack2", 0, S2, [-4, 0.08, 0.5], [0.65, 0.14, 3.8], "#000000"),
                   box("crack3", 0, S2, [-2.6, 0.08, 1.6], [2.2, 0.14, 0.5], "#000000"),
                   box("crack4", 0, S2, [-5.4, 0.08, -0.6], [2.2, 0.14, 0.5], "#000000")],
        },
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
        {   # mortgage pins him to couch (sitting low, sunk)
            "id": "couch", "location": "living_room", "variant": "blue", "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, -1, 17, 3.0)]),
            "characters": {
                "rich": [kf(S4, [-2.5, 0.95, -2.3], 0, "sit", "panic", bubble="$400,000"),
                         kf(S5, [-2.5, 0.75, -2.3], 0, "sit", "panic")],
                "kid": hold(S4, S5, [3.5, 0, 1.0], -0.4, "point", "shocked"),
            },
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
        {   # LOOP: mirror hook framing
            "id": "loop", "location": "crossroads", "startFrame": S9, "endFrame": END,
            "cameraShots": cover(S9, END, [lambda a, b: cam(a, b, -0.5, 18)]),
            "characters": {
                "mayor": [kf(S9, [-4, -0.15, 0.5], 0.3, "idle", "panic", bubble="-$1,000,000"),
                          kf(END, [-4, -0.3, 0.5], 0.3, "idle", "panic")],
                "kid": [kf(S9, [3.5, 1.3, 0.5], -0.3, "jump", "laugh", bubble="$0"),
                        kf(END, [3.5, 1.7, 0.5], -0.3, "jump", "laugh")],
            },
            "fx": [box("crack1", S9, END, [-4, 0.08, 0.5], [4.4, 0.14, 0.65], "#000000"),
                   box("crack2", S9, END, [-4, 0.08, 0.5], [0.65, 0.14, 3.8], "#000000"),
                   box("crack3", S9, END, [-2.6, 0.08, 1.6], [2.2, 0.14, 0.5], "#000000"),
                   box("crack4", S9, END, [-5.4, 0.08, -0.6], [2.2, 0.14, 0.5], "#000000")],
        },
    ]
