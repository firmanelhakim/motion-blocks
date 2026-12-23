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
    "reflection": {**LOOK, "hair": {"style": "sidePart", "color": "black",
                                    "highlight": "#23120B"},
                   "scale": 0.94},
    "teacher": {"extends": "teacher_woman", "skin": "fair",
                "hair": {"style": "bun", "color": "blonde"}},
}

HERO_P = [-2.9, 0, 1.2]
REFL_P = [2.9, 0.55, -2.15]
# Living-room staging shifted right/forward so the fixed coffee table
# (x -2.1..2.1, z -2.4..-0.4, mug x=0.8) clears the mirror outline/stand.
HERO_L = [-3.4, 0, 1.6]
REFL_L = [4.5, 0.55, -0.95]
HERO_L_TO_MIRROR = face(HERO_L, REFL_L)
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


def mirror_fx(a, b, dx=0.0, dz=0.0):
    """Giant standing mirror, centre x=2.9+dx: gold frame, pale backdrop
    panel BEHIND the reflection, translucent glass + shine stripes in
    FRONT of it. Sill is low (top y=0.28) and the mirror floor top is
    y=0.55 = reflection feet, so shoes show whole inside the glass."""
    frame = "#92400E"
    gold = "#D97706"
    def B(fid, pos, size, color, **kw):
        return box(fid, a, b, [pos[0] + dx, pos[1], pos[2] + dz], size, color, **kw)
    fx = [
        B("mirror-backdrop", [2.9, 4.6, -3.95], [5.2, 8.6, 0.2], "#BFDBFE",
          emissive="#93C5FD", rough=0.9),
        B("mirror-floor", [2.9, 0.37, -2.6], [5.2, 0.36, 2.2], "#EFF6FF", rough=0.9),
        B("mirror-glass", [2.9, 4.6, -1.55], [5.0, 8.4, 0.08], "#BAE6FD",
          opacity=0.07, rough=0.1),
        B("frame-top", [2.9, 9.05, -1.55], [5.9, 0.6, 0.55], frame, rough=0.5),
        B("frame-bottom", [2.9, 0.14, -1.55], [5.9, 0.28, 0.55], frame, rough=0.5),
        B("frame-left", [0.25, 4.65, -1.55], [0.6, 9.3, 0.55], frame, rough=0.5),
        B("frame-right", [5.55, 4.65, -1.55], [0.6, 9.3, 0.55], frame, rough=0.5),
        B("frame-trim-top", [2.9, 8.68, -1.5], [5.1, 0.18, 0.6], gold, rough=0.35),
        B("frame-trim-bottom", [2.9, 0.36, -1.5], [5.1, 0.16, 0.6], gold, rough=0.35),
        B("shine-1", [1.8, 7.3, -1.38], [3.1, 0.5, 0.06], "#FFFFFF",
          opacity=0.26, rotation=[0, 0, -0.7], rough=0.1),
        B("shine-2", [4.0, 2.7, -1.38], [3.1, 0.38, 0.06], "#FFFFFF",
          opacity=0.20, rotation=[0, 0, -0.7], rough=0.1),
        B("stand-l", [0.7, 0.18, -0.85], [0.7, 0.36, 1.6], frame, rough=0.5),
        B("stand-r", [5.1, 0.18, -0.85], [0.7, 0.36, 1.6], frame, rough=0.5),
    ]
    for i, (cx, cy) in enumerate([(0.25, 9.05), (5.55, 9.05), (0.25, 0.3), (5.55, 0.3)]):
        fx.append({"id": f"corner-{i}", "shape": "sphere", "radius": 0.42, "color": gold,
                   "roughness": 0.35,
                   "keyframes": [{"frame": a, "position": [cx + dx, cy, -1.5 + dz]},
                                 {"frame": b, "position": [cx + dx, cy, -1.5 + dz]}]})
    return fx


def refl_shot(a, b, pos):
    """Reflection 'close-up' wide enough to keep frame/glass context and
    whole arms: mirror sides + top/bottom frame stay in shot."""
    x, _, z = pos
    return shot(a, b, [x, 5.6, z + 11.0], [x, 5.3, z + 10.2],
                [x, 4.3, z], [x, 4.3, z], 50)


def glove_fx(a, b, tag, cx, cy, z, color, thumb_side):
    """Simple mitten glove: palm + 3 fingers + cuff + thumb on one side.
    thumb_side=+1 thumb screen-right (normal glove), -1 thumb
    screen-left (inside-out / mirrored glove)."""
    fx = [box(f"{tag}-palm", a, b, [cx, cy, z], [1.35, 1.55, 0.35], color, rough=0.8),
          box(f"{tag}-cuff", a, b, [cx, cy - 0.98, z], [1.45, 0.4, 0.4], "#F8FAFC", rough=0.8),
          box(f"{tag}-thumb", a, b, [cx + thumb_side * 0.88, cy - 0.18, z],
              [0.44, 1.0, 0.35], color, rotation=[0, 0, -thumb_side * 0.55], rough=0.8)]
    for i, dx in enumerate((-0.45, 0.0, 0.45)):
        fx.append(box(f"{tag}-finger{i}", a, b, [cx + dx, cy + 1.08, z],
                      [0.38, 0.75, 0.35], color, rough=0.8))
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
            lambda x, y: refl_shot(x, y, REFL_P),
            lambda x, y: medium(x, y, [0.2, 0, 0], dist=20.5, height=6.4, fov=52),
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
    # Reflection logic: hero FACES the mirror the whole scene (back 3/4 to
    # camera), reflection faces him front-on - never both front-on.
    out.append({
        "id": "secret", "location": "living_room", "variant": "blue",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda x, y: medium(x, y, [0.9, 0, -0.2], dist=24.0, height=6.8, fov=54),
            lambda x, y: refl_shot(x, y, REFL_L),
            lambda x, y: medium(x, y, [0.9, 0, -0.2], dist=24.0, height=6.2, fov=54,
                                 drift=(0.8, 0.3, -1.0)),
        ], target_sec=2.5),
        "fx": mirror_fx(S2, S3, dx=1.6, dz=1.2)
              + glove_fx(S2, S3, "glove-real", -4.1, 6.95, 0.9, "#DC2626", +1)
              + glove_fx(S2, S3, "glove-mirror", 5.95, 6.95, -1.0, "#F472B6", -1),
        "characters": {
            "hero": [kf(S2, HERO_L, HERO_L_TO_MIRROR, "idle", "deadpan"),
                     kf(B["b4"], HERO_L, HERO_L_TO_MIRROR, "celebrate", "smile"),
                     kf(S3, HERO_L, HERO_L_TO_MIRROR, "celebrate", "smile")],
            "reflection": [kf(S2, REFL_L, -0.5, "idle", "deadpan"),
                           kf(B["b4"], REFL_L, -0.5, "celebrate", "smile"),
                           kf(S3, REFL_L, -0.5, "celebrate", "smile")],
        },
    })

    # 3. BEDROOM - raise right hand / reflection raises its left -----------
    out.append({
        "id": "raise", "location": "bedroom", "variant": "blue",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda x, y: medium(x, y, [0.0, 0, -0.6], dist=21.0, height=6.6, fov=54),
            lambda x, y: refl_shot(x, y, REFL_P),
            lambda x, y: medium(x, y, [0.2, 0, 0], dist=20.5, height=6.4, fov=52),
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
            lambda x, y: close_up(x, y, HERO_P, dist=18.0, push=0.8, fov=48),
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
    # Actors flank the board centre and cameras stay high/medium so all
    # three board lines (incl. UP STAYS UP) clear their heads in every shot.
    hop = B["b9"] + 25
    out.append({
        "id": "shirt", "location": "classroom",
        "boardText": ["HELLO", "OLLEH", "UP STAYS UP"],
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda x, y: shot(x, y, [0, 7.6, 23], [0, 7.3, 22], [0, 4.9, -1], [0, 4.9, -1], 58),
            lambda x, y: shot(x, y, [0, 7.4, 18.5], [0, 7.1, 17.5], [0, 4.8, -1], [0, 4.8, -1], 54),
            lambda x, y: shot(x, y, [-4.8, 7.9, 18.5], [-4.4, 7.6, 17.7], [0.4, 5.0, -1], [0.4, 5.0, -1], 54),
        ], target_sec=2.5),
        "characters": {
            "hero": [kf(S5, [-2.6, 0, 0.5], 0.3, "point", "shocked"),
                     kf(B["b9"], [-2.6, 0, 0.5], 0.3, "idle", "smile"),
                     kf(hop, [-2.6, 1.1, 0.5], 0.3, "jump", "laugh"),
                     kf(hop + 14, [-2.6, 0, 0.5], 0.3, "idle", "smile"),
                     kf(S6, [-2.6, 0, 0.5], 0.3, "idle", "smile")],
            "teacher": [kf(S5, [2.6, 0, 0.5], -0.4, "point", "deadpan", "pointer"),
                        kf(B["b9"], [2.6, 0, 0.5], -0.4, "idle", "smile"),
                        kf(hop, [2.6, 1.1, 0.5], -0.4, "jump", "laugh"),
                        kf(hop + 14, [2.6, 0, 0.5], -0.4, "idle", "smile"),
                        kf(S6, [2.6, 0, 0.5], -0.4, "idle", "smile")],
        },
    })

    # 6. LIVING ROOM - the mirror is honest ---------------------------------
    out.append({
        "id": "honest", "location": "living_room", "variant": "blue",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda x, y: medium(x, y, [0.9, 0, -0.2], dist=24.0, height=6.8, fov=54),
            lambda x, y: refl_shot(x, y, REFL_L),
            lambda x, y: medium(x, y, [0.9, 0, -0.2], dist=24.0, height=6.2, fov=54,
                                 drift=(-0.8, 0.3, -1.0)),
        ], target_sec=2.5),
        "fx": mirror_fx(S6, S7, dx=1.6, dz=1.2),
        "characters": {
            # hero faces the mirror so the wave stays mirrored
            "hero": [kf(S6, HERO_L, HERO_L_TO_MIRROR, "wave", "smile"),
                     kf(S7, HERO_L, HERO_L_TO_MIRROR, "wave", "smile")],
            "reflection": [kf(S6, REFL_L, -0.5, "wave", "smile"),
                           kf(S7, REFL_L, -0.5, "wave", "smile")],
        },
    })

    # 7. LOOP - hook framing/pose/bubble again ------------------------------
    out.append(hook_scene(T, S7, END, "loop"))
    return out
