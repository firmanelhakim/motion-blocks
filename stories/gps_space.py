"""HOW DOES GPS KNOW WHERE YOU ARE? — Science seven, Tue 5 Jan 2027.
HOOK PUSH camera arm. Lead BoltBoy kit + nerd. Music light-speed.wav.
Binary comment Q (packaging): "GPS or paper map — which do you trust?"
Frame 1: giant phone, beams from FOUR satellites converging on it,
hero shocked beside it, bubble "TALKING TO SPACE?!". Loop mirrors hook.
Fix round 1 (review FAIL): hook push widened (cam z 28.4 -> 25.5 over
2.0s, fov 42) so hero + all four satellite panels stay whole through
the hop; space scene restaged in the starfield 'space' location with a
full Earth sphere; classroom reading shot raised so the board reads in
full above the actors' heads; nerd pulled inboard in every wide;
close-ups aim at the real head (scale 1.0, dist 9.5) not empty sky.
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
HERO_P = [-2.5, 0, 2.6]  # clear of the crossroads traffic-light head (foreground left)
PHONE_P = [1.15, 4.9, -0.6]
PHONE_S = 1.65            # 9.9 tall, 5.6 wide — fills >1/3 of frame
# FOUR satellites (narration/board say four), staggered heights so the
# solar panels never overlap; outer panel tips at |x| = 5.92.
SATS = [(-4.0, 11.6, -3.6), (-1.35, 13.1, -3.9),
        (1.35, 12.35, -3.9), (4.0, 11.6, -3.6)]


def hook_fx(a, b):
    fx = [phone("phone", a, b, PHONE_P, PHONE_S)]
    fx += phone_screen_glow(a, b, PHONE_P[0], PHONE_P[1], PHONE_P[2], PHONE_S)
    top = [PHONE_P[0], PHONE_P[1] + 4.6, PHONE_P[2] + 0.3]
    for i, (x, y, z) in enumerate(SATS):
        fx += satellite(f"sat{i}", a, b, x, y, z, s=0.6)
        fx.append(beam(f"beam{i}", a, b, [x, y - 0.7, z + 0.6], top,
                       color="#F59E0B" if i % 2 == 0 else "#06B6D4", w=0.34))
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
    # (frames 0-60), push distance 2.9 preserved. Start widened
    # z 20.8 -> 28.4 (end 17.9 -> 25.5) so hero, phone and all four
    # satellite panels stay whole through the hop (fix round 1).
    return shot(a, b, [-0.1, 6.2, 28.4], [-0.1, 6.0, 25.5],
                [-0.1, 5.8, -0.5], [-0.1, 5.7, -0.5], 42)


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S_SPACE = B["b3"] - 1
    S_TIME = B["b5"] - 1
    S_CIRC = B["b7"] - 1
    S_LISTEN = B["b9"] - 1
    S_PAY = B["b10"] - 1
    S_LOOP = B["b11"] - 1

    # space scene geometry: full Earth sphere floating in the starfield
    # (was a blue dome sunk in the street), four satellites above it.
    EARTH = [0, 5.4, -8.5]
    SPACE_SATS = [(-4.6, 11.2, -5.5), (-1.55, 12.6, -5.5),
                  (1.55, 11.85, -5.5), (4.6, 11.2, -5.5)]

    def space_fx(a, b, pulses=False):
        fx = [sphere("earth", a, b, EARTH, 3.7, "#2563EB", emissive="#1E40AF"),
              sphere("earth-halo", a, b, EARTH, 3.92, "#38BDF8",
                     opacity=0.13, emissive="#38BDF8"),
              sphere("polar-cap", a, b, [0, 8.8, -8.4], 0.85, "#F8FAFC")]
        # continents embedded in the front surface + cloud blobs
        for i, (x, y, z, r) in enumerate([(-1.7, 6.6, -6.2, 1.15),
                                          (1.5, 7.0, -6.1, 0.95),
                                          (0.3, 4.2, -5.6, 0.85),
                                          (-2.2, 4.0, -6.3, 0.7),
                                          (2.3, 5.2, -6.0, 0.65)]):
            fx.append(sphere(f"land{i}", a, b, [x, y, z], r, "#22C55E"))
        for i, (x, y, z, r) in enumerate([(-0.8, 7.8, -5.7, 0.5),
                                          (1.9, 6.1, -5.8, 0.45),
                                          (-1.9, 5.0, -6.0, 0.4)]):
            fx.append(sphere(f"cloud{i}", a, b, [x, y, z], r, "#F8FAFC",
                             opacity=0.92))
        target = [0, 8.6, -5.6]   # top-front of the Earth sphere
        for i, (x, y, z) in enumerate(SPACE_SATS):
            fx += satellite(f"ssat{i}", a, b, x, y, z, s=0.66)
            fx.append(beam(f"sbeam{i}", a, b, [x, y - 0.75, z + 0.6], target,
                           color="#F59E0B" if i % 2 == 0 else "#06B6D4", w=0.36))
            if pulses:  # signal pulses racing down each beam (b4)
                fx.append(sphere(f"pulse{i}", a, b, [x, y - 0.95, z + 0.9], 0.42,
                                 "#FEF9C3", pos2=[target[0], target[1] + 0.3, -5.0],
                                 emissive="#FDE047"))
        return fx

    # circles/payoff staging: hero left of centre, nerd inboard at x 3.4
    # (was 4.6, half-cropped in every wide); dot at the hero's feet.
    CIRC_HERO = [-1.4, 0, 0.4]
    CIRC_NERD = [3.4, 0, 0.4]
    DOT = [-1.4, 0.5, 2.3]
    CIRC_SATS = [(-4.5, 11.4, -5.0), (-1.5, 12.7, -5.0),
                 (1.5, 11.95, -5.0), (4.5, 11.4, -5.0)]

    def circles_fx(a, b):
        fx = []
        rings = [(-5.6, -1.2, 4.6, "#F59E0B"), (2.8, -1.2, 4.6, "#22C55E"),
                 (-1.4, -4.6, 5.6, "#67E8F9"), (-1.4, 3.4, 3.4, "#F472B6")]
        for i, (x, z, r, c) in enumerate(rings):
            fx.append({"id": f"ring{i}", "shape": "ring", "radius": r, "tube": 0.17,
                       "color": c, "emissive": c, "emissiveIntensity": 1.0,
                       "rotation": [math.pi / 2, 0, 0],
                       "keyframes": [{"frame": a, "position": [x, 0.22, z]},
                                     {"frame": b, "position": [x, 0.22, z]}]})
        fx.append(sphere("bluedot", a, b, DOT, 0.55, "#1D4ED8",
                         emissive="#1E40AF"))
        fx.append(sphere("bluedot-halo", a, b, [DOT[0], 0.24, DOT[2]], 0.8,
                         "#60A5FA", opacity=0.35, emissive="#3B82F6"))
        # b7 says "compare FOUR satellites": show all four, beams down
        # to the blue dot (beams pass behind the actors, z mid -1.35).
        for i, (x, y, z) in enumerate(CIRC_SATS):
            fx += satellite(f"csat{i}", a, b, x, y, z, s=0.55)
            fx.append(beam(f"cbeam{i}", a, b, [x, y - 0.65, z + 0.6],
                           [DOT[0], DOT[1] + 0.2, DOT[2]],
                           color="#F59E0B" if i % 2 == 0 else "#06B6D4", w=0.3))
        return fx

    return [
        {   # HOOK b1-b2: giant phone + satellite beams, hero shocked.
            # crossroads, not street: the street stage's playground tree
            # canopy (stage x~2, z~25) fills the frame at the widened
            # hook camera distance; crossroads keeps the street setting
            # with a clear sightline and sky behind the satellites.
            "id": "hook", "location": "crossroads", "skyColor": "#38BDF8",
            "startFrame": 0, "endFrame": S_SPACE,
            "cameraShots": [hook_cam(0, 60)] + cover(60, S_SPACE, [
                lambda a, b: close_up(a, b, HERO_P, dist=9.5, push=2.0, fov=42),
                lambda a, b: shot(a, b, [-0.1, 6.0, 25.5], [-0.1, 5.9, 24.0],
                                  [-0.1, 5.7, -0.5], [-0.1, 5.6, -0.5], 42),
                lambda a, b: medium(a, b, [-0.1, 0, 0.6], dist=21, drift=(0, 0, 0)),
            ]),
            "fx": hook_fx(0, S_SPACE),
            "characters": {"hero": hook_hero(0, S_SPACE)},
        },
        {   # SPACE b3-b4: four satellites over a full Earth sphere in
            # the starfield void, signal pulses race down.
            "id": "space", "location": "space", "isNight": True,
            "skyColor": "#000000",
            "startFrame": S_SPACE, "endFrame": S_TIME,
            "cameraShots": cover(S_SPACE, S_TIME, [
                lambda a, b: shot(a, b, [0, 7.6, 25.5], [0, 7.4, 24.1],
                                  [0, 6.7, -3], [0, 6.7, -3], 46),
                lambda a, b: close_up(a, b, [-3.3, 0, 1.6], dist=9.5, push=2.0, fov=42),
                lambda a, b: shot(a, b, [0, 8.4, 25.0], [0, 8.1, 23.8],
                                  [0, 6.7, -3], [0, 6.7, -3], 48),
            ]),
            "fx": space_fx(S_SPACE, S_TIME, pulses=True),
            "characters": {
                "hero": hold(S_SPACE, S_TIME, [-3.3, 0, 1.6], 0.3, "point", "shocked"),
                "nerd": hold(S_SPACE, S_TIME, [3.3, 0, 1.6], -0.3, "point", "smile"),
            },
        },
        {   # TIMING b5-b6: classroom board + phone, nerd explains delay.
            "id": "timing", "location": "classroom",
            "boardText": ["SIGNAL TIME = DISTANCE", "LONGER WAIT = FARTHER",
                          "COMPARE FOUR SATELLITES"],
            "startFrame": S_TIME, "endFrame": S_CIRC,
            # Reading shots are raised (cam y ~10) so the board's three
            # lines sit fully above the actors' heads and the phone top;
            # actors/phone also moved forward and outboard (fix round 1).
            "cameraShots": cover(S_TIME, S_CIRC, [
                lambda a, b: close_up(a, b, [2.9, 0, 2.2], dist=9.5, push=2.0, fov=42),
                lambda a, b: shot(a, b, [0, 10.5, 24.5], [0, 10.2, 23.3],
                                  [0, 6.0, -2], [0, 5.95, -2], 54),
                lambda a, b: shot(a, b, [0, 9.2, 21.5], [0, 9.0, 20.4],
                                  [0, 5.9, -2], [0, 5.85, -2], 52),
            ]),
            "fx": [phone("phone", S_TIME, S_CIRC, [-4.7, 2.3, 3.2], 0.75)]
                  + phone_screen_glow(S_TIME, S_CIRC, -4.7, 2.3, 3.2, 0.75)
                  + [fx for i, x in enumerate([-4.8, -1.6, 1.6, 4.8])
                     for fx in satellite(f"bsat{i}", S_TIME, S_CIRC,
                                         x, 11.6, -6.5, s=0.32)],
            "characters": {
                "hero": hold(S_TIME, S_CIRC, [-2.2, 0, 2.2], 0.25, "idle", "shocked"),
                "nerd": hold(S_TIME, S_CIRC, [2.9, 0, 2.2], -0.2, "point", "smile"),
            },
        },
        {   # CIRCLES b7-b8: ground rings cross at the blue dot by hero.
            "id": "circles", "location": "street", "skyColor": "#38BDF8",
            "startFrame": S_CIRC, "endFrame": S_LISTEN,
            "cameraShots": cover(S_CIRC, S_LISTEN, [
                lambda a, b: close_up(a, b, CIRC_HERO, dist=9.5, push=2.0, fov=42),
                lambda a, b: shot(a, b, [0, 12.4, 22.2], [0, 12.0, 21.0],
                                  [0, 3.8, -1], [0, 3.8, -1], 50),
                lambda a, b: shot(a, b, [0, 9.0, 23.0], [0, 8.7, 21.8],
                                  [0, 4.2, -1], [0, 4.2, -1], 50),
            ]),
            "fx": circles_fx(S_CIRC, S_LISTEN),
            "characters": {
                "hero": [kf(S_CIRC, CIRC_HERO, 0, "point", "shocked"),
                         kf(B["b8"], CIRC_HERO, 0, "celebrate", "laugh"),
                         kf(S_LISTEN, CIRC_HERO, 0, "celebrate", "laugh")],
                "nerd": hold(S_CIRC, S_LISTEN, CIRC_NERD, -0.35, "point", "smile"),
            },
        },
        {   # LISTENS b9: beams only come DOWN to the phone; hero listens.
            "id": "listens", "location": "crossroads", "isNight": True,
            "skyColor": "#0B1120",
            "startFrame": S_LISTEN, "endFrame": S_PAY,
            "cameraShots": cover(S_LISTEN, S_PAY, [
                lambda a, b: shot(a, b, [-0.1, 6.2, 28.4], [-0.1, 6.0, 26.9],
                                  [-0.1, 5.8, -0.5], [-0.1, 5.7, -0.5], 42),
                lambda a, b: close_up(a, b, HERO_P, dist=9.5, push=2.0, fov=42),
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
                lambda a, b: close_up(a, b, CIRC_HERO, dist=9.5, push=2.0, fov=42),
                lambda a, b: shot(a, b, [0, 9.0, 23.0], [0, 8.7, 21.8],
                                  [0, 4.2, -1], [0, 4.2, -1], 50),
            ]),
            "fx": circles_fx(S_PAY, S_LOOP),
            "characters": {
                "hero": hold(S_PAY, S_LOOP, CIRC_HERO, 0, "celebrate", "laugh"),
                "nerd": hold(S_PAY, S_LOOP, CIRC_NERD, -0.35, "celebrate", "laugh"),
            },
        },
        {   # LOOP b11: exact hook framing/pose; camera pulls back to the
            # frame-1 position so the loop cut is seamless.
            "id": "loop", "location": "crossroads", "skyColor": "#38BDF8",
            "startFrame": S_LOOP, "endFrame": END,
            "cameraShots": [shot(S_LOOP, END, [-0.1, 6.0, 25.5], [-0.1, 6.2, 28.4],
                                 [-0.1, 5.7, -0.5], [-0.1, 5.8, -0.5], 42)],
            "fx": hook_fx(S_LOOP, END),
            "characters": {"hero": hook_hero(S_LOOP, END)},
        },
    ]
