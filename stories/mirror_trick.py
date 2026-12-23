"""WHY DOES A MIRROR SWAP LEFT AND RIGHT? - Science seven,
Fri 8 Jan 2027, CONTROL camera arm (close/medium opener, cover 2.5s).
STILLS GATE: the duplicate must read as a REFLECTION, not a twin.

Staging cheat (spacing rule: actor centres >= 4.5 studs in XZ): hero
foreground left [-2.9, 0, 1.2], reflection inside a giant framed mirror
right [2.9, 0, -2.7] (centres 6.9 apart). Reflection sits BEHIND a
translucent glass plane + diagonal shine stripes, on a pale backdrop
panel inside the frame, scale 0.94 and a paler top, so it reads as
"inside the glass". Mirrored pose: wave/point raise the RIGHT arm
(R6Character rShoulder, local -X). Hero turned toward the mirror
(rotY ~2.13, back 3/4 to camera) raises that arm on the screen-right
side of his body (toward the mirror); reflection facing camera
(rotY ~-0.5) raises it on the screen-left side of its body (toward
the hero). Both raised arms meet at the centre gap = mirror image,
not twins doing the same thing.

Science: a mirror swaps front and back, not left/right or up/down;
reflection-you faces the other way, so left/right appear traded.
Shirt words read backwards for the same reason (classroom board
HELLO / OLLEH - no text fx shape exists in the engine).

Build: venv python scripts/make_short.py stories/mirror_trick.py --stills
"""
import math

from shorts.scene import HALF, OFF, close_up, cover, face, hold, kf, medium, shot, wide  # noqa: F401

TITLE = "WHY DOES A MIRROR SWAP LEFT AND RIGHT?"

BEATS = [
    {"id": "b1", "text": "Why does a mirror swap left and right?", "pause": 0.10},
    {"id": "b2", "text": "But it never swaps up and down. Weird, right?", "pause": 0.10},
    {"id": "b3", "text": "Here is the secret. The mirror swaps neither one.", "pause": 0.10},
    {"id": "b4", "text": "It flips front and back, like turning a glove inside out.", "pause": 0.10},
    {"id": "b4b", "text": "Front becomes back, but your head stays on top.", "pause": 0.10},
    {"id": "b5", "text": "Raise your right hand. Your reflection raises its left.", "pause": 0.10},
    {"id": "b6", "text": "That is because reflection-you is facing the other way.", "pause": 0.10},
    {"id": "b7", "text": "Turn around to face yourself, and left and right trade places.", "pause": 0.10},
    {"id": "b8", "text": "Words on your shirt read backwards for the same reason.", "pause": 0.10},
    {"id": "b8b", "text": "Ambulances print their name backwards, so drivers can read it in mirrors.", "pause": 0.10},
    {"id": "b9", "text": "Up stays up, because you never flipped upside down.", "pause": 0.10},
    {"id": "b9b", "text": "Flip the mirror flat, and only then would up trade places.", "pause": 0.10},
    {"id": "b10", "text": "So the mirror is honest. Your brain does the swapping.", "pause": 0.10},
    {"id": "b11", "text": "Which is why your reflection always...", "pause": 0.30},
]

# Duration fix (wording unchanged): at house speed 1.18 this 101-word
# script measured 28.3 s, below the 35-42 s spec. Narration slowed to
# 0.88 with slightly longer breaths to land inside spec (0.94 = 33.9 s, 0.89 = 34.94 s).

MUSIC = {"file": "music/solar-drift.wav", "under_voice": 0.022, "gaps": 0.05}

SFX = [
    ("b1", "pop", {"f": 600}),
    ("b2+0.4", "whoosh"),
    ("b3+0.5", "sparkle"),
    ("b4+0.8", "pop", {"f": 550}),
    ("b5+0.3", "swish"),
    ("b6+0.5", "pop", {"f": 600}),
    ("b7+0.4", "whoosh"),
    ("b8+0.5", "pop", {"f": 500}),
    ("b9+0.3", "sparkle"),
    ("b10+0.5", "reveal"),
    ("b11+0.5", "twist"),
]

LOOK = {"extends": "kid_boy", "skin": "light",
        "hair": {"style": "sidePart", "color": "darkBrown"},
        "top": {"style": "tshirt", "color": "blue", "secondary": "yellow"},
        "bottom": {"style": "jeans", "color": "denim"},
        "shoes": {"style": "sneakers", "color": "white", "sole": "white"}}
CAST = {
    "hero": dict(LOOK),
    # Identical twin of the look, but paler top + slightly smaller:
    # behind glass it must read as the same boy, washed by the mirror.
    "reflection": {**LOOK, "top": {"style": "tshirt", "color": "sky", "secondary": "cream"},
                   "scale": 0.94},
    "teacher": {"extends": "teacher_woman", "skin": "fair",
                "hair": {"style": "bun", "color": "blonde"}},
}

HERO_P = [-2.9, 0, 1.2]
REFL_P = [2.9, 0.35, -2.15]
HERO_TO_MIRROR = face(HERO_P, REFL_P)      # ~2.13 rad, back 3/4 to camera
REFL_TO_HERO = face(REFL_P, HERO_P)        # ~-0.98 rad


def box(fid, a, b, pos, size, color, opacity=None, emissive=None, rotation=None, rough=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": [{"frame": a, "position": pos}, {"frame": b, "position": pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.35
    if rotation:
        d["rotation"] = rotation
    if rough is not None:
        d["roughness"] = rough
    return d


def mirror_fx(a, b):
    """Giant standing mirror, centre x=2.9: gold frame, pale backdrop
    panel BEHIND the reflection, translucent glass + shine stripes in
    FRONT of it. The reflection (z=-2.7) is sandwiched between backdrop
    (z=-3.95) and glass (z=-1.55), wholly inside the frame outline."""
    frame = "#92400E"
    gold = "#D97706"
    fx = [
        box("mirror-backdrop", a, b, [2.9, 4.6, -3.95], [5.2, 8.6, 0.2], "#DBEAFE",
            emissive="#BFDBFE", rough=0.9),
        box("mirror-floor", a, b, [2.9, 0.17, -2.6], [5.2, 0.35, 2.2], "#EFF6FF", rough=0.9),
        box("mirror-glass", a, b, [2.9, 4.6, -1.55], [5.0, 8.4, 0.08], "#BAE6FD",
            opacity=0.16, rough=0.1),
        box("frame-top", a, b, [2.9, 9.05, -1.55], [5.9, 0.6, 0.55], frame, rough=0.5),
        box("frame-bottom", a, b, [2.9, 0.3, -1.55], [5.9, 0.6, 0.55], frame, rough=0.5),
        box("frame-left", a, b, [0.25, 4.65, -1.55], [0.6, 9.3, 0.55], frame, rough=0.5),
        box("frame-right", a, b, [5.55, 4.65, -1.55], [0.6, 9.3, 0.55], frame, rough=0.5),
        box("frame-trim-top", a, b, [2.9, 8.68, -1.5], [5.1, 0.18, 0.6], gold, rough=0.35),
        box("frame-trim-bottom", a, b, [2.9, 0.68, -1.5], [5.1, 0.18, 0.6], gold, rough=0.35),
        # diagonal shine stripes on the glass, in front of the reflection
        box("shine-1", a, b, [1.8, 7.3, -1.38], [3.1, 0.5, 0.06], "#FFFFFF",
            opacity=0.38, rotation=[0, 0, -0.7], rough=0.1),
        box("shine-2", a, b, [4.0, 2.7, -1.38], [3.1, 0.38, 0.06], "#FFFFFF",
            opacity=0.30, rotation=[0, 0, -0.7], rough=0.1),
        # stand feet
        box("stand-l", a, b, [0.7, 0.18, -0.85], [0.7, 0.36, 1.6], frame, rough=0.5),
        box("stand-r", a, b, [5.1, 0.18, -0.85], [0.7, 0.36, 1.6], frame, rough=0.5),
    ]
    for i, (cx, cy) in enumerate([(0.25, 9.05), (5.55, 9.05), (0.25, 0.3), (5.55, 0.3)]):
        fx.append({"id": f"corner-{i}", "shape": "sphere", "radius": 0.42, "color": gold,
                   "roughness": 0.35,
                   "keyframes": [{"frame": a, "position": [cx, cy, -1.5]},
                                 {"frame": b, "position": [cx, cy, -1.5]}]})
    return fx


def glove_fx(a, b, tag, cx, cy, z, color, thumb_side):
    """Simple mitten glove: palm + 3 fingers + cuff + thumb on one side.
    thumb_side=+1 thumb screen-right (normal glove), -1 thumb
    screen-left (inside-out / mirrored glove)."""
    fx = [box(f"{tag}-palm", a, b, [cx, cy, z], [1.15, 1.35, 0.35], color, rough=0.8),
          box(f"{tag}-cuff", a, b, [cx, cy - 0.85, z], [1.25, 0.4, 0.4], "#F8FAFC", rough=0.8),
          box(f"{tag}-thumb", a, b, [cx + thumb_side * 0.72, cy - 0.15, z],
              [0.38, 0.85, 0.35], color, rotation=[0, 0, -thumb_side * 0.55], rough=0.8)]
    for i, dx in enumerate((-0.38, 0.0, 0.38)):
        fx.append(box(f"{tag}-finger{i}", a, b, [cx + dx, cy + 0.95, z],
                      [0.32, 0.65, 0.35], color, rough=0.8))
    return fx


def hook_scene(T, a, b, scene_id):
    """Opening and its loop twin: hero waves at the mirror, reflection
    waves back with the mirrored arm, hook bubble on the hero."""
    clear = min(a + 55, b - 5)
    return {
        "id": scene_id, "location": "bedroom", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [
            lambda x, y: medium(x, y, [0.0, 0, -0.6], dist=21.0, height=6.6, fov=54),
            lambda x, y: close_up(x, y, REFL_P, dist=8.0),
            lambda x, y: medium(x, y, [-0.4, 0, 0], dist=18.5, height=6.2, fov=52),
        ], target_sec=2.5),
        "fx": mirror_fx(a, b),
        "characters": {
            "hero": [kf(a, HERO_P, HERO_TO_MIRROR, "wave", "shocked", bubble="LEFT = RIGHT?!"),
                     kf(clear, HERO_P, HERO_TO_MIRROR, "wave", "shocked"),
                     kf(b, HERO_P, HERO_TO_MIRROR, "wave", "shocked")],
            "reflection": hold(a, b, REFL_P, -0.5, "wave", "shocked"),
        },
    }


def scenes(T):
    B, END = T.B, T.END
    S2 = B["b3"] - 1    # living room: the secret + glove
    S3 = B["b5"] - 1    # bedroom: raise your right hand
    S4 = B["b7"] - 1    # bedroom: turn around
    S5 = B["b8"] - 1    # classroom: HELLO / OLLEH, up stays up
    S6 = B["b10"] - 1   # living room: mirror is honest
    S7 = B["b11"] - 1   # loop

    out = [hook_scene(T, 0, S2, "hook")]

    # 2. LIVING ROOM - front/back flip, glove inside out -------------------
    out.append({
        "id": "secret", "location": "living_room", "variant": "blue",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda x, y: close_up(x, y, HERO_P),
            lambda x, y: medium(x, y, [0.0, 0, -0.6], dist=21.0, height=6.6, fov=54),
            lambda x, y: close_up(x, y, REFL_P, dist=8.0),
        ], target_sec=2.5),
        "fx": mirror_fx(S2, S3)
              + glove_fx(S2, S3, "glove-real", -4.7, 7.6, 0.6, "#DC2626", +1)
              + glove_fx(S2, S3, "glove-mirror", 4.55, 7.6, -2.2, "#FCA5A5", -1),
        "characters": {
            "hero": [kf(S2, HERO_P, 0.35, "idle", "deadpan"),
                     kf(B["b4"], HERO_P, 0.35, "celebrate", "smile"),
                     kf(S3, HERO_P, 0.35, "celebrate", "smile")],
            "reflection": [kf(S2, REFL_P, -0.35, "idle", "deadpan"),
                           kf(B["b4"], REFL_P, -0.35, "celebrate", "smile"),
                           kf(S3, REFL_P, -0.35, "celebrate", "smile")],
        },
    })

    # 3. BEDROOM - raise right hand / reflection raises its left -----------
    out.append({
        "id": "raise", "location": "bedroom", "variant": "blue",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda x, y: medium(x, y, [0.0, 0, -0.6], dist=21.0, height=6.6, fov=54),
            lambda x, y: close_up(x, y, REFL_P, dist=8.0),
            lambda x, y: medium(x, y, [-0.4, 0, 0], dist=18.5, height=6.2, fov=52),
        ], target_sec=2.5),
        "fx": mirror_fx(S3, S4),
        "characters": {
            "hero": [kf(S3, HERO_P, HERO_TO_MIRROR, "wave", "smile"),
                     kf(B["b6"], HERO_P, HERO_TO_MIRROR, "point", "smile"),
                     kf(S4, HERO_P, HERO_TO_MIRROR, "point", "smile")],
            "reflection": [kf(S3, REFL_P, -0.5, "wave", "smile"),
                           kf(B["b6"], REFL_P, REFL_TO_HERO, "point", "smile"),
                           kf(S4, REFL_P, REFL_TO_HERO, "point", "smile")],
        },
    })

    # 4. BEDROOM - turn around: left and right trade places ----------------
    turn_mid = S4 + 40
    out.append({
        "id": "turn", "location": "bedroom", "variant": "blue",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda x, y: medium(x, y, [0.0, 0, -0.6], dist=21.0, height=6.6, fov=54),
            lambda x, y: close_up(x, y, HERO_P),
            lambda x, y: medium(x, y, [0.0, 0, -0.6], dist=19.0, height=6.4, fov=52),
        ], target_sec=2.0),  # 2.5 rounds this scene to one 3.7 s shot (rule fail)
        "fx": mirror_fx(S4, S5),
        "characters": {
            # in-place rotation only, no translation (locomotion rule)
            "hero": [kf(S4, HERO_P, HERO_TO_MIRROR, "idle", "smile"),
                     kf(turn_mid, HERO_P, 0.0, "idle", "shocked"),
                     kf(turn_mid + 12, HERO_P, 0.0, "celebrate", "laugh"),
                     kf(S5, HERO_P, 0.0, "celebrate", "laugh")],
            "reflection": [kf(S4, REFL_P, -0.5, "idle", "smile"),
                           kf(turn_mid, REFL_P, math.pi, "idle", "shocked"),
                           kf(turn_mid + 12, REFL_P, math.pi, "celebrate", "laugh"),
                           kf(S5, REFL_P, math.pi, "celebrate", "laugh")],
        },
    })

    # 5. CLASSROOM - HELLO reads OLLEH; up stays up -------------------------
    hop = B["b9"] + 25
    out.append({
        "id": "shirt", "location": "classroom",
        "boardText": ["HELLO", "OLLEH", "UP STAYS UP"],
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda x, y: shot(x, y, [0, 7.4, 23], [0, 7.4, 23], [0, 4.8, -1], [0, 4.8, -1], 58),
            lambda x, y: close_up(x, y, [-0.5, 0, 0.5]),
            lambda x, y: close_up(x, y, [4.0, 0, 0.5]),
        ], target_sec=2.5),
        "characters": {
            "hero": [kf(S5, [-0.5, 0, 0.5], 0.3, "point", "shocked"),
                     kf(B["b9"], [-0.5, 0, 0.5], 0.3, "idle", "smile"),
                     kf(hop, [-0.5, 1.1, 0.5], 0.3, "jump", "laugh"),
                     kf(hop + 14, [-0.5, 0, 0.5], 0.3, "idle", "smile"),
                     kf(S6, [-0.5, 0, 0.5], 0.3, "idle", "smile")],
            "teacher": [kf(S5, [4.0, 0, 0.5], -0.4, "point", "deadpan", "pointer"),
                        kf(B["b9"], [4.0, 0, 0.5], -0.4, "idle", "smile"),
                        kf(hop, [4.0, 1.1, 0.5], -0.4, "jump", "laugh"),
                        kf(hop + 14, [4.0, 0, 0.5], -0.4, "idle", "smile"),
                        kf(S6, [4.0, 0, 0.5], -0.4, "idle", "smile")],
        },
    })

    # 6. LIVING ROOM - the mirror is honest ---------------------------------
    out.append({
        "id": "honest", "location": "living_room", "variant": "blue",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda x, y: medium(x, y, [0.0, 0, -0.6], dist=21.0, height=6.6, fov=54),
            lambda x, y: close_up(x, y, REFL_P, dist=8.0),
            lambda x, y: medium(x, y, [-0.4, 0, 0], dist=18.5, height=6.2, fov=52),
        ], target_sec=2.5),
        "fx": mirror_fx(S6, S7),
        "characters": {
            # hero back to the mirror again so the wave stays mirrored
            "hero": [kf(S6, HERO_P, HERO_TO_MIRROR, "wave", "smile"),
                     kf(S7, HERO_P, HERO_TO_MIRROR, "wave", "smile")],
            "reflection": [kf(S6, REFL_P, -0.5, "wave", "smile"),
                           kf(S7, REFL_P, -0.5, "wave", "smile")],
        },
    })

    # 7. LOOP - hook framing/pose/bubble again ------------------------------
    out.append(hook_scene(T, S7, END, "loop"))
    return out
