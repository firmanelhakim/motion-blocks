"""HOW DOES GPS KNOW WHERE YOU ARE? — Science seven, Tue 5 Jan 2027.
HOOK PUSH camera arm. Lead BoltBoy kit + nerd. Music light-speed.wav.
Binary comment Q (packaging): "GPS or paper map — which do you trust?"
Frame 1: giant phone, beams from three satellites converging on it,
hero shocked beside it, bubble "TALKING TO SPACE?!". Loop mirrors hook.
No locomotion translation at all: in-place anims + one airborne hop in hook.
"""
import math

from shorts.scene import HALF, OFF, close_up, cover as _cover, face, hold, kf, medium, shot, wide  # noqa: F401


def cover(a, b, makers):
    # HOOK PUSH arm: 1.9s cover rhythm after the opener.
    return _cover(a, b, makers, target_sec=1.9)


TITLE = "HOW DOES GPS KNOW WHERE YOU ARE?"

BEATS = [
    {"id": "b1", "text": "How does GPS know where you are?", "pause": 0.10},
    {"id": "b2", "text": "Your phone is talking to space, right now.", "pause": 0.10},
    {"id": "b3", "text": "High above you, satellites circle Earth, shouting the time.", "pause": 0.10},
    {"id": "b3b", "text": "They carry clocks so precise, they tick in billionths of a second.", "pause": 0.10},
    {"id": "b4", "text": "Each signal races down at the speed of light.", "pause": 0.10},
    {"id": "b5", "text": "Your phone times how long each shout took to arrive.", "pause": 0.10},
    {"id": "b6", "text": "A longer delay means that satellite is farther away.", "pause": 0.10},
    {"id": "b6b", "text": "The signals are so weak, they arrive weaker than a whisper.", "pause": 0.10},
    {"id": "b7", "text": "Compare four satellites, and the delays draw circles around you.", "pause": 0.10},
    {"id": "b8", "text": "Where the circles cross, that is you. Down to a few feet.", "pause": 0.10},
    {"id": "b8b", "text": "Drivers, pilots, and lost hikers all trust that tiny dot.", "pause": 0.10},
    {"id": "b9", "text": "And your phone never answers back. It only listens.", "pause": 0.10},
    {"id": "b10", "text": "So the blue dot is not magic. It is math from space.", "pause": 0.10},
    {"id": "b11", "text": "Which is why your phone always knows...", "pause": 0.30},
]

MUSIC = {"file": "music/light-speed.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b10", "b10+0.4")]}
SFX = [("b1", "whoosh"), ("b2+0.4", "sparkle"), ("b3+0.5", "pop", {"f": 600}),
       ("b4+0.3", "whoosh"), ("b5+0.5", "pop", {"f": 700}),
       ("b6+0.5", "pop_down"), ("b7+0.6", "sparkle"),
       ("b8+1.2", "reveal"), ("b9+0.6", "pop", {"f": 500}),
       ("b10+0.8", "sparkle"), ("b11+0.6", "twist")]

CAST = {
    "hero": {"kit": "boltboy"},
    "nerd": {"extends": "nerd"},
}

# --- fx helpers (stage space; exterior fx render as siblings) -------------

def box(fid, a, b, pos, size, color, pos2=None, opacity=None, emissive=None, rotation=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": [{"frame": a, "position": pos},
                       {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 1.0
    if rotation:
        d["rotation"] = rotation
    return d


def sphere(fid, a, b, pos, r, color, pos2=None, opacity=None, emissive=None):
    d = {"id": fid, "shape": "sphere", "radius": r, "color": color,
         "keyframes": [{"frame": a, "position": pos},
                       {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 1.2
    return d


def beam(fid, a, b, p_from, p_to, color="#FDE047", w=0.22):
    """Emissive beam box between two stage-space points (XY plane)."""
    dx, dy = p_to[0] - p_from[0], p_to[1] - p_from[1]
    length = math.hypot(dx, dy)
    mid = [(p_from[0] + p_to[0]) / 2, (p_from[1] + p_to[1]) / 2,
           (p_from[2] + p_to[2]) / 2]
    return box(fid, a, b, mid, [length, w, w], color, opacity=0.9,
               emissive=color, rotation=[0, 0, math.atan2(dy, dx)])


def satellite(tag, a, b, x, y, z, s=1.0):
    """Box body + blue solar panels + gold dish; gentle bob via keyframes."""
    bob = [x, y + 0.25, z]
    fx = [box(f"{tag}-body", a, b, [x, y, z], [1.7 * s, 1.15 * s, 1.15 * s],
              "#E5E7EB", pos2=bob),
          box(f"{tag}-core", a, b, [x, y, z + 0.62 * s], [1.0 * s, 0.7 * s, 0.14],
              "#F59E0B", pos2=[x, y + 0.25, z + 0.62 * s], emissive="#F59E0B"),
          sphere(f"{tag}-dish", a, b, [x, y - 0.85 * s, z], 0.42 * s, "#FDE68A",
                 pos2=[x, y - 0.6 * s, z], emissive="#F59E0B")]
    for side in (-1, 1):
        fx.append(box(f"{tag}-panel{side}", a, b,
                      [x + side * 2.05 * s, y, z], [2.3 * s, 0.95 * s, 0.14],
                      "#2563EB", pos2=[x + side * 2.05 * s, y + 0.25, z],
                      emissive="#1D4ED8"))
        fx.append(box(f"{tag}-arm{side}", a, b,
                      [x + side * 1.0 * s, y, z], [0.5 * s, 0.18, 0.18],
                      "#9CA3AF", pos2=[x + side * 1.0 * s, y + 0.25, z]))
    return fx


def phone(fid, a, b, pos, scale):
    return {"id": fid, "shape": "blank-phone", "scale": scale, "color": "#1F2937",
            "keyframes": [{"frame": a, "position": pos},
                          {"frame": b, "position": pos}]}


def phone_screen_glow(a, b, x, y, z, scale):
    """Lit map screen proud of the blank phone face: pale panel, blue dot,
    route line — so the phone reads as GPS, not a dead screen."""
    w, h = 3.02 * scale, 5.5 * scale
    return [box("screen", a, b, [x, y + 0.08 * scale, z + 0.26 * scale],
                [w * 0.92, h * 0.92, 0.1], "#93C5FD", emissive="#60A5FA"),
            box("route1", a, b, [x - w * 0.18, y - h * 0.22, z + 0.34 * scale],
                [w * 0.55, 0.22 * scale, 0.08], "#16A34A", emissive="#16A34A",
                rotation=[0, 0, 0.7]),
            box("route2", a, b, [x + w * 0.14, y + h * 0.08, z + 0.34 * scale],
                [w * 0.5, 0.22 * scale, 0.08], "#16A34A", emissive="#16A34A",
                rotation=[0, 0, -0.5]),
            sphere("bluedot-screen", a, b, [x, y - h * 0.05, z + 0.42 * scale],
                   0.34 * scale, "#1D4ED8", emissive="#1D4ED8"),
            sphere("pin", a, b, [x + w * 0.26, y + h * 0.3, z + 0.42 * scale],
                   0.3 * scale, "#DC2626", emissive="#DC2626")]


# --- hook / loop -----------------------------------------------------------
HERO_P = [-2.9, 0, 1.6]
PHONE_P = [1.15, 4.9, -0.6]
PHONE_S = 1.65            # 9.9 tall, 5.6 wide — fills >1/3 of frame
SATS = [(-3.6, 11.6, -3.5), (0.4, 12.6, -4.0), (4.2, 11.4, -3.5)]


def hook_fx(a, b):
    fx = [phone("phone", a, b, PHONE_P, PHONE_S)]
    fx += phone_screen_glow(a, b, PHONE_P[0], PHONE_P[1], PHONE_P[2], PHONE_S)
    top = [PHONE_P[0], PHONE_P[1] + 4.6, PHONE_P[2] + 0.3]
    for i, (x, y, z) in enumerate(SATS):
        fx += satellite(f"sat{i}", a, b, x, y, z, s=0.8)
        fx.append(beam(f"beam{i}", a, b, [x, y - 0.9, z + 0.6], top,
                       color="#F59E0B" if i != 1 else "#06B6D4", w=0.36))
    return fx


def hook_hero(a, b):
    """Shocked point-up, bubble frame 1 cleared at next keyframe, one
    airborne hop by ~1.3s (feet clear), lands back in frame-1 pose."""
    d = b - a
    hop = a + min(38, max(24, d // 3))
    return [kf(a, HERO_P, 0.35, "point", "shocked", bubble="TALKING TO SPACE?!"),
            kf(a + 14, HERO_P, 0.35, "point", "shocked"),
            kf(hop, HERO_P, 0.35, "point", "shocked"),
            kf(hop + 9, [HERO_P[0], 1.15, HERO_P[2]], 0.35, "jump", "shocked", rz=0.1),
            kf(hop + 18, HERO_P, 0.35, "point", "shocked"),
            kf(b, HERO_P, 0.35, "point", "shocked")]


def hook_cam(a, b):
    # Manual HOOK PUSH equivalent: fov 42, push-in over the first 2.0s
    # aimed at the phone with hero at frame edge; dist wider than the
    # close_up numbers so phone + satellites + hero all stay whole.
    return shot(a, b, [-0.2, 6.0, 20.8], [-0.2, 5.8, 17.9],
                [0.1, 5.6, -0.5], [0.1, 5.5, -0.5], 42)


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S_SPACE = B["b3"] - 1
    S_TIME = B["b5"] - 1
    S_CIRC = B["b7"] - 1
    S_LISTEN = B["b9"] - 1
    S_PAY = B["b10"] - 1
    S_LOOP = B["b11"] - 1

    # space scene geometry
    EARTH = [0, 0.6, -7.0]
    SPACE_SATS = [(-4.6, 11.2, -4.5), (0, 12.4, -5.0), (4.6, 11.2, -4.5)]

    def space_fx(a, b, pulses=False):
        fx = [sphere("earth", a, b, EARTH, 4.4, "#2563EB", emissive="#1E40AF")]
        for i, (x, y, r) in enumerate([(-1.8, 2.6, 1.25), (1.6, 3.3, 1.05),
                                       (0.4, 1.2, 0.9), (-2.6, 0.8, 0.8)]):
            fx.append(sphere(f"land{i}", a, b, [x, y, -3.4], r, "#22C55E"))
        target = [0, 4.6, -3.2]
        for i, (x, y, z) in enumerate(SPACE_SATS):
            fx += satellite(f"ssat{i}", a, b, x, y, z, s=0.95)
            fx.append(beam(f"sbeam{i}", a, b, [x, y - 1.0, z + 0.6], target,
                           color="#F59E0B" if i != 1 else "#06B6D4", w=0.38))
            if pulses:  # signal pulses racing down each beam (b4)
                fx.append(sphere(f"pulse{i}", a, b, [x, y - 1.2, z + 0.9], 0.42,
                                 "#FEF9C3", pos2=[target[0], target[1] + 0.3, -2.4],
                                 emissive="#FDE047"))
        return fx

    def circles_fx(a, b):
        fx = []
        rings = [(-4.2, -1.2, 4.6, "#F59E0B"), (4.2, -1.2, 4.6, "#22C55E"),
                 (0, -4.6, 5.6, "#67E8F9"), (0, 3.4, 3.4, "#F472B6")]
        for i, (x, z, r, c) in enumerate(rings):
            fx.append({"id": f"ring{i}", "shape": "ring", "radius": r, "tube": 0.17,
                       "color": c, "emissive": c, "emissiveIntensity": 1.0,
                       "rotation": [math.pi / 2, 0, 0],
                       "keyframes": [{"frame": a, "position": [x, 0.22, z]},
                                     {"frame": b, "position": [x, 0.22, z]}]})
        fx.append(sphere("bluedot", a, b, [0, 0.5, 2.3], 0.55, "#1D4ED8",
                         emissive="#1E40AF"))
        fx.append(sphere("bluedot-halo", a, b, [0, 0.24, 2.3], 0.8, "#60A5FA",
                         opacity=0.35, emissive="#3B82F6"))
        return fx

    return [
        {   # HOOK b1-b2: giant phone + satellite beams, hero shocked.
            "id": "hook", "location": "street", "skyColor": "#38BDF8",
            "startFrame": 0, "endFrame": S_SPACE,
            "cameraShots": [hook_cam(0, 60)] + cover(60, S_SPACE, [
                lambda a, b: close_up(a, b, HERO_P, scale=1.5, dist=8.5, push=2.5, fov=42),
                lambda a, b: shot(a, b, [-0.2, 5.8, 17.9], [-0.2, 5.6, 16.4],
                                  [0.1, 5.5, -0.5], [0.1, 5.4, -0.5], 42),
                lambda a, b: medium(a, b, [-0.6, 0, 0.6], dist=17, drift=(0, 0, 0)),
            ]),
            "fx": hook_fx(0, S_SPACE),
            "characters": {"hero": hook_hero(0, S_SPACE)},
        },
        {   # SPACE b3-b4: satellites over Earth, signal pulses race down.
            "id": "space", "location": "street", "isNight": True,
            "skyColor": "#0B1120",
            "startFrame": S_SPACE, "endFrame": S_TIME,
            "cameraShots": cover(S_SPACE, S_TIME, [
                lambda a, b: shot(a, b, [0, 7.4, 20.5], [0, 7.2, 18.8],
                                  [0, 6.6, -3], [0, 6.5, -3], 46),
                lambda a, b: close_up(a, b, [-3.4, 0, 1.6], scale=1.5, dist=8.5, push=2.0, fov=42),
                lambda a, b: shot(a, b, [0, 8.6, 21], [0, 8.2, 19.4],
                                  [0, 6.6, -3], [0, 6.5, -3], 48),
            ]),
            "fx": space_fx(S_SPACE, S_TIME, pulses=True),
            "characters": {
                "hero": hold(S_SPACE, S_TIME, [-3.4, 0, 1.6], 0.3, "point", "shocked"),
                "nerd": hold(S_SPACE, S_TIME, [3.4, 0, 1.6], -0.3, "point", "smile"),
            },
        },
        {   # TIMING b5-b6: classroom board + phone, nerd explains delay.
            "id": "timing", "location": "classroom",
            "boardText": ["SIGNAL TIME = DISTANCE", "LONGER WAIT = FARTHER",
                          "COMPARE FOUR SATELLITES"],
            "startFrame": S_TIME, "endFrame": S_CIRC,
            "cameraShots": cover(S_TIME, S_CIRC, [
                lambda a, b: close_up(a, b, [2.6, 0, 1.2], dist=8.5, push=2.5, fov=42),
                lambda a, b: medium(a, b, [0, 0, 1.2], dist=18, drift=(0, 0, 0)),
                lambda a, b: wide(a, b, [0, 0, 0], dist=23),
            ]),
            "fx": [phone("phone", S_TIME, S_CIRC, [-4.6, 3.1, -0.8], 1.0)]
                  + phone_screen_glow(S_TIME, S_CIRC, -4.6, 3.1, -0.8, 1.0)
,
            "characters": {
                "hero": hold(S_TIME, S_CIRC, [-1.6, 0, 1.6], 0.25, "idle", "shocked"),
                "nerd": hold(S_TIME, S_CIRC, [3.1, 0, 1.2], -0.2, "point", "smile"),
            },
        },
        {   # CIRCLES b7-b8: ground rings cross at the blue dot by hero.
            "id": "circles", "location": "street", "skyColor": "#38BDF8",
            "startFrame": S_CIRC, "endFrame": S_LISTEN,
            "cameraShots": cover(S_CIRC, S_LISTEN, [
                lambda a, b: close_up(a, b, [0, 0, 0.4], scale=1.5, dist=8.5, push=2.5, fov=42),
                lambda a, b: shot(a, b, [0, 11.5, 15.5], [0, 11.0, 14.2],
                                  [0, 1.2, -0.6], [0, 1.2, -0.6], 48),
                lambda a, b: shot(a, b, [0, 9.5, 20], [0, 9.0, 18.6],
                                  [0, 2.2, -0.8], [0, 2.2, -0.8], 50),
            ]),
            "fx": circles_fx(S_CIRC, S_LISTEN),
            "characters": {
                "hero": [kf(S_CIRC, [0, 0, 0.4], 0, "point", "shocked"),
                         kf(B["b8"], [0, 0, 0.4], 0, "celebrate", "laugh"),
                         kf(S_LISTEN, [0, 0, 0.4], 0, "celebrate", "laugh")],
                "nerd": hold(S_CIRC, S_LISTEN, [4.6, 0, 0.4], -0.35, "point", "smile"),
            },
        },
        {   # LISTENS b9: beams only come DOWN to the phone; hero listens.
            "id": "listens", "location": "street", "isNight": True,
            "skyColor": "#0B1120",
            "startFrame": S_LISTEN, "endFrame": S_PAY,
            "cameraShots": cover(S_LISTEN, S_PAY, [
                lambda a, b: close_up(a, b, HERO_P, scale=1.5, dist=8.5, push=2.5, fov=42),
                lambda a, b: shot(a, b, [-0.2, 6.0, 20.8], [-0.2, 5.8, 19.2],
                                  [0.1, 5.5, -0.5], [0.1, 5.4, -0.5], 42),
            ]),
            "fx": hook_fx(S_LISTEN, S_PAY),
            "characters": {
                "hero": hold(S_LISTEN, S_PAY, HERO_P, 0.35, "point", "smile"),
            },
        },
        {   # PAYOFF b10: blue dot + circles, both celebrate.
            "id": "payoff", "location": "street", "skyColor": "#38BDF8",
            "startFrame": S_PAY, "endFrame": S_LOOP,
            "cameraShots": cover(S_PAY, S_LOOP, [
                lambda a, b: close_up(a, b, [0, 0, 0.4], scale=1.5, dist=8.5, push=2.5, fov=42),
                lambda a, b: shot(a, b, [0, 10.5, 16.5], [0, 10.0, 15.2],
                                  [0, 1.6, -0.4], [0, 1.6, -0.4], 48),
            ]),
            "fx": circles_fx(S_PAY, S_LOOP),
            "characters": {
                "hero": hold(S_PAY, S_LOOP, [0, 0, 0.4], 0, "celebrate", "laugh"),
                "nerd": hold(S_PAY, S_LOOP, [4.6, 0, 0.4], -0.35, "celebrate", "laugh"),
            },
        },
        {   # LOOP b11: exact hook framing/pose; camera pulls back to the
            # frame-1 position so the loop cut is seamless.
            "id": "loop", "location": "street", "skyColor": "#38BDF8",
            "startFrame": S_LOOP, "endFrame": END,
            "cameraShots": [shot(S_LOOP, END, [-0.2, 5.8, 17.9], [-0.2, 6.0, 20.8],
                                 [0.1, 5.5, -0.5], [0.1, 5.6, -0.5], 42)],
            "fx": hook_fx(S_LOOP, END),
            "characters": {"hero": hook_hero(S_LOOP, END)},
        },
    ]
