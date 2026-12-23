"""WHY IS SNOW WHITE IF ICE IS CLEAR? - Science seven, Wed 6 Jan 2027.

CONTROL camera arm: close/medium opener, ~2.5 s cuts throughout (explicit
shot lists per scene so diagram beats always show their object).
Frame 1 (non-negotiable): ClassicNoob buried to the waist in a snow mound
filling the lower frame, hook bubble "SNOW IS CLEAR?!", shocked friend
beside him (ClassicNoob's face is a fixed smile, so she carries shocked),
snow falling from frame 1. Crystal reveal is beat two, never the opener.
Ending reuses the hook builder so it loops to the opening framing/pose.

Script note: brief beats as written measured 28.9 s (below 35 s floor), so
three short beats were added (b4b handful count, b7b grey January sky,
b9b same-ice recap) -> 39.3 s. All brief wording otherwise verbatim.

Science: one ice crystal is transparent; billions piled together scatter
light in every direction, and all colours bouncing back together read as
white. Crush it into solid ice and it goes clear again.
"""
import math

from shorts.scene import HALF, OFF, close_up, cover, face, hold, kf, medium, shot, wide  # noqa: F401

TITLE = "WHY IS SNOW WHITE IF ICE IS CLEAR?"

BEATS = [
    {"id": "b1", "text": "Why is snow white if ice is clear?", "pause": 0.08},
    {"id": "b2", "text": "Grab a handful. Every crystal in it is see-through.", "pause": 0.08},
    {"id": "b3", "text": "One crystal lets light pass straight through, like glass.", "pause": 0.08},
    {"id": "b4", "text": "But snow is billions of crystals piled together.", "pause": 0.08},
    {"id": "b4b", "text": "A single handful holds more crystals than you could ever count.", "pause": 0.08},
    {"id": "b5", "text": "Light bounces from crystal to crystal, scattering everywhere.", "pause": 0.08},
    {"id": "b6", "text": "Red, blue, green. Every color bounces back together.", "pause": 0.08},
    {"id": "b7", "text": "All those colors mixed is what your eyes call white.", "pause": 0.08},
    {"id": "b7b", "text": "That is why fresh snow looks so bright, even under a grey January sky.", "pause": 0.08},
    {"id": "b8", "text": "Crush snow into solid ice, and the bouncing stops.", "pause": 0.08},
    {"id": "b9", "text": "Then it turns clear again, like a frozen lake.", "pause": 0.08},
    {"id": "b9b", "text": "Same ice, same crystals. The only difference is the bouncing.", "pause": 0.08},
    {"id": "b10", "text": "So snow is not painted white. It is clear ice, bouncing light.", "pause": 0.08},
    {"id": "b11", "text": "Which is why fresh snow always looks...", "pause": 0.30},
]

MUSIC = {"file": "music/stars-twinkle.wav", "under_voice": 0.022, "gaps": 0.05}

SFX = [
    ("b1", "pop", {"f": 600}),
    ("b2+0.4", "sparkle"),
    ("b3+0.4", "whoosh"),
    ("b4+0.4", "pop", {"f": 550}),
    ("b4b+0.4", "pop", {"f": 650}),
    ("b5+0.4", "sparkle"),
    ("b6+0.3", "pop", {"f": 700}),
    ("b7+0.4", "reveal"),
    ("b7b+0.4", "sparkle"),
    ("b8+0.3", "thud"),
    ("b9+0.4", "sparkle"),
    ("b9b+0.4", "pop", {"f": 600}),
    ("b10+0.6", "reveal"),
    ("b11+0.5", "twist"),
]

CAST = {
    "hero": {"kit": "classicnoob"},
    "friend": {"extends": "kid_girl", "hair": {"style": "ponytail", "color": "darkBrown"},
               "top": {"style": "hoodie", "color": "red", "secondary": "white"},
               "bottom": {"style": "pants", "color": "navy"},
               "shoes": {"style": "boots", "color": "brown", "sole": "charcoal"},
               "accessories": [{"type": "beanie", "color": "teal"}]},
}

HERO_P = [-2.0, 0, 0.5]
FRIEND_P = [2.8, 0, 0.5]


def box(fid, a, b, pos, size, color, opacity=None, emissive=None, rotation=None, pos2=None, kfs=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": kfs or [{"frame": a, "position": pos}, {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.95
    if rotation:
        d["rotation"] = rotation
    return d


def sphere(fid, a, b, pos, radius, color, opacity=None, emissive=None, pos2=None, kfs=None):
    d = {"id": fid, "shape": "sphere", "radius": radius, "color": color,
         "keyframes": kfs or [{"frame": a, "position": pos}, {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.8
    return d


def facet(fid, a, b, pos, radius, color="#BAE6FD", opacity=None, pos2=None, kfs=None):
    d = {"id": fid, "shape": "facet", "radius": radius, "detail": 0, "color": color,
         "emissive": "#38BDF8", "emissiveIntensity": 0.35,
         "keyframes": kfs or [{"frame": a, "position": pos},
                              {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    return d


def beam(fid, a, b, pos, length, color, angle, thick=0.32):
    return box(fid, a, b, pos, [length, thick, thick], color,
               emissive=color, rotation=[0, 0, angle])


def beam_between(fid, a, b, p1, p2, color, z, thick=0.3):
    """Beam with explicit endpoints, so it visibly starts/ends where intended
    (on the pile/crystal, clear of actors and board text)."""
    length = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
    angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    return beam(fid, a, b, [(p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, z],
                length, color, angle, thick=thick)


def snowfall(a, b, tag):
    """Falling flakes from frame 1 (motion in the hook), BEHIND the actors
    (z=-1.8) so no flake ever sits on a face."""
    out = []
    for i in range(26):
        x = -6.5 + (i * 1.37) % 13.0
        y0 = 5.0 + (i * 0.83) % 6.5
        r = 0.09 + (i % 3) * 0.03
        out.append(sphere(f"{tag}-flake{i}", a, b, [x, y0, -1.8], r, "#FFFFFF",
                          pos2=[x + 0.7, y0 - 4.6, -1.8]))
    return out


def mound_fx(a, b, tag):
    """Snow mound burying the hero to the waist + snow ground + sparkles.
    Front sphere top ~y2.4 occludes his legs; torso/head stay clear."""
    fx = [box(f"{tag}-ground", a, b, [0, -0.04, 1.2], [19, 0.16, 7.5], "#F8FAFC")]
    lumps = [([-2.0, 0.5, 1.9], 2.3), ([-4.1, -0.1, 0.9], 1.75),
             ([-0.1, -0.1, 1.0], 1.6), ([-2.0, 0.2, -0.7], 2.0),
             ([-3.2, 1.6, 1.6], 1.05), ([-0.85, 1.55, 1.65], 0.95),
             ([-5.3, -0.2, 1.8], 1.25), ([1.15, -0.25, 1.9], 1.05),
             # raised front lip: covers waistband/legs in the loop close-up
             ([-2.0, 1.55, 2.15], 1.3), ([-3.25, 1.35, 1.9], 1.05),
             ([-0.8, 1.3, 1.95], 1.0)]
    for i, (pos, r) in enumerate(lumps):
        fx.append(sphere(f"{tag}-mound{i}", a, b, pos, r,
                         "#FFFFFF" if i % 2 == 0 else "#EFF6FF"))
    # giant snowball beside the friend (second snow read, right of frame)
    fx.append(sphere(f"{tag}-snowball", a, b, [1.9, 0.55, -1.9], 0.95, "#FFFFFF"))
    fx.append(sphere(f"{tag}-snowball2", a, b, [1.9, 1.65, -1.9], 0.62, "#EFF6FF"))
    for i, (x, y, z) in enumerate([(-3.4, 2.2, 2.6), (-1.2, 2.35, 2.7),
                                   (-2.3, 1.5, 3.4), (0.2, 1.3, 2.5)]):
        fx.append(sphere(f"{tag}-spark{i}", a, b, [x, y, z], 0.13, "#E0F2FE",
                         emissive="#BAE6FD"))
    return fx


HERO_BURIED = [-2.0, -0.35, 0.5]  # sunk so the mound covers waist + legs


def hook_scene(a, b, scene_id, reveal_frame=None, bubble_end=False):
    """Opening buried-hero framing; reused for the loop. CONTROL arm:
    medium opener (manual equivalent, dist ~19.5 so mound + both actors +
    arms fit whole), then a tighter two-shot, ~2.5 s cuts. The reveal
    crystal rises in the gap between the two heads so it gets a clean,
    uncropped moment; the loop's tighter shot keeps celebrate arms whole
    and the raised mound lip hides any leg strip."""
    fx = mound_fx(a, b, scene_id) + snowfall(a, b, scene_id)
    if reveal_frame is not None:
        # beat two: one clear crystal rises out of the mound between them
        fx.append(facet("reveal-crystal", a, b, [0.6, 0.15, 1.1], 1.0,
                        color="#38BDF8", opacity=0.82, kfs=[
                            {"frame": a, "position": [0.6, 0.15, 1.1]},
                            {"frame": reveal_frame, "position": [0.6, 0.15, 1.1]},
                            {"frame": min(b, reveal_frame + 42),
                             "position": [0.6, 6.0, 1.2]},
                            {"frame": b, "position": [0.6, 6.15, 1.2]}]))
        for i, (x, y) in enumerate([(-0.4, 6.8), (1.6, 7.0), (0.6, 7.6)]):
            fx.append(sphere(f"reveal-spark{i}", a, b, [x, y, 1.2], 0.14,
                             "#E0F2FE", emissive="#38BDF8", kfs=[
                                 {"frame": a, "position": [x, 1.2, 1.7]},
                                 {"frame": reveal_frame, "position": [x, 1.2, 1.7]},
                                 {"frame": min(b, reveal_frame + 42),
                                  "position": [x, y, 1.2]},
                                 {"frame": b, "position": [x, y + 0.15, 1.2]}]))
    if bubble_end:
        # loop: bubble returns for the last stretch so it mirrors frame 1
        mid = a + (b - a) * 2 // 3
        hero = [kf(a, HERO_BURIED, 0.15, "celebrate", "smile"),
                kf(mid, HERO_BURIED, 0.15, "celebrate", "smile", bubble="SNOW IS CLEAR?!"),
                kf(b, HERO_BURIED, 0.15, "celebrate", "smile", bubble="SNOW IS CLEAR?!")]
        friend = [kf(a, FRIEND_P, -0.55, "point", "smile"),
                  kf(mid, FRIEND_P, -0.55, "point", "shocked"),
                  kf(b, FRIEND_P, -0.55, "point", "shocked")]
    else:
        hero = [kf(a, HERO_BURIED, 0.15, "celebrate", "smile", bubble="SNOW IS CLEAR?!"),
                kf(reveal_frame, HERO_BURIED, 0.15, "celebrate", "smile"),
                kf(b, HERO_BURIED, 0.15, "celebrate", "smile")]
        friend = [kf(a, FRIEND_P, -0.55, "point", "shocked"),
                  kf(b, FRIEND_P, -0.55, "point", "shocked")]
    wide_shot = lambda x, y: shot(x, y, [0.1, 5.6, 19.8], [0.1, 5.4, 19.0],
                                  [0.1, 3.3, 0], [0.1, 3.3, 0], 50)
    tight_shot = lambda x, y: shot(x, y, [0.1, 5.4, 19.8], [0.1, 5.2, 19.0],
                                   [0.1, 3.75, 0.3], [0.1, 3.75, 0.3], 48)
    mid = a + (b - a) // 2
    shots = ([tight_shot(a, mid), wide_shot(mid, b)] if bubble_end
             else [wide_shot(a, mid), tight_shot(mid, b)])
    return {
        "id": scene_id, "location": "ice_street", "skyColor": "#BFDBFE",
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "fx": fx,
        "characters": {"hero": hero, "friend": friend},
    }


def scenes(T):
    B, END = T.B, T.END
    S2 = B["b3"] - 1    # one crystal, light straight through
    S3 = B["b5"] - 1    # pile: bouncing coloured light
    S4 = B["b8"] - 1    # frozen lake slab
    S5 = B["b10"] - 1   # loop back to buried hero

    out = [hook_scene(0, S2, "hook", reveal_frame=B["b2"])]

    # 2. ONE CRYSTAL - diagram ABOVE the heads: beam passes straight
    # through, endpoints clear of both actors; every shot keeps both
    # actors whole (no disembodied hands) and the crystal in frame,
    # including b4b ("more crystals than you could ever count"). --------
    crystal_fx = [
        facet("big-crystal", S2, S3, [0, 6.2, -1], 1.9, color="#38BDF8", opacity=0.82),
        facet("big-crystal-core", S2, S3, [0, 6.2, -0.15], 1.12, color="#0284C7", opacity=0.5),
        beam_between("beam-in", S2, S3, (-2.85, 7.0), (-1.3, 6.55), "#F59E0B", -0.05, thick=0.38),
        beam_between("beam-out", S2, S3, (1.3, 5.85), (2.55, 5.72), "#F59E0B", -0.05, thick=0.38),
        sphere("sun", S2, S3, [-3.9, 7.75, -2], 0.72, "#FDE68A", emissive="#F59E0B"),
    ]
    # many small crystals piling at the base (foreshadows "billions")
    minis = [(-2.7, 0.5, 0.52), (-1.8, 0.45, 0.48), (-0.9, 0.55, 0.55),
             (0.0, 0.5, 0.5), (0.9, 0.55, 0.55), (1.8, 0.45, 0.48),
             (2.7, 0.5, 0.52), (-2.25, 1.2, 0.45), (-1.35, 1.3, 0.5),
             (-0.45, 1.25, 0.46), (0.45, 1.3, 0.5), (1.35, 1.25, 0.46),
             (2.25, 1.2, 0.45), (-0.9, 1.95, 0.42), (0.0, 2.0, 0.45),
             (0.9, 1.95, 0.42)]
    for i, (x, y, r) in enumerate(minis):
        crystal_fx.append(facet(f"pile-mini{i}", S2, S3, [x, y, 0.6], r,
                                color="#38BDF8", opacity=0.9))
    c1, c2 = S2 + 82, S2 + 163
    out.append({
        "id": "crystal", "location": "studio", "variant": "blue",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": [
            shot(S2, c1, [0, 6.0, 21.1], [0, 5.8, 20.3], [0, 4.3, 0], [0, 4.3, 0], 50),
            shot(c1, c2, [0, 5.4, 19.4], [0, 5.2, 18.6], [0, 4.5, 0], [0, 4.5, 0], 54),
            shot(c2, S3, [0, 4.9, 19.8], [0, 4.7, 19.0], [0, 3.9, 0], [0, 3.9, 0], 52),
        ],
        "fx": crystal_fx,
        "characters": {
            "hero": hold(S2, S3, [-3.25, 0, 0.5], 0.45, "point", "smile"),
            "friend": [kf(S2, [3.25, 0, 0.5], -0.45, "point", "shocked"),
                       kf(B["b4"], [3.25, 0, 0.5], -0.45, "point", "smile"),
                       kf(S3, [3.25, 0, 0.5], -0.45, "point", "smile")],
        },
    })

    # 3. THE PILE - classroom board + bouncing red/blue/green beams.
    # Beams are a compact cluster with endpoints ON the pile, tops below
    # y=5.0 so they never cross the board text (lines at y~7.65/6.6/5.55)
    # and ends at |x|<=2.2, clear of the actors at +-3.4 (z=2.6, in
    # front of the beams, heads projecting below/outside the board text). Every shot
    # keeps both actors whole and all beams in frame, so b6/b7 ("Red,
    # blue, green... All those colors mixed") always show the colours.
    # Shot 1 (and the repeat at shot 5) is the board reading shot: wide
    # enough that all three lines sit fully inside frame. -------------
    pile_fx = []
    pile = [(-1.9, 0.6, 0.7), (-0.65, 0.55, 0.65), (0.65, 0.6, 0.7),
            (1.9, 0.55, 0.65), (-1.3, 1.45, 0.6), (0, 1.5, 0.65),
            (1.3, 1.4, 0.6), (-0.6, 2.25, 0.55), (0.65, 2.2, 0.55),
            (0, 2.95, 0.5)]
    for i, (x, y, r) in enumerate(pile):
        pile_fx.append(facet(f"pile{i}", S3, S4, [x, y, 0.2], r, color="#38BDF8", opacity=0.92))
    pile_fx += [
        beam_between("pile-in", S3, S4, (-2.2, 4.85), (-0.35, 3.35), "#FDE68A", 1.6, thick=0.32),
        beam_between("bounce-r", S3, S4, (0.45, 3.3), (2.1, 4.65), "#EF4444", 1.6, thick=0.32),
        beam_between("bounce-b", S3, S4, (0.95, 2.45), (2.15, 3.8), "#3B82F6", 1.6, thick=0.34),
        beam_between("bounce-g", S3, S4, (-0.9, 2.5), (-2.2, 3.95), "#22C55E", 1.6, thick=0.34),
        beam_between("bounce-w", S3, S4, (0.1, 3.45), (1.1, 4.9), "#FFFFFF", 1.6, thick=0.32),
    ]
    edges = [S3, S3 + 75, S3 + 151, S3 + 227, S3 + 302, S4]
    read_shot = lambda x, y: shot(x, y, [0, 7.0, 22.6], [0, 6.8, 21.8],
                                  [0, 5.0, 0], [0, 5.0, 0], 54)
    beam_shot = lambda x, y: shot(x, y, [0, 6.2, 21.8], [0, 6.0, 21.0],
                                  [0, 4.6, 0], [0, 4.6, 0], 54)
    low_shot = lambda x, y: shot(x, y, [0, 5.8, 22.2], [0, 5.7, 21.5],
                                 [0, 4.4, 0], [0, 4.4, 0], 52)
    out.append({
        "id": "pile", "location": "classroom",
        "boardText": ["ONE = CLEAR", "BILLIONS = BOUNCING",
                      "ALL COLORS = WHITE"],
        "startFrame": S3, "endFrame": S4,
        "cameraShots": [read_shot(edges[0], edges[1]),
                        beam_shot(edges[1], edges[2]),
                        low_shot(edges[2], edges[3]),
                        beam_shot(edges[3], edges[4]),
                        read_shot(edges[4], edges[5])],
        "fx": pile_fx,
        "characters": {
            "hero": hold(S3, S4, [-3.25, 0, 2.6], 0.4, "point", "smile"),
            "friend": [kf(S3, [3.25, 0, 2.6], -0.4, "point", "shocked"),
                       kf(B["b7"], [3.25, 0, 2.6], -0.4, "celebrate", "laugh"),
                       kf(S4, [3.25, 0, 2.6], -0.4, "celebrate", "laugh")],
        },
    })

    # 4. FROZEN LAKE - actors stand ON the clear slab (feet y=0.32 = slab
    # top) in every shot, heads whole, slab filling the foreground so it
    # is on screen for the whole of b9. Crush action (b8): the snow pile
    # between them visibly squashes and spreads flat into the slab while
    # white cracks surface, done by the time b9 starts. ----------------
    lake_fx = [
        box("lake-snow-ground", S4, S5, [0, -0.05, -1.2], [19, 0.14, 4.2], "#F8FAFC"),
        box("lake-deep", S4, S5, [0, -0.18, 2.7], [12.5, 0.24, 5.6], "#075985"),
        box("lake-slab", S4, S5, [0, 0.16, 2.7], [12.5, 0.32, 5.6], "#38BDF8",
            opacity=0.72, emissive="#0284C7"),
        box("lake-rim", S4, S5, [0, 0.36, 5.42], [12.5, 0.2, 0.28], "#ECFEFF",
            emissive="#A5F3FC"),
        sphere("lake-mound", S4, S5, [0, 0.3, -1.9], 1.3, "#FFFFFF"),
    ]
    # crush pile: lumps start heaped, spread flat across the slab by b9
    crush = [((0.0, 1.25, 2.6), (-1.7, 0.3, 3.1), 0.78),
             ((-0.75, 0.8, 2.5), (-0.85, 0.27, 3.7), 0.62),
             ((0.75, 0.8, 2.5), (0.85, 0.27, 3.7), 0.62),
             ((0.0, 0.75, 3.15), (1.7, 0.3, 3.1), 0.66),
             ((-0.4, 1.7, 2.7), (0.0, 0.26, 2.35), 0.55)]
    for i, (p0, p1, r) in enumerate(crush):
        lake_fx.append(sphere(f"crush{i}", S4, S5, list(p0), r, "#FFFFFF", kfs=[
            {"frame": S4, "position": list(p0)},
            {"frame": B["b8"] + 12, "position": list(p0)},
            {"frame": B["b9"] - 6, "position": list(p1)},
            {"frame": S5, "position": list(p1)}]))
    for i, (x, z, a_) in enumerate([(-2.9, 4.3, 0.5), (-0.6, 4.7, -0.4),
                                    (2.2, 4.4, 0.9), (3.6, 3.4, 0.15),
                                    (-3.8, 3.3, -0.7)]):
        lake_fx.append(box(f"crack{i}", S4, S5, [x, 0.36, z], [2.3, 0.06, 0.16],
                           "#FFFFFF", emissive="#E0F2FE", rotation=[0, a_, 0], kfs=[
                               {"frame": S4, "position": [x, 0.05, z]},
                               {"frame": B["b9"] - 6, "position": [x, 0.36, z]},
                               {"frame": S5, "position": [x, 0.36, z]}]))
    lake_fx += snowfall(S4, S5, "lake")
    l1, l2 = S4 + 86, S4 + 171
    out.append({
        "id": "lake", "location": "ice_street", "skyColor": "#BFDBFE",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": [
            shot(S4, l1, [0, 5.4, 21.2], [0, 5.2, 20.4], [0, 3.4, 1.2], [0, 3.4, 1.2], 50),
            shot(l1, l2, [0, 4.8, 20.6], [0, 4.6, 19.9], [0, 3.2, 1.4], [0, 3.2, 1.4], 50),
            shot(l2, S5, [0, 5.8, 22.0], [0, 5.6, 21.2], [0, 3.6, 1.0], [0, 3.6, 1.0], 50),
        ],
        "fx": lake_fx,
        "characters": {
            "hero": [kf(S4, [-2.7, 0.32, 1.6], 0.3, "point", "smile"),
                     kf(B["b9b"], [-2.7, 0.32, 1.6], 0.3, "celebrate", "smile"),
                     kf(S5, [-2.7, 0.32, 1.6], 0.3, "celebrate", "smile")],
            "friend": [kf(S4, [2.7, 0.32, 1.6], -0.3, "point", "shocked"),
                       kf(B["b9"], [2.7, 0.32, 1.6], -0.3, "wave", "smile"),
                       kf(S5, [2.7, 0.32, 1.6], -0.3, "wave", "smile")],
        },
    })

    # 5. LOOP - buried hero again, same framing/pose as frame 1 -------------
    out.append(hook_scene(S5, END, "loop", bubble_end=True))
    return out
