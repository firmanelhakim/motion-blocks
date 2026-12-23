"""HOW DO CATS ALWAYS LAND ON THEIR FEET? — Science seven,
Sun 3 Jan 2027, CONTROL camera arm, STILLS GATE (twist readability).

Brief: ~/workspace/science-seven/BRIEFS.md section 2. Frame 1 is the
payoff image: BlockyCat (scale 1.4) HUGE and upside down midair in side
profile (rotationY=HALF, rotationZ=pi), legs pointing at the sky, cream
belly up, cushion below, girl shocked/pointing with the hook bubble.
The twist is a true roll about the cat's long axis: rz pi -> pi/2
(spine to camera, head rolled sideways) -> 0 (legs down), shown three
times: hook fall, slow-mo replay with opposing front/back rings,
fast touchdown. Ending loops to the opening framing/pose.

FIX ROUND 2 (v2 review FAIL): kittens-line hover-walk deleted — cat
planted on cushion through b9b (face turned to camera), one fast
ballistic hop-twist plants exactly on b10 "Touchdown"; bend S-flex
stronger (yaw -0.60/+0.48, dip, compression) with hinge arc sliding
in at height (no cushion spawn), counter-orbit beads enlarged; hook
cat yawed 0.38 to camera so the upside-down face reads three-quarter;
cat_kf centre compensation generalised for yawed keys.

FIX ROUND 1 (independent review FAIL): girl stays present and whole in
every outdoor shot (back-right, wider mediums, no girl close-up, no
disembodied arm); cat head / bubble no longer occlude girl or cat face
(cat shifted left, girl right, bubble anchored high over the girl);
twist rings moved onto the torso halves (front dx +0.55, back dx -0.85,
clear of head dx +1.51 and tail base dx -1.6) with beads orbiting in
opposite directions; replay rolls continuously from frame 151 (no
near-static hang) and finishes upright on screen; mechanism matched to
narration as far as the engine allows (b4 hinge arc + yaw bend + centre
dip, b5/b5b opposite-orbiting ring beads, b6 walk-leg tuck with fast
roll vs idle-leg stretch with slow roll); touchdown plants within ~1 s
of b9, then a mini hop-twist through b9b lands again on b10
"Touchdown" — no hover.

Cat geometry: origin at the feet, body centre ~1.3 studs up local Y
(x1.4 scale = 1.82). cat_kf() takes the desired visual CENTRE and roll
angle theta (pi upside down, pi/2 spine to camera with head rolled
sideways, 0 legs down) and compensates the origin: after Rz(theta)
then Ry(HALF) the centre offset is (0, 1.82cos, 1.82sin), so position =
centre - offset. Without this the cat would swing on a 1.82-stud arm
around its feet instead of rolling in place. Head centre is at
centre_x + 1.51, tail base at centre_x - 1.6 (local z x1.4).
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

# Stage: cat foreground left-of-centre, girl back-right and WHOLE in
# frame in every outdoor shot. Centre distance at worst roll angle
# (theta=pi/2, cat origin z=0.38): dx 4.4, dz 3.48 -> 5.61 studs
# (min for 1.4 + 1.0 scale is 5.4). Cat head (x +0.81) and girl
# (x 3.45) are ~2.8 studs apart on screen — no head/face occlusion.
CAT_X = -0.85
CAT_C = [CAT_X, 6.5, 2.2]    # visual centre, frame 1
GIRL_P = [3.45, 0, -3.1]
GIRL_R = GIRL_P              # replay yard: same back-right spot
GIRL_RY = -0.65              # facing the cat / camera-left
BUBBLE_ANCHOR = [3.7, 5.9, -3.1]  # high over the girl, clear of cat face
CUSHION_TOP = 0.7
LAND_CY = CUSHION_TOP + 1.82  # centre height with feet on the cushion


def cat_kf(frame, centre, theta, bubble=None, anim="idle", ry=HALF):
    """Cat keyframe by visual centre + roll angle (pi = upside down,
    pi/2 = spine to camera, 0 = legs down). Side profile facing +X.
    `anim='walk'` swings the legs (tuck/paddle illusion); `ry` off HALF
    yaws the body (bend illusion on b4)."""
    cx, cy, cz = centre
    # Centre offset after Rz(theta) then Ry(ry) is
    # (-1.82 sin(theta) cos(ry), 1.82 cos(theta), 1.82 sin(theta) sin(ry));
    # at ry=HALF this reduces to the original (0, 1.82cos, 1.82sin), and
    # yawed keys (bend / face-to-camera) now keep the visual centre put
    # instead of swinging on the offset arm.
    pos = [cx + 1.82 * math.sin(theta) * math.cos(ry),
           cy - 1.82 * math.cos(theta),
           cz - 1.82 * math.sin(theta) * math.sin(ry)]
    return kf(frame, pos, ry, anim, "smile", rz=theta, bubble=bubble)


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
        box("cushion", a, b, [CAT_X, 0.35, 2.2], [5.4, 0.7, 3.6], "#E11D63"),
        box("cushion-stripe", a, b, [CAT_X, 0.72, 3.85], [5.5, 0.1, 0.5], "#FDE68A"),
        {"id": "target-ring", "shape": "ring", "radius": 1.65, "tube": 0.13,
         "color": "#FFFFFF", "rotation": [math.pi / 2, 0, 0],
         "keyframes": [{"frame": a, "position": [CAT_X, 0.78, 2.2]},
                       {"frame": b, "position": [CAT_X, 0.78, 2.2]}]},
    ]


def _interp(path, frame):
    """Linear interp of centre_y over [(frame, cy), ...]."""
    if frame <= path[0][0]:
        return path[0][1]
    for (f0, y0), (f1, y1) in zip(path, path[1:]):
        if f0 <= frame <= f1:
            return y0 + (y1 - y0) * (frame - f0) / max(1, f1 - f0)
    return path[-1][1]


def twist_rings(path, a, b):
    """Opposing twist arrows for the slow-mo replay: a teal arc around
    the FRONT torso half (dx +0.55, clear of the head at +1.51) and an
    orange arc around the BACK half (dx -0.85, clear of the tail base
    at -1.6), radius 2.12 (leg/ear reach ~1.9 from centre, so no
    interpenetration as the cat rolls inside them). Arc gaps sit on
    the far side (front gap upper-far, back gap lower-far) so the
    near arc of each hoop reads in front of the torso.
    Two emissive beads per ring ORBIT in opposite directions (front
    one way, back the other) so the opposing twist reads in motion;
    bead speed follows the narration (fast on 'tucked', slow on
    'stretched'). Arc point at angle phi maps to world (y, z) =
    centre + r*(sin phi, -cos phi)."""
    arc = math.pi * 1.15
    fx = []
    # (tag, dx, colour, gap-centre phi, orbit direction)
    for tag, dx, color, gap, direction in (
            ("front", 0.55, "#14B8A6", 0.7, +1),
            ("back", -0.85, "#F97316", -0.7, -1)):
        phase = gap - math.pi - arc / 2
        fx.append({"id": f"ring-{tag}", "shape": "ring", "radius": 2.12,
                   "tube": 0.18, "arc": arc, "color": color,
                   "emissive": color, "emissiveIntensity": 0.55,
                   "rotation": [0, math.pi / 2, phase],
                   "keyframes": [{"frame": fr,
                                  "position": [CAT_X + dx, cy, 2.2]}
                                 for fr, cy in path]})
        # Orbiting beads: angle integrated piecewise — base rate one
        # revolution / 100f, x2.2 during tucked (508-544), x0.35 during
        # stretched (545-586), x1.6 on the secret finish (587-610).
        def omega(f):
            if 508 <= f < 545:
                return 2.2
            if 545 <= f < 587:
                return 0.35
            if 587 <= f < 611:
                return 1.6
            return 1.0

        frames = list(range(a, b, 10)) + [b]
        angles, ang, prev = [], math.pi / 2, a
        for fr in frames:
            ang += direction * 2 * math.pi / 100 * sum(
                omega(f) for f in range(prev, fr))
            angles.append(ang)
            prev = fr
        for k in (0, 1):
            fx.append({"id": f"bead-{tag}-{k}", "shape": "box",
                       "size": [0.46, 0.46, 0.46], "color": color,
                       "emissive": color, "emissiveIntensity": 0.85,
                       "rotation": [0.6, 0.6, 0],
                       "keyframes": [
                           {"frame": fr,
                            "position": [CAT_X + dx,
                                         _interp(path, fr) + 2.24 * math.sin(ph + k * math.pi),
                                         2.2 - 2.24 * math.cos(ph + k * math.pi)]}
                           for fr, ph in zip(frames, angles)]})
    return fx


def hinge_arc(path, a, b, up0, up1, down0, down1):
    """Yellow bend arc drawn over the cat's middle for b4 ('bends in
    the middle, like a furry hinge'). FIX R2: it no longer rises out
    of the cushion (review f235 spawn glitch) — it waits off-frame
    left AT arc height and slides in horizontally over the cat
    (z +0.9 toward camera, no body contact), bobs gently with the
    bend, then slides back out the way it came."""
    y_in = _interp(path, up1) + 0.9
    keys = [{"frame": a, "position": [-12.0, y_in, 3.1]},
            {"frame": up0, "position": [-12.0, y_in, 3.1]},
            {"frame": up1, "position": [CAT_X - 0.1, y_in, 3.1]}]
    bob = 0.14
    for fr in range(up1 + 15, down0, 15):
        keys.append({"frame": fr,
                     "position": [CAT_X - 0.1,
                                  _interp(path, fr) + 0.9 + bob, 3.1]})
        bob = -bob
    keys.append({"frame": down0,
                 "position": [CAT_X - 0.1, _interp(path, down0) + 0.9, 3.1]})
    keys.append({"frame": down1,
                 "position": [-12.0, _interp(path, down0) + 0.9, 3.1]})
    keys.append({"frame": b,
                 "position": [-12.0, _interp(path, down0) + 0.9, 3.1]})
    return [{"id": "hinge-arc", "shape": "ring", "radius": 1.8,
             "tube": 0.17, "arc": math.pi, "color": "#FACC15",
             "emissive": "#FACC15", "emissiveIntensity": 0.85,
             "rotation": [0, 0, 0], "keyframes": keys}]


def hook_cam(a, b):
    """CONTROL opener: medium on the upside-down cat, cushion and
    shocked girl both whole in frame. No drift, so the loop scene
    reusing this shot lands on the exact frame-1 framing."""
    return medium(a, b, [0.25, 0, 0.7], dist=14, height=6.3,
                  drift=(0.0, 0.0, 0.0))


def stage_cam(a, b, dist=14, cx=0.25, height=6.3):
    """Medium two-shot: cat left, girl whole at back-right."""
    return medium(a, b, [cx, 0, 0.7], dist=dist, height=height)


def scenes(T):
    B, END = T.B, T.END
    S_REPLAY = B["b3"] - 1
    S_CLASS = B["b7"] - 1
    S_TOUCH = B["b9"] - 1
    S_LOOP = B["b11"] - 1

    # Slow-mo replay: (frame, centre_y, theta, anim, ry). Rolls
    # continuously from the first frame (no near-static hang), bend
    # yaw + centre dip on b4, tuck-fast / stretch-slow roll rates and
    # leg anims on b6, upright finish held on screen to the cut.
    # (frame, centre_y, theta, anim, ry, centre_x)
    replay_keys = [
        (S_REPLAY, 6.6, math.pi, "idle", HALF, CAT_X),
        (200, 6.45, 2.78, "idle", HALF, CAT_X),
        (B["b4"], 6.3, 2.48, "idle", HALF - 0.15, CAT_X),
        # FIX R2 bend, stronger: nose swings hard toward camera
        # (foreshortened/folded read), centre dips and compresses
        # toward the tail, then swings the other way — an S-flex
        # across the hinge line, not a gentle yaw wobble.
        (272, 5.82, 2.30, "idle", HALF - 0.60, CAT_X - 0.32),
        (298, 5.95, 2.14, "idle", HALF + 0.48, CAT_X - 0.18),
        (B["b5"] - 3, 6.1, 2.02, "idle", HALF + 0.30, CAT_X - 0.05),
        (360, 5.9, math.pi / 2, "idle", HALF, CAT_X),
        (B["b5b"] - 3, 5.65, 1.24, "idle", HALF, CAT_X),
        (455, 5.4, 0.96, "idle", HALF, CAT_X),
        (B["b6"] - 3, 5.2, 0.80, "idle", HALF, CAT_X),
        (B["b6"], 5.19, 0.77, "walk", HALF, CAT_X),  # tucked: fast roll
        (545, 5.05, 0.40, "idle", HALF, CAT_X),   # stretched: slow roll
        (587, 4.95, 0.31, "walk", HALF, CAT_X),   # secret: legs paddle
        (610, 4.85, 0.0, "idle", HALF, CAT_X),    # upright finish, held
        (S_CLASS, 4.85, 0.0, "idle", HALF, CAT_X),
    ]
    replay_path = [(fr, cy) for fr, cy, *_ in replay_keys]

    return [
        {   # HOOK: upside-down cat falls, rolls pi -> pi/2 -> 0, lands
            # on the cushion, small bounce, settles. Twist across b2.
            "id": "hook", "location": "street",
            "startFrame": 0, "endFrame": S_REPLAY,
            "cameraShots": cover(0, S_REPLAY, [
                lambda a, b: hook_cam(a, b),
                lambda a, b: stage_cam(a, b, dist=13.2, cx=0.1, height=6.0),
            ], target_sec=2.5),
            "characters": {
                # FIX R2 face: yawed 0.38 toward camera while upside
                # down so the face reads three-quarter (both eyes /
                # muzzle) instead of a profile sliver, easing back
                # to clean profile for the landing. Centre held by
                # cat_kf's general compensation; gate framing kept.
                # Centre 0.17 left of CAT_X: the yaw compensation
                # shifts the origin toward the girl mid-roll, and
                # this keeps actor spacing above the 5.40 minimum.
                "cat": [
                    cat_kf(0, [CAT_X - 0.17, 6.5, 2.2], math.pi, ry=HALF - 0.34),
                    cat_kf(24, [CAT_X - 0.17, 6.25, 2.2], 2.92, ry=HALF - 0.34),
                    cat_kf(52, [CAT_X - 0.17, 5.6, 2.2], 2.35, ry=HALF - 0.30),
                    cat_kf(80, [CAT_X - 0.17, 4.9, 2.2], math.pi / 2, ry=HALF - 0.18),
                    cat_kf(106, [CAT_X - 0.17, 4.05, 2.2], 0.75, ry=HALF - 0.08),
                    cat_kf(126, [CAT_X - 0.17, LAND_CY, 2.2], 0),
                    cat_kf(138, [CAT_X - 0.17, LAND_CY + 0.26, 2.2], 0),
                    cat_kf(S_REPLAY, [CAT_X - 0.17, LAND_CY, 2.2], 0),
                ],
                "girl": [
                    kf(0, GIRL_P, GIRL_RY, "point", "shocked",
                       bubble="UPSIDE DOWN?!", bubble_anchor=BUBBLE_ANCHOR),
                    kf(76, GIRL_P, GIRL_RY, "point", "shocked"),
                    kf(106, GIRL_P, GIRL_RY, "point", "shocked"),
                    kf(126, GIRL_P, GIRL_RY, "celebrate", "laugh"),
                    kf(S_REPLAY, GIRL_P, GIRL_RY, "celebrate", "laugh"),
                ],
            },
            "fx": cushion_fx(0, S_REPLAY),
        },
        {   # SLOW-MO REPLAY (house yard): continuous roll, opposing
            # front/back rings with counter-orbiting beads, hinge arc
            # on b4, girl present and whole in every shot (two medium
            # two-shots alternating, CONTROL cover 2.5).
            "id": "replay", "location": "street",
            "startFrame": S_REPLAY, "endFrame": S_CLASS,
            "cameraShots": cover(S_REPLAY, S_CLASS, [
                lambda a, b: stage_cam(a, b, dist=14.6, cx=0.3, height=6.5),
                lambda a, b: stage_cam(a, b, dist=13.8, cx=0.15, height=6.2),
            ], target_sec=2.5),
            "characters": {
                "cat": [cat_kf(fr, [cx, cy, 2.2], th, anim=an, ry=ry)
                        for fr, cy, th, an, ry, cx in replay_keys],
                "girl": [
                    kf(S_REPLAY, GIRL_R, GIRL_RY, "point", "shocked"),
                    kf(B["b5"], GIRL_R, GIRL_RY, "point", "smile"),
                    kf(B["b6"], GIRL_R, GIRL_RY, "point", "smile"),
                    kf(610, GIRL_R, GIRL_RY, "celebrate", "laugh"),
                    kf(S_CLASS, GIRL_R, GIRL_RY, "celebrate", "laugh"),
                ],
            },
            "fx": cushion_fx(S_REPLAY, S_CLASS)
                  + twist_rings(replay_path, S_REPLAY, S_CLASS)
                  + hinge_arc(replay_path, S_REPLAY, S_CLASS,
                              B["b4"] - 6, B["b4"] + 8,
                              B["b5"] - 3, B["b5"] + 9),
        },
        {   # CLASSROOM: the science name on the board; cat deadpan
            # close-up for the Tuesday punchline (dist ~9.5, caption
            # clear of the ears).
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
        {   # TOUCHDOWN: fast twist-fall timed to b9 — upright and
            # planted within ~1 s of "In under a second" (plant at
            # b9+36), bounce/settle while b9 finishes.
            # FIX R2 (hover-walk FAIL): the old slow hop through the
            # kittens line levitated ~2.5 s with walk legs splayed.
            # Now the cat stays PLANTED on the cushion through b9b
            # (feet at cushion top, idle, turning its face to camera
            # with attitude), crouches, then one fast ballistic
            # hop-twist (airborne b10-24..b10, feet clear, legs
            # down ready) whose plant lands exactly on b10
            # "Touchdown". No translation above ground anywhere.
            "id": "touchdown", "location": "street",
            "startFrame": S_TOUCH, "endFrame": S_LOOP,
            "cameraShots": cover(S_TOUCH, S_LOOP, [
                lambda a, b: stage_cam(a, b, dist=14, cx=0.25, height=6.3),
                lambda a, b: stage_cam(a, b, dist=13.2, cx=0.1, height=6.0),
            ], target_sec=2.5),
            "characters": {
                "cat": [
                    cat_kf(S_TOUCH, [CAT_X, 6.1, 2.2], 2.5),
                    cat_kf(S_TOUCH + 12, [CAT_X, 5.3, 2.2], 1.7),
                    cat_kf(S_TOUCH + 24, [CAT_X, 4.2, 2.2], 0.8),
                    cat_kf(B["b9"] + 36, [CAT_X, LAND_CY, 2.2], 0),
                    cat_kf(B["b9"] + 48, [CAT_X, LAND_CY + 0.28, 2.2], 0),
                    cat_kf(B["b9"] + 62, [CAT_X, LAND_CY, 2.2], 0),
                    # Kittens line: planted on the cushion, turning
                    # to camera (ry HALF -> HALF-0.42, feet stay at
                    # LAND_CY throughout), proud hold, turn back.
                    cat_kf(B["b9b"], [CAT_X, LAND_CY, 2.2], 0),
                    cat_kf(B["b9b"] + 18, [CAT_X, LAND_CY, 2.2], 0,
                           ry=HALF - 0.42),
                    cat_kf(B["b9b"] + 42, [CAT_X, LAND_CY, 2.2], 0,
                           ry=HALF - 0.42),
                    cat_kf(B["b10"] - 30, [CAT_X, LAND_CY, 2.2], 0),
                    # Crouch (squash into cushion) then hop-twist:
                    # dense keys so the arc is ballistic, not a hover.
                    cat_kf(B["b10"] - 24, [CAT_X, LAND_CY - 0.10, 2.2], 0),
                    cat_kf(B["b10"] - 18, [CAT_X, LAND_CY + 0.72, 2.2], -0.34),
                    cat_kf(B["b10"] - 12, [CAT_X, LAND_CY + 1.18, 2.2], -0.58),
                    cat_kf(B["b10"] - 6, [CAT_X, LAND_CY + 0.72, 2.2], -0.30),
                    cat_kf(B["b10"], [CAT_X, LAND_CY, 2.2], 0),  # Touchdown
                    cat_kf(B["b10"] + 12, [CAT_X, LAND_CY + 0.26, 2.2], 0),
                    cat_kf(B["b10"] + 24, [CAT_X, LAND_CY, 2.2], 0),
                    cat_kf(S_LOOP, [CAT_X, LAND_CY, 2.2], 0),
                ],
                "girl": [
                    kf(S_TOUCH, GIRL_P, GIRL_RY, "point", "shocked"),
                    kf(B["b9"] + 36, GIRL_P, GIRL_RY, "celebrate", "laugh"),
                    kf(B["b9b"], GIRL_P, GIRL_RY, "point", "smile"),
                    kf(B["b10"] - 24, GIRL_P, GIRL_RY, "point", "shocked"),
                    kf(B["b10"], GIRL_P, GIRL_RY, "celebrate", "laugh"),
                    kf(S_LOOP, GIRL_P, GIRL_RY, "celebrate", "laugh"),
                ],
            },
            "fx": cushion_fx(S_TOUCH, S_LOOP),
        },
        {   # LOOP: opening framing/pose again — cat upside down
            # falling into the exact frame-1 position, girl shocked,
            # hook bubble, identical static camera.
            "id": "loop", "location": "street",
            "startFrame": S_LOOP, "endFrame": END,
            "cameraShots": cover(S_LOOP, END, [
                lambda a, b: hook_cam(a, b),
            ], target_sec=2.5),
            "characters": {
                "cat": [
                    cat_kf(S_LOOP, [CAT_X - 0.17, 6.9, 2.2], math.pi, ry=HALF - 0.34),
                    cat_kf(END, [CAT_X - 0.17, 6.5, 2.2], math.pi, ry=HALF - 0.34),
                ],
                "girl": [
                    kf(S_LOOP, GIRL_P, GIRL_RY, "point", "shocked",
                       bubble="UPSIDE DOWN?!", bubble_anchor=BUBBLE_ANCHOR),
                    kf(END, GIRL_P, GIRL_RY, "point", "shocked"),
                ],
            },
            "fx": cushion_fx(S_LOOP, END),
        },
    ]
