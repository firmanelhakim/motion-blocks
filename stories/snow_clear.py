"""WHY IS SNOW WHITE IF ICE IS CLEAR? - Science seven, Wed 6 Jan 2027.

CONTROL camera arm: close/medium opener, cover(target_sec=2.5) throughout.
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


def box(fid, a, b, pos, size, color, opacity=None, emissive=None, rotation=None, pos2=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": [{"frame": a, "position": pos}, {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.95
    if rotation:
        d["rotation"] = rotation
    return d


def sphere(fid, a, b, pos, radius, color, opacity=None, emissive=None, pos2=None):
    d = {"id": fid, "shape": "sphere", "radius": radius, "color": color,
         "keyframes": [{"frame": a, "position": pos}, {"frame": b, "position": pos2 or pos}]}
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


def snowfall(a, b, tag):
    """Falling flakes from frame 1 (motion in the hook), in front of the
    actors (z=3) so nothing passes through a body."""
    out = []
    for i in range(26):
        x = -6.5 + (i * 1.37) % 13.0
        y0 = 5.0 + (i * 0.83) % 6.5
        r = 0.07 + (i % 3) * 0.025
        out.append(sphere(f"{tag}-flake{i}", a, b, [x, y0, 2.4], r, "#FFFFFF",
                          pos2=[x + 0.7, y0 - 4.6, 2.4]))
    return out


def mound_fx(a, b, tag):
    """Snow mound burying the hero to the waist + snow ground + sparkles.
    Front sphere top ~y2.4 occludes his legs; torso/head stay clear."""
    fx = [box(f"{tag}-ground", a, b, [0, -0.04, 1.2], [19, 0.16, 7.5], "#F8FAFC")]
    lumps = [([-2.0, 0.5, 1.9], 2.3), ([-4.1, -0.1, 0.9], 1.75),
             ([-0.1, -0.1, 1.0], 1.6), ([-2.0, 0.2, -0.7], 2.0),
             ([-3.2, 1.35, 1.5], 1.05), ([-0.85, 1.3, 1.55], 0.95),
             ([-5.3, -0.2, 1.8], 1.25), ([1.15, -0.25, 1.9], 1.05)]
    for i, (pos, r) in enumerate(lumps):
        fx.append(sphere(f"{tag}-mound{i}", a, b, pos, r,
                         "#FFFFFF" if i % 2 == 0 else "#EFF6FF"))
    # giant snowball beside the friend (second snow read, right of frame)
    fx.append(sphere(f"{tag}-snowball", a, b, [4.9, 0.85, -0.6], 1.35, "#FFFFFF"))
    fx.append(sphere(f"{tag}-snowball2", a, b, [4.9, 2.35, -0.6], 0.9, "#EFF6FF"))
    for i, (x, y, z) in enumerate([(-3.4, 2.2, 2.6), (-1.2, 2.35, 2.7),
                                   (-2.3, 1.5, 3.4), (0.2, 1.3, 2.5)]):
        fx.append(sphere(f"{tag}-spark{i}", a, b, [x, y, z], 0.13, "#E0F2FE",
                         emissive="#BAE6FD"))
    return fx


def hook_scene(a, b, scene_id, reveal_frame=None, bubble_end=False):
    """Opening buried-hero framing; reused for the loop. CONTROL arm:
    medium opener (manual equivalent, dist ~15 so mound + both actors fit),
    then close-ups, cover target_sec=2.5."""
    fx = mound_fx(a, b, scene_id) + snowfall(a, b, scene_id)
    if reveal_frame is not None:
        # beat two: one clear crystal rises out of the mound beside his head
        fx.append(facet("reveal-crystal", a, b, [-0.65, 1.5, 1.7], 0.95,
                        opacity=0.6, kfs=[
                            {"frame": a, "position": [-0.65, 1.5, 1.7]},
                            {"frame": reveal_frame, "position": [-0.65, 1.5, 1.7]},
                            {"frame": min(b, reveal_frame + 45),
                             "position": [-0.65, 5.7, 1.0]},
                            {"frame": b, "position": [-0.65, 5.9, 1.0]}]))
    if bubble_end:
        # loop: bubble returns for the last stretch so it mirrors frame 1
        mid = a + (b - a) * 2 // 3
        hero = [kf(a, HERO_P, 0.15, "celebrate", "smile"),
                kf(mid, HERO_P, 0.15, "celebrate", "smile", bubble="SNOW IS CLEAR?!"),
                kf(b, HERO_P, 0.15, "celebrate", "smile", bubble="SNOW IS CLEAR?!")]
        friend = [kf(a, FRIEND_P, -0.55, "point", "smile"),
                  kf(mid, FRIEND_P, -0.55, "point", "shocked"),
                  kf(b, FRIEND_P, -0.55, "point", "shocked")]
    else:
        hero = [kf(a, HERO_P, 0.15, "celebrate", "smile", bubble="SNOW IS CLEAR?!"),
                kf(reveal_frame, HERO_P, 0.15, "celebrate", "smile"),
                kf(b, HERO_P, 0.15, "celebrate", "smile")]
        friend = [kf(a, FRIEND_P, -0.55, "point", "shocked"),
                  kf(b, FRIEND_P, -0.55, "point", "shocked")]
    return {
        "id": scene_id, "location": "ice_street", "skyColor": "#BFDBFE",
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, ([
            lambda x, y: close_up(x, y, HERO_P),
            lambda x, y: shot(x, y, [0.1, 5.5, 17.8], [0.1, 5.3, 17.0],
                              [0.1, 3.35, 0], [0.1, 3.35, 0], 50),
        ] if bubble_end else [
            lambda x, y: shot(x, y, [0.1, 5.5, 17.8], [0.1, 5.3, 17.0],
                              [0.1, 3.35, 0], [0.1, 3.35, 0], 50),
            lambda x, y: close_up(x, y, HERO_P),
            lambda x, y: close_up(x, y, FRIEND_P),
        ]), target_sec=2.5),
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

    # 2. ONE CRYSTAL - studio diagram: beam passes straight through --------
    ang = -0.38
    dx, dy = 2.7 * math.cos(ang), 2.7 * math.sin(ang)
    crystal_fx = [
        facet("big-crystal", S2, S3, [0, 4.6, -1], 2.15, color="#7DD3FC", opacity=0.65),
        beam("beam-in", S2, S3, [-dx, 4.6 - dy, -0.1], 3.6, "#F59E0B", ang, thick=0.38),
        beam("beam-out", S2, S3, [dx, 4.6 + dy, -0.1], 3.6, "#F59E0B", ang, thick=0.38),
        sphere("sun", S2, S3, [-4.6, 7.4, -2.5], 0.95, "#FDE68A", emissive="#F59E0B"),
    ]
    # small crystals piling at the base (foreshadows "billions")
    for i, (x, y, r) in enumerate([(-1.8, 0.55, 0.6), (-0.6, 0.5, 0.55),
                                   (0.7, 0.55, 0.62), (1.9, 0.5, 0.55),
                                   (-1.1, 1.25, 0.5), (0.2, 1.3, 0.52),
                                   (1.3, 1.2, 0.48)]):
        crystal_fx.append(facet(f"pile-mini{i}", S2, S3, [x, y, 0.4], r, color="#93C5FD", opacity=0.85))
    out.append({
        "id": "crystal", "location": "studio", "variant": "blue",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda x, y: medium(x, y, [0, 0, -0.5], dist=16.5),
            lambda x, y: shot(x, y, [0, 5.2, 13.5], [0, 5.0, 12.4],
                              [0, 4.4, -1], [0, 4.4, -1], 46),
            lambda x, y: close_up(x, y, [5.0, 0, 0.5]),
        ], target_sec=2.5),
        "fx": crystal_fx,
        "characters": {
            "hero": hold(S2, S3, [-5.0, 0, 0.5], 0.45, "point", "smile"),
            "friend": [kf(S2, [5.0, 0, 0.5], -0.45, "point", "shocked"),
                       kf(B["b4"], [5.0, 0, 0.5], -0.45, "point", "smile"),
                       kf(S3, [5.0, 0, 0.5], -0.45, "point", "smile")],
        },
    })

    # 3. THE PILE - classroom board + bouncing red/blue/green beams --------
    pile_fx = []
    pile = [(-1.9, 0.6, 0.7), (-0.65, 0.55, 0.65), (0.65, 0.6, 0.7),
            (1.9, 0.55, 0.65), (-1.3, 1.45, 0.6), (0, 1.5, 0.65),
            (1.3, 1.4, 0.6), (-0.6, 2.25, 0.55), (0.65, 2.2, 0.55),
            (0, 2.95, 0.5)]
    for i, (x, y, r) in enumerate(pile):
        pile_fx.append(facet(f"pile{i}", S3, S4, [x, y, 0.2], r, color="#93C5FD", opacity=0.9))
    # white light in from top-left, coloured zigzags bouncing out
    pile_fx += [
        beam("pile-in", S3, S4, [-2.9, 5.6, 0.9], 3.4, "#FDE68A", -0.62, thick=0.22),
        beam("bounce-r", S3, S4, [2.2, 4.9, 0.9], 3.0, "#EF4444", 0.55, thick=0.22),
        beam("bounce-b", S3, S4, [2.9, 3.9, 0.9], 2.8, "#3B82F6", 0.15, thick=0.22),
        beam("bounce-g", S3, S4, [-2.4, 4.2, 0.9], 2.6, "#22C55E", 2.75, thick=0.22),
        beam("bounce-w", S3, S4, [0.2, 5.7, 0.9], 2.6, "#FFFFFF", 0.95, thick=0.22),
        sphere("pile-sun", S3, S4, [-4.7, 7.6, -1], 0.85, "#FDE68A", emissive="#F59E0B"),
    ]
    out.append({
        "id": "pile", "location": "classroom",
        "boardText": ["ONE = CLEAR", "BILLIONS = BOUNCING",
                      "ALL COLORS = WHITE"],
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda x, y: medium(x, y, [0, 0, 0], dist=17),
            lambda x, y: shot(x, y, [0, 4.8, 14.5], [0, 4.6, 13.5],
                              [0, 3.6, 0], [0, 3.6, 0], 48),
            lambda x, y: close_up(x, y, [-3.3, 0, 0.8]),
        ], target_sec=2.5),
        "fx": pile_fx,
        "characters": {
            "hero": hold(S3, S4, [-3.3, 0, 0.8], 0.4, "point", "smile"),
            "friend": [kf(S3, [3.3, 0, 0.8], -0.4, "point", "shocked"),
                       kf(B["b7"], [3.3, 0, 0.8], -0.4, "celebrate", "laugh"),
                       kf(S4, [3.3, 0, 0.8], -0.4, "celebrate", "laugh")],
        },
    })

    # 4. FROZEN LAKE - clear slab, bouncing stopped -------------------------
    lake_fx = [
        box("lake-slab", S4, S5, [0, 0.14, 1.9], [11.5, 0.28, 4.6], "#A5F3FC",
            opacity=0.55, emissive="#7DD3FC"),
        box("lake-deep", S4, S5, [0, -0.12, 1.9], [11.5, 0.2, 4.6], "#0369A1"),
        sphere("lake-snowball", S4, S5, [4.7, 0.8, -0.7], 1.25, "#FFFFFF"),
        sphere("lake-snowball2", S4, S5, [4.7, 2.2, -0.7], 0.85, "#EFF6FF"),
        sphere("lake-mound", S4, S5, [-4.9, -0.1, -0.5], 1.6, "#FFFFFF"),
    ]
    for i, (x, z, a_) in enumerate([(-2.6, 2.4, 0.5), (0.4, 1.6, -0.4),
                                    (2.8, 2.7, 0.9), (-0.9, 3.1, 0.15)]):
        lake_fx.append(box(f"crack{i}", S4, S5, [x, 0.31, z], [2.4, 0.05, 0.14],
                           "#FFFFFF", emissive="#E0F2FE", rotation=[0, a_, 0]))
    lake_fx += snowfall(S4, S5, "lake")
    out.append({
        "id": "lake", "location": "ice_street", "skyColor": "#BFDBFE",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda x, y: medium(x, y, [0, 0, 0], dist=15),
            lambda x, y: close_up(x, y, [-2.6, 0, -0.4]),
            lambda x, y: shot(x, y, [0, 3.4, 12], [0, 3.1, 10.8],
                              [0, 1.2, 1.6], [0, 1.2, 1.6], 50),
        ], target_sec=2.5),
        "fx": lake_fx,
        "characters": {
            "hero": hold(S4, S5, [-2.6, 0, -0.4], 0.3, "point", "smile"),
            "friend": [kf(S4, [2.6, 0, -0.4], -0.3, "point", "shocked"),
                       kf(B["b9"], [2.6, 0, -0.4], -0.3, "wave", "smile"),
                       kf(S5, [2.6, 0, -0.4], -0.3, "wave", "smile")],
        },
    })

    # 5. LOOP - buried hero again, same framing/pose as frame 1 -------------
    out.append(hook_scene(S5, END, "loop", bubble_end=True))
    return out
