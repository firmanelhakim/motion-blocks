"""HOW DO CATS ALWAYS LAND ON THEIR FEET? — Science seven,
Sun 3 Jan 2027, CONTROL camera arm, STILLS GATE (twist readability).

Brief: ~/workspace/science-seven/BRIEFS.md section 2. Frame 1 is the
payoff image: BlockyCat (scale 1.4) HUGE and upside down midair in side
profile (rotationY=HALF, rotationZ=pi), legs pointing at the sky, cream
belly up, cushion below, girl shocked/pointing with the hook bubble.
The twist is a true roll about the cat's long axis: rz pi -> pi/2
(spine to camera, head rolled sideways) -> 0 (legs down), shown three times: hook fall,
slow-mo replay with opposing front/back rings, fast touchdown.
Ending loops to the opening framing/pose.

Cat geometry: origin at the feet, body centre ~1.3 studs up local Y
(x1.4 scale = 1.82). cat_kf() takes the desired visual CENTRE and roll
angle theta (pi upside down, pi/2 spine to camera with
head rolled sideways, 0 legs down) and compensates the origin: after Rz(theta) then Ry(HALF)
the centre offset is (0, 1.82cos, 1.82sin), so position =
centre - offset. Without this the cat would swing on a 1.82-stud arm
around its feet instead of rolling in place.
"""
import math

from shorts.scene import HALF, OFF, close_up, cover, face, hold, kf, medium, shot, wide  # noqa: F401

TITLE = "HOW DO CATS ALWAYS LAND ON THEIR FEET?"

BEATS = [
    {"id": "b1", "text": "How do cats always land on their feet?", "pause": 0.10},
    {"id": "b2", "text": "A cat falls upside down, and physics flips it over midair.", "pause": 0.10},
    {"id": "b3", "text": "No pushing off anything. No wings. Just one twist.", "pause": 0.10},
    {"id": "b4", "text": "First, the cat bends in the middle, like a furry hinge.", "pause": 0.10},
    {"id": "b5", "text": "The front half twists one way. The back half twists the other.", "pause": 0.10},
    {"id": "b5b", "text": "No spin is created or lost. The twist just trades it around.", "pause": 0.10},
    {"id": "b6", "text": "Tucked legs spin fast. Stretched legs spin slow. That is the secret.", "pause": 0.10},
    {"id": "b7", "text": "Scientists call it conservation of angular momentum.", "pause": 0.10},
    {"id": "b8", "text": "Cats just call it Tuesday.", "pause": 0.10},
    {"id": "b9", "text": "In under a second: belly down, legs ready, tail steering.", "pause": 0.10},
    {"id": "b9b", "text": "Even kittens learn this trick before they are two months old.", "pause": 0.10},
    {"id": "b10", "text": "Touchdown. Four feet, zero panic, total attitude.", "pause": 0.10},
    {"id": "b11", "text": "So the cat never broke gravity. It out-twisted it, which is why...", "pause": 0.30},
]

MUSIC = {"file": "music/moon-tide.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b9", "b10.end")]}
SFX = [
    ("b1", "whoosh"),
    ("b2+0.9", "swish"),
    ("b2.end-0.15", "pop", {"f": 500}),
    ("b3+1.2", "sparkle"),
    ("b4+0.6", "swish"),
    ("b5+0.4", "swish"),
    ("b6+0.3", "pop", {"f": 700}),
    ("b7+0.4", "sparkle"),
    ("b8+0.5", "pop", {"f": 900}),
    ("b9", "riser", {"dur": 1.2}),
    ("b10", "thud", {"vol": 0.6}),
    ("b11+1.2", "twist"),
]

CAST = {
    "cat": {"kit": "cat", "scale": 1.4},
    "girl": {"extends": "kid_girl",
             "hair": {"style": "ponytail", "color": "darkBrown"},
             "top": {"style": "hoodie", "color": "mustard", "secondary": "white"},
             "bottom": {"style": "jeans", "color": "denim"},
             "shoes": {"color": "white", "sole": "white"},
             "accessories": ["bow"]},
}

# Stage: cat foreground centre-left, girl back-right. Centre distance
# sqrt(3.7^2 + 5.8^2) = 6.9 studs (min for 1.4 + 1.0 scale is 5.4), and
# the cat's origin z only moves toward the girl by <0.4 during the roll.
CAT_C = [-1.1, 6.5, 2.2]     # visual centre, frame 1
GIRL_P = [2.45, 0, -3.8]
GIRL_R = [4.4, 0, 1.2]  # replay yard: in front of the porch, never in the wall
CUSHION_TOP = 0.7
LAND_CY = CUSHION_TOP + 1.82  # centre height with feet on the cushion


def cat_kf(frame, centre, theta, bubble=None):
    """Cat keyframe by visual centre + roll angle (pi = upside down,
    pi/2 = spine to camera, 0 = legs down). Side profile facing +X."""
    cx, cy, cz = centre
    pos = [cx, cy - 1.82 * math.cos(theta), cz - 1.82 * math.sin(theta)]
    return kf(frame, pos, HALF, "idle", "smile", rz=theta, bubble=bubble)


def box(fid, a, b, pos, size, color, pos2=None, opacity=None, emissive=None, rotation=None):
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
    return d


def cushion_fx(a, b):
    """Big pink landing cushion with a white target ring under the cat."""
    return [
        box("cushion", a, b, [-1.1, 0.35, 2.2], [5.4, 0.7, 3.6], "#E11D63"),
        box("cushion-stripe", a, b, [-1.1, 0.72, 3.85], [5.5, 0.1, 0.5], "#FDE68A"),
        {"id": "target-ring", "shape": "ring", "radius": 1.65, "tube": 0.13,
         "color": "#FFFFFF", "rotation": [math.pi / 2, 0, 0],
         "keyframes": [{"frame": a, "position": [-1.1, 0.78, 2.2]},
                       {"frame": b, "position": [-1.1, 0.78, 2.2]}]},
    ]


def twist_rings(a, b, path):
    """Opposing twist arrows for the slow-mo replay: a teal arc around
    the front half and an orange arc around the back half, on opposite
    sides (opposite twist directions), with diamond arrowheads. `path`
    is [(frame, centre_y, centre_z), ...] following the cat centre;
    radius 2.35 clears legs/ears/tail (max reach ~1.85 from centre)."""
    fx = []
    for tag, dx, color, phase in (("front", 1.15, "#14B8A6", 0.5),
                                  ("back", -1.25, "#F97316", 0.5 + math.pi)):
        fx.append({"id": f"ring-{tag}", "shape": "ring", "radius": 2.35,
                   "tube": 0.17, "arc": math.pi * 1.25, "color": color,
                   "emissive": color, "emissiveIntensity": 0.55,
                   "rotation": [0, math.pi / 2, phase],
                   "keyframes": [{"frame": fr,
                                  "position": [CAT_C[0] + dx, cy, cz]}
                                 for fr, cy, cz in path]})
        # Arrowhead diamond at the arc's leading end. Arc point at angle
        # phi in the ring plane maps to world (y, z) = centre +
        # r*(sin phi, -cos phi) after Ry(HALF); tangent direction there
        # is (cos phi, sin phi) in (y, z).
        phi = phase + math.pi * 1.25
        hy, hz = 2.35 * math.sin(phi), -2.35 * math.cos(phi)
        ang = math.atan2(math.sin(phi), math.cos(phi))
        fx.append({"id": f"arrow-{tag}", "shape": "box",
                   "size": [0.34, 0.95, 0.34], "color": color,
                   "emissive": color, "emissiveIntensity": 0.7,
                   "rotation": [ang, 0, 0],
                   "keyframes": [{"frame": fr,
                                  "position": [CAT_C[0] + dx, cy + hy, cz + hz]}
                                 for fr, cy, cz in path]})
    return fx


def hook_cam(a, b):
    """CONTROL opener: medium on the upside-down cat (dist 10), cushion
    and shocked girl both in frame, cat ~35% of frame height, ~90% of width."""
    return medium(a, b, [-0.9, 0, 2.2], dist=11.5, height=6.0)


def scenes(T):
    B, END = T.B, T.END
    S_REPLAY = B["b3"] - 1
    S_CLASS = B["b7"] - 1
    S_TOUCH = B["b9"] - 1
    S_LOOP = B["b11"] - 1

    # Slow-mo replay centre path (shared by cat keyframes and rings).
    replay_path = [
        (S_REPLAY, 6.8, 2.2),
        (B["b4"], 6.55, 2.2),
        (B["b5"], 6.15, 2.2),
        ((B["b5"] + B["b6"]) // 2, 5.75, 2.2),
        (B["b6"], 5.3, 2.2),
        (S_CLASS, 4.7, 2.2),
    ]

    return [
        {   # HOOK: upside-down cat falls, rolls pi -> pi/2 -> 0, lands on
            # the cushion, small bounce, settles. Twist runs across b2.
            "id": "hook", "location": "street",
            "startFrame": 0, "endFrame": S_REPLAY,
            "cameraShots": cover(0, S_REPLAY, [
                lambda a, b: hook_cam(a, b),
                lambda a, b: medium(a, b, [-0.2, 0, 0.6], dist=13, height=5.8),
            ], target_sec=2.5),
            "characters": {
                "cat": [
                    cat_kf(0, [-1.1, 6.5, 2.2], math.pi),
                    cat_kf(20, [-1.1, 6.15, 2.2], math.pi),
                    cat_kf(48, [-1.1, 5.55, 2.2], 2.35),
                    cat_kf(76, [-1.1, 4.85, 2.2], math.pi / 2),
                    cat_kf(104, [-1.1, 4.0, 2.2], 0.79),
                    cat_kf(128, [-1.1, LAND_CY, 2.2], 0),
                    cat_kf(142, [-1.1, LAND_CY + 0.28, 2.2], 0),
                    cat_kf(156, [-1.1, LAND_CY, 2.2], 0),
                    cat_kf(S_REPLAY, [-1.1, LAND_CY, 2.2], 0),
                ],
                "girl": [
                    kf(0, GIRL_P, -0.5, "point", "shocked", bubble="UPSIDE DOWN?!"),
                    kf(76, GIRL_P, -0.5, "point", "shocked"),
                    kf(132, GIRL_P, -0.5, "celebrate", "laugh"),
                    kf(S_REPLAY, GIRL_P, -0.5, "celebrate", "laugh"),
                ],
            },
            "fx": cushion_fx(0, S_REPLAY),
        },
        {   # SLOW-MO REPLAY (house yard): same roll, bigger and slower,
            # opposing front/back twist rings. One shot per beat so the
            # twist beats (b5/b6) stay on the cat.
            "id": "replay", "location": "house", "variant": "yellow",
            "startFrame": S_REPLAY, "endFrame": S_CLASS,
            "cameraShots": (
                cover(S_REPLAY, B["b4"] - 1, [
                    lambda a, b: medium(a, b, [-0.9, 0, 2.2], dist=12, height=6.6),
                ], target_sec=2.5)
                + cover(B["b4"] - 1, B["b6"] - 1, [
                    lambda a, b: medium(a, b, [-0.9, 0, 2.2], dist=12, height=6.4),
                ], target_sec=2.5)
                + cover(B["b6"] - 1, S_CLASS, [
                    lambda a, b: medium(a, b, [0.2, 0, 1.0], dist=11.5, height=6.0),
                    lambda a, b: close_up(a, b, GIRL_R),
                ], target_sec=2.5)
            ),
            "characters": {
                "cat": [
                    cat_kf(S_REPLAY, [-1.1, 6.8, 2.2], math.pi),
                    cat_kf(B["b4"], [-1.1, 6.55, 2.2], math.pi),
                    cat_kf(B["b5"], [-1.1, 6.15, 2.2], 2.2),
                    cat_kf((B["b5"] + B["b6"]) // 2, [-1.1, 5.75, 2.2], math.pi / 2),
                    cat_kf(B["b6"], [-1.1, 5.3, 2.2], 0.7),
                    cat_kf(S_CLASS, [-1.1, 4.7, 2.2], 0),
                ],
                "girl": [
                    kf(S_REPLAY, GIRL_R, -0.5, "point", "shocked"),
                    kf(B["b6"], GIRL_R, -0.5, "point", "smile"),
                    kf(S_CLASS, GIRL_R, -0.5, "celebrate", "laugh"),
                ],
            },
            "fx": cushion_fx(S_REPLAY, S_CLASS)
                  + twist_rings(S_REPLAY, S_CLASS, replay_path),
        },
        {   # CLASSROOM: the science name on the board; cat deadpan
            # close-up for the Tuesday punchline (dist ~9.5, caption clear
            # of the ears).
            "id": "classroom", "location": "classroom",
            "boardText": ["FRONT TWISTS LEFT", "BACK TWISTS RIGHT",
                          "TUCK = FAST SPIN"],
            "startFrame": S_CLASS, "endFrame": S_TOUCH,
            "cameraShots": (
                cover(S_CLASS, B["b8"] - 1, [
                    lambda a, b: wide(a, b, [0, 0, 0.5], dist=17),
                    lambda a, b: close_up(a, b, [2.8, 0, 0.5]),
                ], target_sec=2.5)
                + cover(B["b8"] - 1, S_TOUCH, [
                    lambda a, b: shot(a, b, [-2.8, 3.6, 10.4], [-2.8, 3.4, 9.2],
                                      [-2.8, 2.4, 0.5], [-2.8, 2.4, 0.5], 44),
                ], target_sec=2.5)
            ),
            "characters": {
                # Cat aisle-left, girl aisle-right: 5.6 apart.
                "cat": [kf(S_CLASS, [-2.8, 0, 0.5], 0.25, "idle", "smile"),
                        kf(B["b8"], [-2.8, 0, 0.5], 0.25, "idle", "deadpan",
                           bubble="Tuesday."),
                        kf(S_TOUCH, [-2.8, 0, 0.5], 0.25, "idle", "deadpan")],
                "girl": [kf(S_CLASS, [2.8, 0, 0.5], -0.4, "point", "smile"),
                         kf(B["b8"], [2.8, 0, 0.5], -0.4, "celebrate", "laugh"),
                         kf(S_TOUCH, [2.8, 0, 0.5], -0.4, "celebrate", "laugh")],
            },
        },
        {   # TOUCHDOWN: fast final fall, belly down, four feet on the
            # cushion target, girl celebrates.
            "id": "touchdown", "location": "street",
            "startFrame": S_TOUCH, "endFrame": S_LOOP,
            "cameraShots": (
                cover(S_TOUCH, B["b10"] - 1, [
                    lambda a, b: medium(a, b, [-0.9, 0, 2.2], dist=11.5, height=6.0),
                ], target_sec=2.5)
                + cover(B["b10"] - 1, S_LOOP, [
                    lambda a, b: medium(a, b, [-0.2, 0, 0.6], dist=13, height=5.8),
                    lambda a, b: close_up(a, b, GIRL_P),
                ], target_sec=2.5)
            ),
            "characters": {
                "cat": [
                    cat_kf(S_TOUCH, [-1.1, 5.9, 2.2], 0.95),
                    cat_kf(S_TOUCH + 16, [-1.1, 5.0, 2.2], 0.45),
                    cat_kf(S_TOUCH + 30, [-1.1, 3.8, 2.2], 0.12),
                    cat_kf(B["b10"], [-1.1, LAND_CY, 2.2], 0),
                    cat_kf(B["b10"] + 12, [-1.1, LAND_CY + 0.3, 2.2], 0),
                    cat_kf(B["b10"] + 24, [-1.1, LAND_CY, 2.2], 0),
                    cat_kf(S_LOOP, [-1.1, LAND_CY, 2.2], 0),
                ],
                "girl": [
                    kf(S_TOUCH, GIRL_P, -0.5, "point", "shocked"),
                    kf(B["b10"], GIRL_P, -0.5, "celebrate", "laugh"),
                    kf(S_LOOP, GIRL_P, -0.5, "celebrate", "laugh"),
                ],
            },
            "fx": cushion_fx(S_TOUCH, S_LOOP),
        },
        {   # LOOP: opening framing/pose again — cat upside down falling
            # into the exact frame-1 position, girl shocked, hook bubble.
            "id": "loop", "location": "street",
            "startFrame": S_LOOP, "endFrame": END,
            "cameraShots": cover(S_LOOP, END, [
                lambda a, b: hook_cam(a, b),
            ], target_sec=2.5),
            "characters": {
                "cat": [
                    cat_kf(S_LOOP, [-1.1, 6.9, 2.2], math.pi),
                    cat_kf(END, [-1.1, 6.5, 2.2], math.pi),
                ],
                "girl": [
                    kf(S_LOOP, GIRL_P, -0.5, "point", "shocked",
                       bubble="UPSIDE DOWN?!"),
                    kf(END, GIRL_P, -0.5, "point", "shocked"),
                ],
            },
            "fx": cushion_fx(S_LOOP, END),
        },
    ]
