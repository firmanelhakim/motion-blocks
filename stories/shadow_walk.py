"""HOW A PRISONER ESCAPED WITHOUT WAITING FOR NIGHTFALL
One Strange Rule batch A, script 2. Lead: ClassicNoob prisoner.
Shadows = flat dark fx boxes under feet; eclipse = blackout + giant ground disc."""
from shorts.scene import HALF, OFF, cover as _cover, face, hold, kf, shot  # noqa: F401

def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=2.0)


TITLE = "HOW A PRISONER ESCAPED WITHOUT WAITING FOR NIGHTFALL"

BEATS = [
    {"id": "b1", "text": "At eleven fifty-nine, the whole city freezes in the street.", "pause": 0.08},
    {"id": "b2", "text": "In this world, you can only step where your own shadow touches.", "pause": 0.08},
    {"id": "b3", "text": "And one prisoner is about to escape a yard with no walls.", "pause": 0.08},
    {"id": "b4", "text": "Cities tilt giant floodlights sideways, stretching shadows down the road.", "pause": 0.08},
    {"id": "b5", "text": "One cloudy afternoon locks everybody in place.", "pause": 0.08},
    {"id": "b6", "text": "So people carry pocket spotlights like umbrellas.", "pause": 0.08},
    {"id": "b7", "text": "The prison used overhead noon lamps, so inmates could never step anywhere.", "pause": 0.10},
    {"id": "b8", "text": "Guards watched those lights every night, forgetting Tuesday's calendar.", "pause": 0.10},
    {"id": "b9", "text": "Then the moon covered the sun, and every shadow merged into one.", "pause": 0.08},
    {"id": "b10", "text": "The prisoner simply walked out, anywhere he wanted.", "pause": 0.12},
    {"id": "b11", "text": "Because if you can only walk on your shadow, nobody moves when...", "pause": 0.30},
]

MUSIC = {"file": "music/moon-tide.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b9", "b10.end")]}
SFX = [("b1", "bell_low"), ("b4+0.4", "pop", {"f": 550}), ("b7", "thud"),
       ("b9", "riser", {"dur": 1.6}), ("b10", "reveal"), ("b11+0.5", "twist")]

CAST = {
    "prisoner": {"extends": "dad", "hair": {"style": "buzz", "color": "black"},
               "top": {"style": "uniform", "color": "orange", "secondary": "white"},
               "bottom": {"style": "pants", "color": "orange"},
               "shoes": {"color": "white", "sole": "white"}},
    "guard1": {"extends": "dad", "hair": {"style": "buzz", "color": "black"},
               "top": {"style": "uniform", "color": "navy", "secondary": "yellow"},
               "accessories": ["sunglasses"]},
    "guard2": {"extends": "teacher_man", "hair": {"style": "buzz", "color": "darkBrown"},
               "top": {"style": "uniform", "color": "charcoal", "secondary": "white"},
               "accessories": ["cap"]},
    "woman": {"extends": "teen_girl", "hair": {"style": "wavyLong", "color": "pink"},
              "top": {"style": "hoodie", "color": "lavender", "secondary": "white"}},
    "man": {"extends": "nerd", "hair": {"style": "fluffySwept", "color": "ginger"},
            "top": {"style": "plaid", "color": "green", "secondary": "cream"}},
}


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


def shadow(fid, a, b, x, z=0.5, w=2.6, pos2=None):
    return box(fid, a, b, [x, 0.24, z], [w, 0.08, 2.4], "#000000", pos2=pos2, opacity=0.95)


def cam(a, b, cx=0, dist=19, ty=3.4, static=False):
    if static:
        return shot(a, b, [cx, 6.2, dist + 8], [cx, 6.2, dist + 8], [cx, ty, 0], [cx, ty, 0], 54)
    return shot(a, b, [cx, 6.4, dist + 9], [cx, 6.0, dist + 7.5], [cx, ty, 0], [cx, ty, 0], 54)


def prison_fx(a, b, dark=False, lamp_on=True):
    """Prison yard set (no school): grey wall hides the playground, concrete
    slab, barred fence with a centre gate gap at z=2.2, noon lamp on an
    offset pole (x=3.0) with an arm reaching over the prisoner at x=0."""
    wall = "#374151" if dark else "#9CA3AF"
    slab = "#1F2937" if dark else "#D1D5DB"
    fx = [box("yard-slab", a, b, [0, 0.1, -0.5], [19, 0.2, 9], slab),
          box("yard-wall", a, b, [0, 3.0, -4.6], [19, 6.0, 0.6], wall),
          box("wall-cap", a, b, [0, 6.15, -4.6], [19, 0.35, 0.8], "#4B5563"),
          box("watch-post", a, b, [-7.6, 7.6, -4.6], [2.2, 2.6, 1.6], wall),
          box("watch-roof", a, b, [-7.6, 9.1, -4.6], [2.8, 0.35, 2.0], "#374151")]
    for i, x in enumerate([x * 1.25 for x in range(-6, 7)]):
        if abs(x) < 2.6:
            continue  # centre gate gap
        fx.append(box(f"bar{i}", a, b, [x, 1.6, 2.2], [0.14, 3.2, 0.14], "#1F2937"))
    for side in (-1, 1):
        fx.append(box(f"rail-top{side}", a, b, [side * 5.4, 3.15, 2.2], [5.6, 0.16, 0.16], "#1F2937"))
        fx.append(box(f"rail-bot{side}", a, b, [side * 5.4, 0.35, 2.2], [5.6, 0.16, 0.16], "#1F2937"))
        fx.append(box(f"gate-post{side}", a, b, [side * 2.7, 1.9, 2.2], [0.32, 3.8, 0.32], "#111827"))
    # noon lamp: pole offset to x=3.0 (never through the prisoner), arm + head over x=0
    fx.append(box("lamp-pole", a, b, [3.0, 4.6, -2.2], [0.35, 9.2, 0.35], "#374151"))
    fx.append(box("lamp-arm", a, b, [1.5, 9.15, -2.2], [3.4, 0.28, 0.28], "#374151"))
    fx.append(box("lamp-drop", a, b, [0, 8.75, -2.2], [0.22, 0.7, 0.22], "#374151"))
    if lamp_on:
        fx.append(box("lamp-head", a, b, [0, 8.3, -2.2], [3.2, 0.65, 1.3], "#FDE68A",
                      emissive="#F59E0B"))
    else:
        fx.append(box("lamp-head", a, b, [0, 8.3, -2.2], [3.2, 0.65, 1.3], "#4B5563"))
    return fx


def slab_fx(a, b, z=0.5, depth=6.5):
    """Pale pavement slab (top y=0) so dark shadow discs read against it
    instead of vanishing on the dark road."""
    return [box("pavement", a, b, [0, 0.06, z], [19, 0.2, depth], "#E5E7EB"),
            box("curb", a, b, [0, 0.08, z + depth / 2 + 0.25], [19, 0.4, 0.5], "#6B7280")]


def shadow_disc(fid, a, b, x, z=0.5, w=2.9, pos2=None):
    return box(fid, a, b, [x, 0.21, z], [w, 0.1, 2.6], "#030712",
               pos2=pos2, opacity=0.95)


def cloud_fx(a, b):
    """Readable cloud: cluster of overlapping white/grey spheres, fully in
    frame, drifting slowly. No shadow discs in this scene (they vanish)."""
    puffs = [(-2.9, 9.7, -6, 1.35, "#CBD5E1"), (-1.5, 10.35, -6, 1.75, "#F8FAFC"),
             (0.1, 10.7, -6, 2.0, "#FFFFFF"), (1.7, 10.3, -6, 1.7, "#F1F5F9"),
             (3.0, 9.65, -6, 1.3, "#CBD5E1"), (-0.8, 9.55, -5.6, 1.45, "#E2E8F0"),
             (1.0, 9.5, -5.6, 1.4, "#E2E8F0"), (0.1, 9.25, -6.2, 1.55, "#94A3B8")]
    out = []
    for i, (x, y, z, r, c) in enumerate(puffs):
        out.append({"id": f"cloud{i}", "shape": "sphere", "radius": r, "color": c,
                    "opacity": 0.98,
                    "keyframes": [{"frame": a, "position": [x - 1.2, y, z]},
                                  {"frame": b, "position": [x + 1.2, y, z]}]})
    return out


def spotlight_fx(a, b, tag, x0, x1, z=0.5):
    """Held pocket spotlight: dark torch body in the pointing hand
    (hand ~ actor x+1.55, y=3.55 when facing +X), emissive lens, a
    3-segment widening light cone down to a pale pool + dark shadow disc
    ahead of the feet. Everything tracks the actor x0 -> x1."""
    import math
    out = []
    hand = (1.55, 3.55)
    target = (3.75, 0.3)  # ground pool centre, relative to actor
    # torch body + lens + grip
    out.append(box(f"{tag}-torch", a, b, [x0 + hand[0], hand[1], z], [0.95, 0.55, 0.55],
                   "#111827", pos2=[x1 + hand[0], hand[1], z], rotation=[0, 0, -0.35]))
    out.append(box(f"{tag}-lens", a, b, [x0 + hand[0] + 0.48, hand[1] - 0.17, z],
                   [0.16, 0.5, 0.5], "#FEF9C3", emissive="#FDE047",
                   pos2=[x1 + hand[0] + 0.48, hand[1] - 0.17, z], rotation=[0, 0, -0.35]))
    out.append(box(f"{tag}-grip", a, b, [x0 + hand[0] - 0.25, hand[1] - 0.45, z],
                   [0.32, 0.65, 0.32], "#374151",
                   pos2=[x1 + hand[0] - 0.25, hand[1] - 0.45, z]))
    # single translucent light cone hand -> ground pool (no emissive, so
    # it stays see-through instead of reading as solid stacked boxes)
    mx = hand[0] + 0.5 + (target[0] - hand[0] - 0.5) / 2
    my = hand[1] - 0.2 + (target[1] - hand[1] + 0.2) / 2
    seg_len = math.hypot(target[0] - hand[0] - 0.5, target[1] - hand[1] + 0.2) + 0.3
    ang = math.atan2(target[1] - hand[1] + 0.2, target[0] - hand[0] - 0.5)
    out.append(box(f"{tag}-cone", a, b, [x0 + mx, my, z], [seg_len, 1.35, 1.35],
                   "#FEF08A", pos2=[x1 + mx, my, z], opacity=0.32,
                   rotation=[0, 0, ang]))
    # pale light pool + the shadow disc they step on, inside it
    out.append(box(f"{tag}-pool", a, b, [x0 + target[0], 0.2, z], [3.4, 0.08, 2.7],
                   "#FEF3C7", pos2=[x1 + target[0], 0.2, z], opacity=0.9,
                   emissive="#FDE68A"))
    out.append(box(f"{tag}-shadow", a, b, [x0 + target[0] + 0.35, 0.26, z],
                   [3.3, 0.12, 2.6], "#030712",
                   pos2=[x1 + target[0] + 0.35, 0.26, z], opacity=0.95))
    return out


def floodlight_fx(a, b):
    """Sideways floodlight on a background pole at far left (never overlaps
    actor heads): dark housing, emissive lens, yoke, and a translucent
    angled beam cone washing down-right to the stretched shadow strips."""
    import math
    hx, hy, hz = -4.9, 8.3, -3.2
    tx, ty = 1.5, 0.2
    ang = math.atan2(ty - hy, tx - hx)
    length = math.hypot(tx - hx, ty - hy)
    fx = [box("flood-pole", a, b, [hx, 4.15, hz], [0.45, 8.3, 0.45], "#1F2937"),
          box("flood-base", a, b, [hx, 0.5, hz], [1.6, 1.0, 1.6], "#374151"),
          box("flood-yoke", a, b, [hx + 0.35, hy - 0.85, hz], [0.3, 1.1, 0.3], "#111827"),
          # housing (dark shell) + lens (emissive) tilted down toward road
          box("flood-housing", a, b, [hx + 0.55, hy, hz], [1.15, 2.0, 2.3], "#111827",
              rotation=[0, 0, -0.62]),
          box("flood-lens", a, b, [hx + 1.12, hy - 0.38, hz], [0.28, 1.65, 1.95],
              "#FEF9C3", emissive="#FDE047", rotation=[0, 0, -0.62]),
          box("flood-hood", a, b, [hx + 0.95, hy + 0.72, hz], [1.5, 0.22, 2.4],
              "#374151", rotation=[0, 0, -0.62])]
    # beam: two widening translucent segments housing -> ground
    for i, (t0, t1, w) in enumerate([(0.04, 0.52, 1.9), (0.48, 1.0, 3.1)]):
        mx = hx + 1.1 + (tx - hx - 1.1) * (t0 + t1) / 2
        my = hy - 0.4 + (ty - hy + 0.4) * (t0 + t1) / 2
        seg = length * (t1 - t0) + 0.3
        fx.append(box(f"flood-beam{i}", a, b, [mx, my, hz + 0.7], [seg, w, w * 0.85],
                      "#FEF08A", opacity=0.3,
                      rotation=[0, 0, ang]))
    return fx


def scenes(T):
    B, END = T.B, T.END
    S2, S3, S4 = B["b3"] - 1, B["b4"] - 1, B["b5"] - 1
    S5, S6, S7 = B["b6"] - 1, B["b7"] - 1, B["b8"] - 1
    S8, S9 = B["b9"] - 1, B["b11"] - 1
    return [
        {   # HOOK frozen crosswalk, tiny noon shadows
            "id": "hook", "location": "crossroads", "startFrame": 0, "endFrame": S2,
            "cameraShots": cover(0, S2, [lambda a, b: cam(a, b, 0, 19, static=True)]),
            "characters": {
                "woman": [kf(0, [-4.5, 0.16, 0.5], 0.3, "idle", "panic", bubble="11:59"),
                          kf(S2, [-4.5, 0.16, 0.5], 0.3, "idle", "panic")],
                "prisoner": hold(0, S2, [0, 0.16, 0.5], 0, "idle", "deadpan"),
                "man": hold(0, S2, [4.5, 0.16, 0.5], -0.3, "idle", "shocked"),
            },
            "fx": slab_fx(0, S2) + [shadow_disc("sh1", 0, S2, -4.5),
                   shadow_disc("sh2", 0, S2, 0), shadow_disc("sh3", 0, S2, 4.5)],
        },
        {   # prisoner tries step, stuck in yard
            "id": "yard_intro", "location": "crossroads", "startFrame": S2, "endFrame": S3,
            "cameraShots": cover(S2, S3, [lambda a, b: cam(a, b, 0, 18, 3.8)]),
            "characters": {
                "prisoner": [kf(S2, [0, 0, 0.5], HALF, "walk", "panic"),
                             kf(S3, [0.6, 0, 0.5], HALF, "idle", "panic")],
                "guard1": hold(S2, S3, [-5.2, 0, 0.2], 0.5, "point", "cool"),
                "guard2": hold(S2, S3, [5.1, 0, 0.2], -0.5, "idle", "cool"),
            },
            "fx": prison_fx(S2, S3) + [shadow("shp", S2, S3, 0.3, w=2.3),
                   shadow("shg1", S2, S3, -5.2, z=0.2, w=2.3),
                   shadow("shg2", S2, S3, 5.1, z=0.2, w=2.3)],
        },
        {   # floodlights stretch shadows: background floodlight far left
            # with housing+lens+beam, two separated shadow lanes on pale
            # pavement, people walk right along their own stretched shadow
            "id": "flood", "location": "crossroads", "startFrame": S3, "endFrame": S4,
            "cameraShots": cover(S3, S4, [lambda a, b: cam(a, b, 0, 21, 3.8)]),
            "characters": {
                "woman": [kf(S3, [-2.6, 0.16, 2.1], HALF, "walk", "smile"),
                          kf(S4, [0.8, 0.16, 2.1], HALF, "walk", "smile")],
                "man": [kf(S3, [1.8, 0.16, -1.5], HALF, "walk", "smile"),
                        kf(S4, [4.9, 0.16, -1.5], HALF, "walk", "smile")],
            },
            "fx": slab_fx(S3, S4, z=0.3, depth=8.0) + floodlight_fx(S3, S4) + [
                   box("longsh1", S3, S4, [0.9, 0.21, 2.1], [12.5, 0.1, 2.1], "#030712", opacity=0.95),
                   box("longsh2", S3, S4, [1.4, 0.21, -1.5], [11.5, 0.1, 2.1], "#030712", opacity=0.95)],
        },
        {   # cloudy lockdown: white/grey cloud cluster fully in frame,
            # sky grey, pale pavement with NO shadow discs, everyone frozen
            "id": "cloud", "location": "crossroads", "skyColor": "#6B7280",
            "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, 0, 19, 4.4)]),
            "characters": {
                "woman": hold(S4, S5, [-4.5, 0.16, 0.5], 0.3, "idle", "panic"),
                "man": hold(S4, S5, [0, 0.16, 0.5], 0, "idle", "shocked"),
                "guard1": hold(S4, S5, [4.5, 0.16, 0.5], -0.3, "idle", "panic"),
            },
            "fx": slab_fx(S4, S5) + cloud_fx(S4, S5),
        },
        {   # pocket spotlights: held torches in pointing hands, visible
            # light cones down to shadow discs ahead of their feet
            "id": "spot", "location": "crossroads", "startFrame": S5, "endFrame": S6,
            "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, 0, 19)]),
            "characters": {
                "woman": [kf(S5, [-4.6, 0.16, 0.5], HALF, "point", "smile"),
                          kf(S6, [-3.0, 0.16, 0.5], HALF, "point", "smile")],
                "man": [kf(S5, [1.4, 0.16, 0.5], HALF, "point", "smile"),
                        kf(S6, [3.0, 0.16, 0.5], HALF, "point", "smile")],
            },
            "fx": slab_fx(S5, S6) + spotlight_fx(S5, S6, "spot1", -4.6, -3.0)
                  + spotlight_fx(S5, S6, "spot2", 1.4, 3.0),
        },
        {   # prison noon lamps overhead
            "id": "prison", "location": "crossroads", "startFrame": S6, "endFrame": S7,
            "cameraShots": cover(S6, S7, [lambda a, b: cam(a, b, 0, 18, 3.8)]),
            "characters": {
                "prisoner": hold(S6, S7, [0, 0, 0.5], 0, "idle", "deadpan"),
                "guard1": hold(S6, S7, [-5.2, 0, 0.2], 0.5, "point", "laugh"),
                "guard2": hold(S6, S7, [5.1, 0, 0.2], -0.5, "celebrate", "laugh"),
            },
            "fx": prison_fx(S6, S7) + [shadow("shp", S6, S7, 0, w=2.3)],
        },
        {   # guards forget calendar: prisoner looks up
            "id": "calendar", "location": "crossroads", "startFrame": S7, "endFrame": S8,
            "cameraShots": cover(S7, S8, [lambda a, b: cam(a, b, 0, 18, 3.8)]),
            "characters": {
                "prisoner": [kf(S7, [0, 0, 0.5], 0, "point", "cool", bubble="Tuesday..."),
                             kf(S8, [0, 0, 0.5], 0, "point", "cool")],
                "guard1": hold(S7, S8, [-5.2, 0, 0.2], 0.5, "celebrate", "laugh"),
                "guard2": hold(S7, S8, [5.1, 0, 0.2], -0.5, "dance", "laugh"),
            },
            "fx": prison_fx(S7, S8) + [shadow("shp", S7, S8, 0, w=2.3)],
        },
        {   # ECLIPSE payoff: black disc + corona ring high in dark sky,
            # prisoner walks out through the gate toward camera, guards stay in
            "id": "eclipse", "location": "crossroads", "isNight": True, "blackout": True,
            "skyColor": "#0B1120", "startFrame": S8, "endFrame": S9,
            "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, 0, 19, 4.2)]),
            "characters": {
                "prisoner": [kf(S8, [0, 0, -0.6], 0, "idle", "cool", bubble="My shadow. Everywhere."),
                             kf(B["b10"], [0, 0, -0.6], 0, "walk", "cool"),
                             kf(S9 - 40, [0.6, 0, 5.8], 0, "walk", "cool"),
                             kf(S9, [0.6, 0, 5.8], 0, "idle", "cool")],
                "guard1": hold(S8, S9, [-5.0, 0, -1.6], 0.5, "idle", "shocked"),
                "guard2": hold(S8, S9, [5.1, 0, -1.6], -0.5, "idle", "shocked"),
            },
            "fx": prison_fx(S8, S9, dark=True, lamp_on=False) + [
                   box("bigshadow", S8, S9, [0, 0.24, 0.8], [18, 0.08, 8.5], "#030712", opacity=0.88),
                   {"id": "corona", "shape": "ring", "radius": 2.15, "tube": 0.34,
                    "color": "#FEF9C3", "emissive": "#FDE68A", "emissiveIntensity": 1.6,
                    "keyframes": [{"frame": S8, "position": [4.2, 11.8, -9]},
                                  {"frame": S9, "position": [4.2, 11.8, -9]}]},
                   {"id": "eclipsed-sun", "shape": "sphere", "radius": 1.85, "color": "#000000",
                    "keyframes": [{"frame": S8, "position": [4.2, 11.8, -8.6]},
                                  {"frame": S9, "position": [4.2, 11.8, -8.6]}]}],
        },
        {   # LOOP mirror hook
            "id": "loop", "location": "crossroads", "startFrame": S9, "endFrame": END,
            "cameraShots": cover(S9, END, [lambda a, b: cam(a, b, 0, 19, static=True)]),
            "characters": {
                "woman": [kf(S9, [-4.5, 0.16, 0.5], 0.3, "idle", "panic", bubble="11:59"),
                          kf(END, [-4.5, 0.16, 0.5], 0.3, "idle", "panic")],
                "prisoner": hold(S9, END, [0, 0.16, 0.5], 0, "idle", "deadpan"),
                "man": hold(S9, END, [4.5, 0.16, 0.5], -0.3, "idle", "shocked"),
            },
            "fx": slab_fx(S9, END) + [shadow_disc("sh1", S9, END, -4.5),
                   shadow_disc("sh2", S9, END, 0), shadow_disc("sh3", S9, END, 4.5)],
        },
    ]
