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


def _letter(tag, ch, cx, cy, z, path, scale=1.0):
    """White N or S on a magnet face, tracking the magnet path.
    path = [(frame, centre_pos), ...]; letter centre offset is (cx, cy).
    S is two curved torus arcs (fix round 1: the old five straight segments
    read as a digital "5" at phone size)."""
    s = scale
    if ch == "S":
        out = []
        # Top bowl: arc from 40deg sweeping 220deg over the top to centre;
        # bottom bowl: arc from 220deg sweeping 220deg under to centre.
        for i, (dx, dy, rz) in enumerate([(0.02, 0.21, 0.70), (-0.02, -0.21, 3.84)]):
            out.append({"id": f"{tag}-S{i}", "shape": "ring",
                        "radius": 0.21 * s, "tube": 0.082 * s, "arc": 3.84,
                        "color": WHITE, "emissive": WHITE, "emissiveIntensity": 0.35,
                        "rotation": [0, 0, rz],
                        "keyframes": [{"frame": f,
                                       "position": [p[0] + cx + dx * s, p[1] + cy + dy * s, z]}
                                      for f, p in path]})
        return out
    strokes = [(-0.26, 0, 0.16, 0.92, 0), (0.26, 0, 0.16, 0.92, 0),
               (0, 0, 0.16, 1.05, 0.53)]
    out = []
    for i, (dx, dy, w, h, rz) in enumerate(strokes):
        d = {"id": f"{tag}-{ch}{i}", "shape": "box", "size": [w * s, h * s, 0.1],
             "color": WHITE, "emissive": WHITE, "emissiveIntensity": 0.35,
             "keyframes": [{"frame": f, "position": [p[0] + cx + dx * s, p[1] + cy + dy * s, z]}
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
    ls = min(width / 1.5, length / 2.6 * 1.15)
    fx += _letter(tag, top_ch, 0, half / 2, front, path, scale=ls)
    fx += _letter(tag, bot_ch, 0, -half / 2, front, path, scale=ls)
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


HERO_HOOK = [-0.7, 0, 0.2]
MAG_X, MAG_Z = 1.35, -1.2
LOW_Y, UP_Y = 1.9, 6.3          # centres; gap between facing N poles = 1.8
GAP_Y = (LOW_Y + 1.3 + UP_Y - 1.3) / 2   # 4.1
# HOOK PUSH framing (fix round 1: pulled back so hero hands/shoes and the
# field arcs stay inside the frame for the whole push; push 2.5, fov 42).
HOOK_CAM_FAR = [0.1, 4.95, 13.2]
HOOK_CAM_NEAR = [0.1, 4.8, 10.7]
HOOK_TARGET = [0.1, 4.0, -0.6]


def hook_scene(a, b, scene_id, bubble=True, loop=False):
    """Opening (and loop mirror): repelling magnets pulse apart, hero points
    in place (point pose, no translation), HOOK PUSH camera. The loop
    pulls back from the push-end framing to the exact frame-1 framing so
    the last frame echoes frame 1 (fix round 1)."""
    mid = a + (b - a) // 2
    low = [(a, [MAG_X, LOW_Y, MAG_Z]), (mid, [MAG_X, LOW_Y - 0.28, MAG_Z]),
           (b, [MAG_X, LOW_Y, MAG_Z])]
    up = [(a, [MAG_X, UP_Y, MAG_Z]), (mid, [MAG_X, UP_Y + 0.28, MAG_Z]),
          (b, [MAG_X, UP_Y, MAG_Z])]
    hero = [kf(a, HERO_HOOK, 0.75, "point", "shocked", rz=-0.1,
               bubble="NOT TOUCHING?!" if bubble else None),
            kf(min(a + 55, b - 1), HERO_HOOK, 0.75, "point", "shocked", rz=-0.1),
            kf(b, HERO_HOOK, 0.75, "point", "shocked", rz=-0.1)]
    if loop:
        shots = [shot(a, b, HOOK_CAM_NEAR, HOOK_CAM_FAR,
                      HOOK_TARGET, HOOK_TARGET, 42)]
    else:
        push_end = a + 60
        shots = [shot(a, push_end, HOOK_CAM_FAR, HOOK_CAM_NEAR,
                      HOOK_TARGET, HOOK_TARGET, 42),
                 shot(push_end, b, [0.7, 5.8, 18.0], [0.7, 5.6, 17.1],
                      [0.7, 3.9, -0.8], [0.7, 3.9, -0.8], 50)]
    return {
        "id": scene_id, "location": "classroom",
        "boardText": [],
        "startFrame": a, "endFrame": b, "cameraShots": shots,
        "characters": {
            "hero": hero,
            "nerd": hold(a, b, [4.6, 0, -1.8], -0.4, "idle", "shocked"),
        },
        "fx": magnet("low", low, north_up=True)
              + magnet("up", up, north_up=False)
              + field_arcs("hook", a, b, MAG_X, GAP_Y, MAG_Z + 0.65,
                           radii=(0.58, 0.88)),
    }


def scenes(T):
    B, END = T.B, T.END
    S2 = B["b3"] - 1     # field
    S3 = B["b5"] - 1     # fight + flip
    S4 = B["b7"] - 1     # through table
    S5 = B["b8"] - 1     # compass / Earth
    S6 = B["b9"] - 1     # fridge
    S7 = B["b11"] - 1    # loop
    HERO = [-2.95, 0, -2.2]
    NERD = [2.95, 0, -2.2]
    out = [hook_scene(0, S2, "hook")]

    # FIELD (b3-b4): one giant magnet, full field rings + ghost arms --------
    # Fix round 1: magnet/rings lowered and ghost hands pulled in/down so
    # nothing sits over a face and the (lifted) board text stays clear.
    a, b = S2, S3
    fx = magnet("solo", [(a, [0, 3.6, -1.2]), (b, [0, 3.6, -1.2])], north_up=True,
                length=3.4, width=1.8)
    for i, r in enumerate((1.8, 2.25)):
        fx.append({"id": f"field-ring{i}", "shape": "ring", "radius": r,
                   "tube": 0.09, "color": "#67E8F9", "emissive": "#06B6D4",
                   "emissiveIntensity": 1.0, "rotation": [0, 0, 0],
                   "keyframes": [{"frame": a, "position": [0, 3.6, -0.35]},
                                 {"frame": b, "position": [0, 3.6, -0.35]}]})
    for side in (-1, 1):   # translucent "invisible arms" reaching out
        fx.append(box(f"ghost-arm{side}", a, b, [side * 1.55, 3.6, -0.2],
                      [1.8, 0.5, 0.5], "#BAE6FD", opacity=0.4,
                      emissive="#7DD3FC"))
        fx.append({"id": f"ghost-hand{side}", "shape": "sphere", "radius": 0.4,
                   "color": "#BAE6FD", "opacity": 0.5, "emissive": "#7DD3FC",
                   "emissiveIntensity": 0.7,
                   "keyframes": [{"frame": a, "position": [side * 2.35, 3.6, -0.2]},
                                 {"frame": b, "position": [side * 2.35, 3.6, -0.2]}]})
    out.append({
        "id": "field", "location": "classroom",
        # Trailing empty line lifts the text above magnet/rings/heads.
        "boardText": ["INVISIBLE", "FIELD", "", ""],
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [
            lambda x, y: close_up(x, y, HERO),
            lambda x, y: medium(x, y, [0, 0, -1.0], dist=16.5),
            lambda x, y: shot(x, y, [0, 5.8, 19.0], [0, 5.6, 18.1],
                              [0, 4.1, -1], [0, 4.1, -1], 42),
            lambda x, y: close_up(x, y, NERD)]),
        "characters": {"hero": hold(a, b, HERO, 0.4, "wave", "shocked"),
                       "nerd": hold(a, b, NERD, -0.4, "point", "smile")},
        "fx": fx,
    })

    # FIGHT + FLIP (b5-b6): N-N shove, cut-flip, snap together --------------
    # Fix round 1: shorter, raised magnets (pair bottom well above the
    # caption, top clear of the lifted board text), actors pulled in so
    # both stay whole in the fight and snap shots.
    a, b, flip = S3, S4, B["b6"] + 18
    FH, FN = [-2.7, 0, -2.2], [2.7, 0, -2.2]
    FLOW_Y, FUP_Y, FLEN = 2.05, 4.95, 1.9
    low = [(a, [0, FLOW_Y, -1.0]), (flip - 1, [0, FLOW_Y, -1.0]),
           (b, [0, FLOW_Y, -1.0])]
    up_old = [(a, [0, FUP_Y, -1.0]), (a + (flip - a) // 2, [0, FUP_Y + 0.3, -1.0]),
              (flip - 1, [0, FUP_Y, -1.0]), (flip, [0, -80, -1.0]),
              (b, [0, -80, -1.0])]
    snap_y = FLOW_Y + FLEN  # centres one bar-length apart = poles touching
    up_new = [(a, [0, -80, -1.0]), (flip - 1, [0, -80, -1.0]),
              (flip, [0, FUP_Y, -1.0]), (flip + 16, [0, snap_y, -1.0]),
              (b, [0, snap_y, -1.0])]
    fx = (magnet("flow", low, north_up=True, length=FLEN, width=1.6)
          + magnet("fup", up_old, north_up=False, length=FLEN, width=1.6)
          + magnet("fup2", up_new, north_up=True, length=FLEN, width=1.6)
          + field_arcs("fight", a, flip - 1, 0, 3.5, -0.35,
                       radii=(0.55, 0.85), park=True))
    fx.append({"id": "snap-ring", "shape": "ring", "radius": 1.05, "tube": 0.1,
               "color": "#FDE047", "emissive": "#F59E0B", "emissiveIntensity": 1.2,
               "rotation": [0, 0, 0],
               "keyframes": [{"frame": a, "position": [0, -80, -0.3]},
                             {"frame": flip + 15, "position": [0, -80, -0.3]},
                             {"frame": flip + 16, "position": [0, FLOW_Y + 0.95, -0.3]},
                             {"frame": b, "position": [0, FLOW_Y + 0.95, -0.3]}]})
    shots = cover(a, flip, [
                  lambda x, y: shot(x, y, [0, 5.2, 14.8], [0, 5.0, 13.9],
                                    [0, 3.35, -1], [0, 3.35, -1], 46),
                  lambda x, y: close_up(x, y, FH)]) + [
             shot(flip, b, [0, 5.0, 14.6], [0, 4.8, 13.9],
                  [0, 3.25, -1], [0, 3.25, -1], 46, shake=0.08)]
    out.append({
        "id": "flip", "location": "classroom",
        "boardText": ["N+N PUSH", "N+S SNAP", "", ""],
        "startFrame": a, "endFrame": b, "cameraShots": shots,
        "characters": {
            "hero": [kf(a, FH, 0.4, "idle", "shocked", rz=-0.08),
                     kf(flip, FH, 0.4, "wave", "laugh", rz=0),
                     kf(b, FH, 0.4, "wave", "laugh")],
            "nerd": [kf(a, FN, -0.4, "point", "shocked"),
                     kf(flip, FN, -0.4, "point", "laugh"),
                     kf(b, FN, -0.4, "point", "laugh")],
        },
        "fx": fx,
    })

    # THROUGH THE TABLE (b7): magnet under slab drags paperclips on top ----
    # Fix round 1: table/clips/under-magnet in frame from the first shot,
    # paperclips built as nested-U outlines (not grey rings), open post
    # legs so the under-table slide is never hidden, hand gripping magnet.
    a, b = S4, S5
    TH, TN = [-2.6, 0, -2.7], [2.6, 0, -2.7]
    slide = [(a, [-1.6, 1.6, -0.4]), (b, [1.6, 1.6, -0.4])]
    fx = magnet("under", slide, north_up=True, length=1.9, width=1.15)
    fx.append({"id": "under-hand", "shape": "sphere", "radius": 0.37,
               "color": "#F2C29B", "roughness": 0.6,
               "keyframes": [{"frame": a, "position": [-1.6, 0.52, 0.22]},
                             {"frame": b, "position": [1.6, 0.52, 0.22]}]})
    fx.append(box("under-sleeve", a, b, [-1.6, 0.18, 0.3], [0.58, 0.5, 0.58],
                  "#14B8A6", pos2=[1.6, 0.18, 0.3]))
    fx.append(box("table-top", a, b, [0, 2.9, -0.4], [6.4, 0.4, 3.2], "#B45309"))
    for sx in (-2.9, 2.9):
        for sz in (-1.7, 0.9):
            fx.append(box(f"table-leg{sx}-{sz}", a, b, [sx, 1.35, sz],
                          [0.4, 2.7, 0.4], "#92400E"))
    fx.append(box("paper", a, b, [0, 3.15, -0.4], [5.0, 0.09, 2.4], "#FEF9C3"))
    # Paperclip = outer U + inner U of thin silver rails lying on the paper.
    clip_parts = [(-0.32, 0, 0.15, 1.67), (0.32, 0, 0.15, 1.67),
                  (0, -0.83, 0.79, 0.15),
                  (-0.16, 0.07, 0.13, 1.16), (0.16, 0.07, 0.13, 1.16),
                  (0, 0.65, 0.45, 0.13)]
    for i, dx in enumerate((-0.88, 0.0, 0.88)):
        for j, (px, pz, w, d) in enumerate(clip_parts):
            fx.append({"id": f"clip{i}-{j}", "shape": "box",
                       "size": [w, 0.11, d], "color": "#94A3B8",
                       "roughness": 0.25, "emissive": "#475569",
                       "emissiveIntensity": 0.4,
                       "keyframes": [
                           {"frame": a, "position": [-1.6 + dx + px, 3.29, -0.15 + pz]},
                           {"frame": b, "position": [1.6 + dx + px, 3.29, -0.15 + pz]}]})
    out.append({
        "id": "through", "location": "classroom",
        "boardText": ["THROUGH", "WOOD + PAPER", ""],
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [
            lambda x, y: shot(x, y, [0, 6.6, 13.4], [0, 6.3, 12.7],
                              [0, 2.9, -0.4], [0, 2.9, -0.4], 48),
            lambda x, y: shot(x, y, [0, 5.8, 16.8], [0, 5.6, 15.9],
                              [0, 3.8, -0.8], [0, 3.8, -0.8], 50),
            lambda x, y: shot(x, y, [3.8, 6.2, 15.8], [3.4, 6.0, 15.0],
                              [-0.2, 3.6, -0.8], [-0.2, 3.6, -0.8], 50)]),
        "characters": {"hero": hold(a, b, TH, 0.4, "idle", "shocked"),
                       "nerd": hold(a, b, TN, -0.4, "idle", "laugh")},
        "fx": fx,
    })

    # COMPASS + EARTH (b8): street, Earth high in the sky, vertical dial ---
    # Fix round 1: Earth lifted clear of the street trees (it read as a
    # tree canopy), dial faces the camera with the red north needle
    # pointing up to an N plaque on the dial itself, well above captions.
    a, b = S5, S6
    EX, EY, EZ, ER = -3.4, 11.3, -16.0, 3.6
    fx = [{"id": "earth", "shape": "sphere", "radius": ER, "color": "#2563EB",
           "keyframes": [{"frame": a, "position": [EX, EY, EZ]},
                         {"frame": b, "position": [EX, EY, EZ]}]}]
    for i, (dx, dy, r, col) in enumerate([
            (-1.4, 1.0, 1.15, "#22C55E"), (1.5, 0.2, 0.95, "#22C55E"),
            (-0.2, -1.6, 0.9, "#16A34A"), (0.9, 1.7, 0.7, "#22C55E"),
            (-2.2, -0.6, 0.55, WHITE), (1.9, -1.2, 0.5, WHITE)]):
        lz = EZ + math.sqrt(max(0.1, ER * ER - dx * dx - dy * dy)) - r * 0.55
        fx.append({"id": f"land{i}", "shape": "sphere", "radius": r, "color": col,
                   "keyframes": [{"frame": a, "position": [EX + dx, EY + dy, lz]},
                                 {"frame": b, "position": [EX + dx, EY + dy, lz]}]})
    fx.append({"id": "earth-field", "shape": "ring", "radius": 4.4, "tube": 0.09,
               "arc": 4.2, "color": "#A5F3FC", "emissive": "#22D3EE",
               "emissiveIntensity": 0.9, "rotation": [0, 0, 0.45],
               "keyframes": [{"frame": a, "position": [EX, EY, EZ + 0.8]},
                             {"frame": b, "position": [EX, EY, EZ + 0.8]}]})
    fx.append(box("compass-ped", a, b, [0, 0.8, 0], [1.4, 1.6, 1.4], "#374151"))
    fx.append(box("compass-dial", a, b, [0, 3.9, 0], [4.0, 4.0, 0.4], "#1E3A5F"))
    fx.append({"id": "compass-rim", "shape": "ring", "radius": 1.72, "tube": 0.17,
               "color": "#F59E0B", "emissive": "#F59E0B", "emissiveIntensity": 0.5,
               "rotation": [0, 0, 0],
               "keyframes": [{"frame": a, "position": [0, 3.9, 0.28]},
                             {"frame": b, "position": [0, 3.9, 0.28]}]})
    for sx in (-1, 1):   # E/W tick marks on the dial face
        fx.append(box(f"compass-tick{sx}", a, b, [sx * 1.45, 3.9, 0.3],
                      [0.4, 0.13, 0.1], WHITE))
    fx.append(box("needle-n", a, b, [0, 4.68, 0.38], [0.44, 1.55, 0.16], RED,
                  emissive=RED))
    fx.append({"id": "needle-tip", "shape": "facet", "radius": 0.34, "detail": 0,
               "color": RED, "emissive": RED, "emissiveIntensity": 0.9,
               "keyframes": [{"frame": a, "position": [0, 5.55, 0.38]},
                             {"frame": b, "position": [0, 5.55, 0.38]}]})
    fx.append(box("needle-s", a, b, [0, 3.12, 0.38], [0.44, 1.55, 0.16], BLUE,
                  emissive=BLUE))
    fx.append({"id": "needle-hub", "shape": "sphere", "radius": 0.3,
               "color": "#F59E0B", "emissive": "#F59E0B", "emissiveIntensity": 0.5,
               "keyframes": [{"frame": a, "position": [0, 3.9, 0.45]},
                             {"frame": b, "position": [0, 3.9, 0.45]}]})
    fx.append(box("compass-n-plaque", a, b, [0, 6.45, 0.05], [1.35, 1.15, 0.3],
                  "#B45309"))
    fx += _letter("compass", "N", 0, 0, 0.28,
                  [(a, [0, 6.45, 0.28]), (b, [0, 6.45, 0.28])], scale=1.1)
    fx.append(box("compass-s-plaque", a, b, [0, 1.32, 0.72], [1.0, 0.92, 0.15],
                  "#B45309"))
    fx += _letter("compass-s", "S", 0, 0, 0.85,
                  [(a, [0, 1.32, 0.85]), (b, [0, 1.32, 0.85])], scale=0.72)
    out.append({
        "id": "compass", "location": "street", "skyColor": "#7DD3FC",
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [
            lambda x, y: shot(x, y, [0, 5.0, 9.9], [0, 4.85, 9.3],
                              [0, 4.05, 0], [0, 4.05, 0], 46),
            lambda x, y: shot(x, y, [0, 6.2, 19.3], [0, 6.0, 18.4],
                              [0, 4.3, -0.5], [0, 4.3, -0.5], 50)]),
        "characters": {"hero": hold(a, b, [-3.9, 0, 0.2], 0.4, "idle", "shocked"),
                       "nerd": hold(a, b, [3.9, 0, 0.2], -0.4, "idle", "smile")},
        "fx": fx,
    })

    # FRIDGE (b9-b10): kitchen, giant fridge held shut by magnets -----------
    # Fix round 1: hero left of the fridge, nerd right of it, both whole
    # in every shot; edge magnets clamp the door shut as well as the note.
    a, b = S6, S7
    fx = [box("fridge", a, b, [1.6, 3.6, -2.6], [3.2, 7.2, 2.2], "#E5E7EB"),
          box("fridge-door", a, b, [1.6, 5.0, -1.42], [2.9, 4.2, 0.16], "#F8FAFC"),
          box("fridge-line", a, b, [1.6, 2.85, -1.4], [2.9, 0.14, 0.18], "#9CA3AF"),
          box("fridge-handle", a, b, [0.38, 4.7, -1.22], [0.18, 1.9, 0.18], "#6B7280"),
          box("fridge-note", a, b, [2.15, 5.7, -1.3], [1.5, 1.9, 0.08], "#FEF9C3")]
    for i, (dx, dy, col) in enumerate([(1.55, 6.4, RED), (2.75, 6.4, BLUE),
                                       (2.15, 5.0, "#22C55E"),
                                       (0.18, 6.1, RED), (0.18, 4.6, BLUE),
                                       (0.18, 3.2, "#22C55E")]):
        fx.append({"id": f"fridge-mag{i}", "shape": "sphere",
                   "radius": 0.42 if i < 3 else 0.34,
                   "color": col, "emissive": col, "emissiveIntensity": 0.35,
                   "keyframes": [{"frame": a, "position": [dx, dy, -1.22]},
                                 {"frame": b, "position": [dx, dy, -1.22]}]})
    out.append({
        "id": "fridge", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [
            lambda x, y: shot(x, y, [1.2, 5.9, 17.6], [1.2, 5.7, 16.9],
                              [1.2, 3.9, -1], [1.2, 3.9, -1], 50),
            lambda x, y: shot(x, y, [1.0, 6.6, 18.2], [1.0, 6.4, 17.5],
                              [1.0, 3.6, -1], [1.0, 3.6, -1], 48),
            lambda x, y: shot(x, y, [1.4, 5.4, 18.6], [1.4, 5.25, 17.9],
                              [1.4, 4.0, -1], [1.4, 4.0, -1], 50)]),
        "characters": {"hero": hold(a, b, [-1.5, 0, -0.4], 0.5, "idle", "laugh"),
                       "nerd": hold(a, b, [4.4, 0, -0.4], -0.4, "point", "smile")},
        "fx": fx,
    })

    out.append(hook_scene(S7, END, "loop", bubble=False, loop=True))
    return out
