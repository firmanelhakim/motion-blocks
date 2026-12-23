"""HOW DO MAGNETS PUSH WITHOUT TOUCHING? - Science seven, Thu 7 Jan.

HOOK PUSH camera arm: manual shot() opener aimed at the repelling magnets
(push 2.5 over 2.0 s, fov 42, shocked hero at frame edge; camera starts
further back than close_up dist 8.5 so both whole magnets + hero fit),
then
cover(target_sec=1.9) close -> medium -> consequence-wide.
Frame 1: two giant vertical bar magnets midair, red N poles facing across a
gap with emissive field arcs, hero straining beside them, "NOT TOUCHING?!"
bubble. The flip is staged as a cut (fx rotation is fixed): the N-down
magnet parks off-screen in one frame and an S-down magnet appears, then
snaps down to touch. No actor ever translates under a non-walk anim.
Duration: fixed script at default speed measured 30.5 s (< 35 s floor), so
b2-b11 use speed 0.95 + 0.20 s pauses (b1 stays 1.18, hook ends frame 58);
wording unchanged. Measured 35.32 s / 1060 frames.
"""
import math

from shorts.scene import HALF, OFF, close_up, cover as _cover, hold, kf, medium, shot  # noqa: F401


def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=1.9)


TITLE = "HOW DO MAGNETS PUSH WITHOUT TOUCHING?"

BEATS = [
    {"id": "b1", "text": "How do magnets push without touching?", "pause": 0.10},
    {"id": "b2", "text": "Nothing is between them. Something still shoves back.", "pause": 0.10},
    {"id": "b3", "text": "Every magnet carries an invisible field around it.", "pause": 0.10},
    {"id": "b4", "text": "Think of it as invisible arms reaching through space.", "pause": 0.10},
    {"id": "b4b", "text": "You cannot see the arms, but you can feel them push.", "pause": 0.10},
    {"id": "b5", "text": "Push two north poles together, and the arms fight back.", "pause": 0.10},
    {"id": "b6", "text": "Flip one around. North meets south, and they snap together.", "pause": 0.10},
    {"id": "b7", "text": "The field even works through paper, wood, and your hand.", "pause": 0.10},
    {"id": "b7b", "text": "That is how a magnet can move a paperclip through a table.", "pause": 0.10},
    {"id": "b8", "text": "Earth itself is a giant magnet. That is why compasses point north.", "pause": 0.10},
    {"id": "b9", "text": "So the push was never empty space. It was the field.", "pause": 0.10},
    {"id": "b10", "text": "Invisible, silent, and strong enough to hold your fridge shut.", "pause": 0.10},
    {"id": "b11", "text": "Which is why two magnets always...", "pause": 0.30},
]

MUSIC = {"file": "music/comet-hits.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b5.end", "b6+0.4")]}

SFX = [("b1", "pop", {"f": 600}), ("b2+0.8", "whoosh"), ("b3+0.4", "sparkle"),
       ("b4+0.4", "swish"), ("b5+0.6", "thud"), ("b6+1.2", "impact"),
       ("b7+0.4", "pop", {"f": 550}), ("b8+0.4", "sparkle"),
       ("b9+0.4", "reveal"), ("b10+0.8", "pop", {"f": 650}),
       ("b11+0.5", "twist")]

CAST = {
    "hero": {"extends": "teen_girl", "skin": "light",
             "hair": {"style": "wavyLong", "color": "pink"},
             "top": {"style": "hoodie", "color": "teal", "secondary": "white"},
             "bottom": {"style": "jeans", "color": "denim"},
             "shoes": {"style": "sneakers", "color": "white", "sole": "white"}},
    "nerd": {"extends": "nerd", "hair": {"style": "sidePart", "color": "darkBrown"},
             "top": {"style": "vest", "color": "royal", "secondary": "white"}},
}

RED, BLUE, WHITE = "#DC2626", "#2563EB", "#F8FAFC"


def _letter(tag, ch, cx, cy, z, path):
    """Blocky white N or S on a magnet face, tracking the magnet path.
    path = [(frame, centre_pos), ...]; letter centre offset is (cx, cy)."""
    if ch == "N":
        strokes = [(-0.24, 0, 0.15, 0.78, 0), (0.24, 0, 0.15, 0.78, 0),
                   (0, 0, 0.15, 0.95, 0.55)]
    else:  # S from five segments
        strokes = [(0, 0.33, 0.55, 0.15, 0), (-0.20, 0.17, 0.15, 0.34, 0),
                   (0, 0, 0.55, 0.15, 0), (0.20, -0.17, 0.15, 0.34, 0),
                   (0, -0.33, 0.55, 0.15, 0)]
    out = []
    for i, (dx, dy, w, h, rz) in enumerate(strokes):
        d = {"id": f"{tag}-{ch}{i}", "shape": "box", "size": [w, h, 0.1],
             "color": WHITE, "emissive": WHITE, "emissiveIntensity": 0.35,
             "keyframes": [{"frame": f, "position": [p[0] + cx + dx, p[1] + cy + dy, z]}
                           for f, p in path]}
        if rz:
            d["rotation"] = [0, 0, rz]
        out.append(d)
    return out


def magnet(tag, path, north_up=True, length=2.6, width=1.5):
    """Vertical bar magnet: red N half + blue S half, silver-white end caps,
    N/S letters on the front face. path = [(frame, [x, y, z] centre), ...]."""
    half = length / 2
    top_c, bot_c = (RED, BLUE) if north_up else (BLUE, RED)
    top_ch, bot_ch = ("N", "S") if north_up else ("S", "N")
    z = path[0][1][2]
    front = z + width * 0.38 + 0.06
    fx = []
    for name, dy, col in [("top", half / 2, top_c), ("bot", -half / 2, bot_c)]:
        fx.append({"id": f"{tag}-{name}", "shape": "box",
                   "size": [width, half, width * 0.76], "color": col,
                   "roughness": 0.35,
                   "keyframes": [{"frame": f, "position": [p[0], p[1] + dy, p[2]]}
                                 for f, p in path]})
    for name, dy in [("capT", half - 0.11), ("capB", -half + 0.11)]:
        fx.append({"id": f"{tag}-{name}", "shape": "box",
                   "size": [width + 0.08, 0.22, width * 0.76 + 0.08],
                   "color": "#E5E7EB", "roughness": 0.25,
                   "keyframes": [{"frame": f, "position": [p[0], p[1] + dy, p[2]]}
                                 for f, p in path]})
    fx += _letter(tag, top_ch, 0, half / 2, front, path)
    fx += _letter(tag, bot_ch, 0, -half / 2, front, path)
    return fx


def field_arcs(tag, a, b, cx, cy, z, radii=(0.75, 1.15), park=False):
    """Emissive half-rings bulging left and right from the gap between poles."""
    out = []
    for i, r in enumerate(radii):
        for side, rz in [("L", HALF), ("R", -HALF)]:
            out.append({"id": f"{tag}-arc{i}{side}", "shape": "ring",
                        "radius": r, "tube": 0.06, "arc": math.pi,
                        "color": "#A5F3FC", "emissive": "#22D3EE",
                        "emissiveIntensity": 1.1, "rotation": [0, 0, rz],
                        "keyframes": [{"frame": a, "position": [cx, cy, z]},
                                      {"frame": b, "position": [cx, cy, z]}]
                                     + ([{"frame": b + 1, "position": [cx, -80, z]}]
                                        if park else [])})
    return out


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


HERO_HOOK = [-1.0, 0, 0.6]
MAG_X, MAG_Z = 1.15, -1.3
LOW_Y, UP_Y = 1.9, 6.3          # centres; gap between facing N poles = 1.8
GAP_Y = (LOW_Y + 1.3 + UP_Y - 1.3) / 2   # 4.1


def hook_scene(a, b, scene_id, bubble=True):
    """Opening (and loop mirror): repelling magnets pulse apart, hero strains
    in place (celebrate lean, no translation), HOOK PUSH camera."""
    mid = a + (b - a) // 2
    low = [(a, [MAG_X, LOW_Y, MAG_Z]), (mid, [MAG_X, LOW_Y - 0.28, MAG_Z]),
           (b, [MAG_X, LOW_Y, MAG_Z])]
    up = [(a, [MAG_X, UP_Y, MAG_Z]), (mid, [MAG_X, UP_Y + 0.28, MAG_Z]),
          (b, [MAG_X, UP_Y, MAG_Z])]
    hero = [kf(a, HERO_HOOK, 0.35, "celebrate", "shocked", rz=-0.14,
               bubble="NOT TOUCHING?!" if bubble else None),
            kf(min(a + 55, b - 1), HERO_HOOK, 0.35, "celebrate", "shocked", rz=-0.14),
            kf(b, HERO_HOOK, 0.35, "celebrate", "shocked", rz=-0.14)]
    push_end = min(a + 60, b - 45) if b - a > 75 else a + 30
    shots = [shot(a, push_end, [-0.1, 4.7, 10.2], [-0.1, 4.55, 7.7],
                  [-0.1, 3.95, -1.0], [-0.1, 3.95, -1.0], 42)]
    if b - push_end >= 30:
        shots += cover(push_end, b, [
            lambda x, y: shot(x, y, [0.6, 5.6, 15.5], [0.6, 5.4, 14.2],
                              [0.6, 4.2, -0.5], [0.6, 4.2, -0.5], 50),
            lambda x, y: medium(x, y, [0.2, 0, -0.4], dist=12)])
    return {
        "id": scene_id, "location": "classroom",
        "boardText": [],
        "startFrame": a, "endFrame": b, "cameraShots": shots,
        "characters": {
            "hero": hero,
            "nerd": hold(a, b, [4.0, 0, -1.8], -0.4, "point", "shocked"),
        },
        "fx": magnet("low", low, north_up=True)
              + magnet("up", up, north_up=False)
              + field_arcs("hook", a, b, MAG_X, GAP_Y, MAG_Z + 0.65),
    }


def wide_class(x, y):
    return shot(x, y, [0, 7.4, 23], [0, 7.4, 23], [0, 4.8, -1], [0, 4.8, -1], 58)


def scenes(T):
    B, END = T.B, T.END
    S2 = B["b3"] - 1     # field
    S3 = B["b5"] - 1     # fight + flip
    S4 = B["b7"] - 1     # through table
    S5 = B["b8"] - 1     # compass / Earth
    S6 = B["b9"] - 1     # fridge
    S7 = B["b11"] - 1    # loop
    HERO = [-3.9, 0, -1.6]
    NERD = [3.9, 0, -1.6]
    out = [hook_scene(0, S2, "hook")]

    # FIELD (b3-b4): one giant magnet, full field rings + ghost arms --------
    a, b = S2, S3
    fx = magnet("solo", [(a, [0, 4.3, -1.2]), (b, [0, 4.3, -1.2])], north_up=True,
                length=3.4, width=1.8)
    for i, r in enumerate((2.5, 3.3)):
        fx.append({"id": f"field-ring{i}", "shape": "ring", "radius": r,
                   "tube": 0.09, "color": "#67E8F9", "emissive": "#06B6D4",
                   "emissiveIntensity": 1.0, "rotation": [0, 0, 0],
                   "keyframes": [{"frame": a, "position": [0, 4.3, -0.4]},
                                 {"frame": b, "position": [0, 4.3, -0.4]}]})
    for side in (-1, 1):   # translucent "invisible arms" reaching out
        fx.append(box(f"ghost-arm{side}", a, b, [side * 2.1, 4.3, -0.2],
                      [2.6, 0.55, 0.55], "#BAE6FD", opacity=0.45,
                      emissive="#7DD3FC"))
        fx.append({"id": f"ghost-hand{side}", "shape": "sphere", "radius": 0.55,
                   "color": "#BAE6FD", "opacity": 0.5, "emissive": "#7DD3FC",
                   "emissiveIntensity": 0.7,
                   "keyframes": [{"frame": a, "position": [side * 3.6, 4.3, -0.2]},
                                 {"frame": b, "position": [side * 3.6, 4.3, -0.2]}]})
    out.append({
        "id": "field", "location": "classroom",
        "boardText": ["INVISIBLE", "FIELD"],
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [lambda x, y: close_up(x, y, HERO),
                                    lambda x, y: medium(x, y, [0, 0, -0.6], dist=15),
                                    wide_class]),
        "characters": {"hero": hold(a, b, HERO, 0.4, "point", "shocked"),
                       "nerd": hold(a, b, NERD, -0.4, "point", "smile")},
        "fx": fx,
    })

    # FIGHT + FLIP (b5-b6): N-N shove, cut-flip, snap together --------------
    a, b, flip = S3, S4, B["b6"] + 18
    low = [(a, [0, LOW_Y, -1.0]), (flip - 1, [0, LOW_Y, -1.0]),
           (b, [0, LOW_Y, -1.0])]
    up_old = [(a, [0, UP_Y, -1.0]), (a + (flip - a) // 2, [0, UP_Y + 0.35, -1.0]),
              (flip - 1, [0, UP_Y, -1.0]), (flip, [0, -80, -1.0]),
              (b, [0, -80, -1.0])]
    snap_y = LOW_Y + 2.6    # centres one bar-length apart = poles touching
    up_new = [(a, [0, -80, -1.0]), (flip - 1, [0, -80, -1.0]),
              (flip, [0, UP_Y, -1.0]), (flip + 16, [0, snap_y, -1.0]),
              (b, [0, snap_y, -1.0])]
    fx = (magnet("flow", low, north_up=True)
          + magnet("fup", up_old, north_up=False)
          + magnet("fup2", up_new, north_up=True)
          + field_arcs("fight", a, flip - 1, 0, GAP_Y, -0.35, park=True))
    fx.append({"id": "snap-ring", "shape": "ring", "radius": 1.5, "tube": 0.12,
               "color": "#FDE047", "emissive": "#F59E0B", "emissiveIntensity": 1.2,
               "rotation": [0, 0, 0],
               "keyframes": [{"frame": a, "position": [0, -80, -0.3]},
                             {"frame": flip + 15, "position": [0, -80, -0.3]},
                             {"frame": flip + 16, "position": [0, LOW_Y + 1.3, -0.3]},
                             {"frame": b, "position": [0, LOW_Y + 1.3, -0.3]}]})
    shots = cover(a, flip, [
                  lambda x, y: shot(x, y, [-0.4, 5.2, 13.8], [-0.4, 5.0, 12.6],
                                    [0, 4.1, -1], [0, 4.1, -1], 46),
                  lambda x, y: close_up(x, y, HERO)]) + [
             shot(flip, b if b - (flip + 45) < 30 else flip + 45,
                  [0.4, 5.2, 13.0], [0.4, 5.0, 12.4],
                  [0, 3.6, -1], [0, 3.6, -1], 46, shake=0.08)]
    if b - (flip + 45) >= 30:
        shots += cover(flip + 45, b, [lambda x, y: medium(x, y, [0, 0, -0.6], dist=12),
                                      wide_class])
    out.append({
        "id": "flip", "location": "classroom",
        "boardText": ["N+N PUSH", "N+S SNAP"],
        "startFrame": a, "endFrame": b, "cameraShots": shots,
        "characters": {
            "hero": [kf(a, HERO, 0.4, "celebrate", "shocked", rz=-0.12),
                     kf(flip, HERO, 0.4, "celebrate", "laugh", rz=0),
                     kf(b, HERO, 0.4, "celebrate", "laugh")],
            "nerd": [kf(a, NERD, -0.4, "point", "shocked"),
                     kf(flip, NERD, -0.4, "celebrate", "laugh"),
                     kf(b, NERD, -0.4, "celebrate", "laugh")],
        },
        "fx": fx,
    })

    # THROUGH THE TABLE (b7): magnet under slab drags paperclips on top ----
    a, b = S4, S5
    slide = [(a, [-1.6, 1.15, -0.6]), (b, [1.6, 1.15, -0.6])]
    fx = magnet("under", slide, north_up=True, length=2.0, width=1.1)
    fx.append(box("table-top", a, b, [0, 2.55, -0.6], [6.4, 0.35, 3.0], "#B45309"))
    for sx in (-2.8, 2.8):
        fx.append(box(f"table-leg{sx}", a, b, [sx, 1.2, -0.6], [0.4, 2.4, 2.4], "#92400E"))
    fx.append(box("paper", a, b, [0, 2.78, -0.6], [4.6, 0.08, 2.2], WHITE))
    for i, dx in enumerate((-0.55, 0.0, 0.55)):
        fx.append({"id": f"clip{i}", "shape": "ring", "radius": 0.3, "tube": 0.08,
                   "color": "#9CA3AF", "roughness": 0.3, "rotation": [HALF, 0, 0],
                   "keyframes": [{"frame": a, "position": [-1.6 + dx, 2.95, -0.6]},
                                 {"frame": b, "position": [1.6 + dx, 2.95, -0.6]}]})
    out.append({
        "id": "through", "location": "classroom",
        "boardText": ["THROUGH", "WOOD + PAPER"],
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [lambda x, y: close_up(x, y, HERO),
                                    lambda x, y: medium(x, y, [0, 0, -0.6], dist=15),
                                    wide_class]),
        "characters": {"hero": hold(a, b, HERO, 0.4, "point", "shocked"),
                       "nerd": hold(a, b, NERD, -0.4, "celebrate", "laugh")},
        "fx": fx,
    })

    # COMPASS + EARTH (b8): street, giant Earth behind, needle points north -
    a, b = S5, S6
    fx = [{"id": "earth", "shape": "sphere", "radius": 4.2, "color": "#2563EB",
           "keyframes": [{"frame": a, "position": [0, 8.2, -8]},
                         {"frame": b, "position": [0, 8.2, -8]}]}]
    for i, (dx, dy, r) in enumerate([(-1.6, 1.2, 1.5), (1.8, 0.4, 1.2), (-0.4, -1.8, 1.1)]):
        fx.append({"id": f"land{i}", "shape": "sphere", "radius": r, "color": "#22C55E",
                   "keyframes": [{"frame": a, "position": [dx, 8.2 + dy, -4.6]},
                                 {"frame": b, "position": [dx, 8.2 + dy, -4.6]}]})
    fx.append(box("compass-base", a, b, [0, 1.5, 0.6], [3.6, 0.4, 3.6], "#F8FAFC"))
    fx.append(box("compass-ped", a, b, [0, 0.65, 0.6], [1.2, 1.3, 1.2], "#374151"))
    fx.append({"id": "compass-rim", "shape": "ring", "radius": 1.55, "tube": 0.16,
               "color": "#F59E0B", "emissive": "#F59E0B", "emissiveIntensity": 0.5,
               "rotation": [HALF, 0, 0],
               "keyframes": [{"frame": a, "position": [0, 1.78, 0.6]},
                             {"frame": b, "position": [0, 1.78, 0.6]}]})
    fx.append(box("needle-n", a, b, [0, 1.85, -0.15], [0.38, 0.16, 1.5], RED,
                  emissive=RED))
    fx.append(box("needle-s", a, b, [0, 1.85, 1.35], [0.38, 0.16, 1.5], BLUE))
    fx += _letter("compass", "N", 0, 0, -1.35, [(a, [0, 2.6, -1.35]), (b, [0, 2.6, -1.35])])
    out.append({
        "id": "compass", "location": "street", "skyColor": "#7DD3FC",
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [lambda x, y: close_up(x, y, HERO),
                                    lambda x, y: medium(x, y, [0, 0, 0.4], dist=12),
                                    lambda x, y: shot(x, y, [0, 7.0, 21], [0, 6.8, 19.5],
                                                      [0, 5.0, -2], [0, 5.0, -2], 56)]),
        "characters": {"hero": hold(a, b, [-4.4, 0, 0.5], 0.4, "point", "shocked"),
                       "nerd": hold(a, b, [4.4, 0, 0.5], -0.4, "point", "smile")},
        "fx": fx,
    })

    # FRIDGE (b9-b10): kitchen, giant fridge held shut by magnets -----------
    a, b = S6, S7
    fx = [box("fridge", a, b, [2.6, 3.6, -2.2], [3.4, 7.2, 2.2], "#E5E7EB"),
          box("fridge-door", a, b, [2.6, 4.9, -1.05], [3.0, 4.4, 0.18], "#F8FAFC"),
          box("fridge-line", a, b, [2.6, 2.6, -1.02], [3.0, 0.14, 0.2], "#9CA3AF"),
          box("fridge-handle", a, b, [1.35, 4.6, -0.85], [0.18, 1.8, 0.18], "#6B7280"),
          box("fridge-note", a, b, [3.1, 5.6, -0.92], [1.5, 1.9, 0.08], "#FEF9C3")]
    for i, (dx, dy, col) in enumerate([(2.5, 6.3, RED), (3.7, 6.3, BLUE),
                                       (3.1, 4.9, "#22C55E")]):
        fx.append({"id": f"fridge-mag{i}", "shape": "sphere", "radius": 0.42,
                   "color": col, "emissive": col, "emissiveIntensity": 0.35,
                   "keyframes": [{"frame": a, "position": [dx, dy, -0.85]},
                                 {"frame": b, "position": [dx, dy, -0.85]}]})
    out.append({
        "id": "fridge", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [lambda x, y: medium(x, y, [2.6, 0, -1.4], dist=11),
                                    lambda x, y: medium(x, y, [0.4, 0, -0.6], dist=14),
                                    lambda x, y: shot(x, y, [0, 7.4, 23], [0, 7.4, 23],
                                                      [0, 4.6, -1], [0, 4.6, -1], 58)]),
        "characters": {"hero": hold(a, b, [-3.6, 0, 0.8], 0.5, "celebrate", "laugh"),
                       "nerd": hold(a, b, [-8.2, 0, 0.8], 0.5, "point", "smile")},
        "fx": fx,
    })

    out.append(hook_scene(S7, END, "loop", bubble=False))
    return out
