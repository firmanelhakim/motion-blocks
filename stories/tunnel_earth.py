"""WHAT IF YOU DUG A TUNNEL STRAIGHT THROUGH EARTH? - science explainer.

Evening batch, video 2 of 3. Month-plan topic 11 -
nothing like it has been built yet.

Cast (FRESH - the maintainer 2026-12-03): lead = schoolgirl, named "Zoe" (the supplied
script said Mia - name changed everywhere). Supporting: her dad (R6 dad preset)
grabs her hand at the exit. No Max, Mia, Nia, Bolt Boy, Wingo, Noob, teacher,
Mom, Tim, Maya, Kai, or bully.

Science (verified): max speed ~17,700 mph, one-way trip ~42 min, gravity flips
at the centre. Takeaway stated plainly in the narration.

Staging: location 'tunnel' (Phase 0, slim zip v9) - stacked-block shaft, sky
disc above (y=34), glowing core sphere below (outer rad 5.0 / heart 3.0,
half-sunk in the lava floor, top ~y=-5.8). Cameras MUST stay inside the shaft
(x,z within +-8) - any camera outside sees only the brown outer wall. Default
camera is the inside look-down ([1,30,2] -> [0,-12,-1], fov 55). No single
frame can show sky disc + core together - look-down shots, then look-up shots.
Falling actor uses the 'jump' anim. Heat-proof suit = orange colour variant
of the schoolgirl preset (zoe_suit), swapped in at the jump with the parking
trick. No speedometer/timer HUD was built - numbers ride in bubbles/captions:
bubble "18,000 mph!" on the speed beat, bubble "42 minutes!" on the exit beat.

Structure: hook (tunnel look-down, Zoe at the top edge, core far below) ->
suit + jump -> fall faster (bubble: speed) -> centre flip (gravity flips,
she slows all the way up) -> exit (house front yard: Zoe drops out of the
sky, dad grabs her hand) -> CTA (no loop ending - the maintainer has not asked for
one).

Build:   python scripts/make_short.py stories/tunnel_earth.py --stills
Render:  node scripts/render.mjs story tunnel_earth --port 3051
"""
from shorts.scene import HALF, OFF, face, hold, kf, shot, split_shots  # noqa: F401

TITLE = "WHAT IF YOU DUG A TUNNEL STRAIGHT THROUGH EARTH?"

# 1. SCRIPT ------------------------------------------------------------------
BEATS = [
    {"id": "b1", "text": "In this world, Zoe digs a tunnel straight through the middle of Earth.", "pause": 0.08},
    {"id": "b2", "text": "She puts on a heat-proof suit,", "pause": 0.08},
    {"id": "b2b", "text": "thick enough to handle the heat of the deep Earth.", "pause": 0.08},
    {"id": "b3", "text": "and jumps in.", "pause": 0.08},
    {"id": "b4", "text": "Gravity pulls her down, faster and faster,", "pause": 0.08},
    {"id": "b5", "text": "until she is falling at nearly eighteen thousand miles an hour.", "pause": 0.12},
    {"id": "b6", "text": "Then she hits the exact center,", "pause": 0.08},
    {"id": "b7", "text": "and suddenly, gravity flips.", "pause": 0.10},
    {"id": "b7b", "text": "At the very middle, there is no more down.", "pause": 0.10},
    {"id": "b8", "text": "Now the rest of the planet is behind her, pulling her backward,", "pause": 0.08},
    {"id": "b9", "text": "slowing her down the whole way up.", "pause": 0.10},
    {"id": "b9b", "text": "She climbs slower, and slower, until she almost stops.", "pause": 0.10},
    {"id": "b10", "text": "Forty-two minutes later, Zoe pops out the other side,", "pause": 0.08},
    {"id": "b11", "text": "floating in mid-air for one second, before someone grabs her hand.", "pause": 0.12},
    {"id": "b11b", "text": "Her dad was waiting on the other side all along.", "pause": 0.12},
    {"id": "b12", "text": "Without air slowing you down, a gravity tunnel is a free ride across the planet.", "pause": 0.10},
    {"id": "b13", "text": "Would you jump in? Yes or no?", "pause": 0.30},
]

# 2. MUSIC + SFX ---------------------------------------------------------------
MUSIC = {
    "file": "music/fallen-down.mp3",
    "under_voice": 0.022,
    "gaps": 0.05,
    "dropouts": [("b12", "b13.end")],
}

SFX = [
    ("b1", "whoosh"),
    ("b3", "whoosh"),
    ("b5+0.3", "pop", {"f": 700}),
    ("b6+0.2", "riser", {"dur": 1.8}),
    ("b7", "impact"),
    ("b10", "reveal"),
    ("b11+0.8", "pop", {"f": 500}),
    ("b13+0.5", "twist"),
]

# 3. CAST ----------------------------------------------------------------------
ZOE = {"extends": "schoolgirl"}  # bob black, navy uniform - recognisable all video
ZOE_SUIT = {"extends": "schoolgirl",
            "hair": {"style": "bob", "color": "black"},
            "top": {"style": "jacket", "color": "orange", "secondary": "yellow"},
            "bottom": {"style": "pants", "color": "orange"},
            "shoes": {"style": "boots", "color": "charcoal"}}
CAST = {
    "zoe": ZOE,
    "zoe_suit": ZOE_SUIT,
    "dad": "dad",
}

# Tunnel geometry: shaft interior x,z in [-8, 8]; sky disc y=34; core top ~y=-5.8.
# CAMERA LESSON (round 1 stills): cameras closer than ~8 studs to Zoe fill the
# frame with her torso, and shots aimed at her feet y show only legs - aim
# every tunnel close shot at her head/body centre (y + 2.5..4.4) from as far
# back inside the shaft as fits (corner-to-corner ~11 studs). The "tiny Zoe"
# hook only reads with her LOW (y~12) and the camera HIGH (y~30).
HOOK_POS = [0, 12, 0]    # hook: low, so she reads tiny against the core below
EDGE_POS = [0, 22, 0]     # top edge: suit + jump
FALL_MID = [0, 10, 0]
CENTRE = [0, -4, 0]       # just above the glowing core
RISE_END = [0, 6, 0]
YARD_ZOE = [-1.5, 0, 0]   # house front yard, Zoe's spot
YARD_DAD = [3.5, 0, 0]    # 5.0 studs from Zoe - spacing rule satisfied


# 4. SCENES ---------------------------------------------------------------------
def scenes(T):
    B, E, END = T.B, T.E, T.END

    S2 = B["b2"] - 1    # suit + jump
    S3 = B["b4"] - 1    # fall faster
    S4 = B["b6"] - 1    # centre flip
    S5 = B["b10"] - 1   # exit (house yard)
    S6 = B["b12"] - 1   # CTA (house yard)

    scenes = []

    # 1. HOOK - tunnel look-down: tiny Zoe at the top edge, glowing core far below
    scenes.append({
        "id": "hook", "location": "tunnel", "skyColor": "#1E293B",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": split_shots(0, S2, [
            lambda a, b: shot(a, b, [1, 30, 2], [1, 29, 2], [0, -12, -1], [0, -11, -1], 55),
            lambda a, b: shot(a, b, [-2, 28, 3], [-1, 27, 2], [0, 11, 0], [0, 10, 0], 55),
        ]),
        "characters": {
            "zoe": hold(0, S2, HOOK_POS, 0, "point", "smile"),
        },
    })

    # 2. SUIT + JUMP - Zoe in uniform at the edge, swaps to the orange suit as she jumps
    scenes.append({
        "id": "suit", "location": "tunnel", "skyColor": "#1E293B",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": split_shots(S2, S3, [
            lambda a, b: shot(a, b, [0, 26, 7.5], [0, 25.5, 7], [0, 26, 0], [0, 25.5, 0], 44),
            lambda a, b: shot(a, b, [2, 28, 3], [2, 26, 3], [0, 16, -1], [0, 13, -1], 55),
        ]),
        "characters": {
            "zoe": [kf(S2, EDGE_POS, 0, "idle", "smile"),
                    kf(B["b3"], EDGE_POS, 0, "idle", "smile"),
                    kf(B["b3"] + 1, OFF, 0, "idle", "smile")],
            "zoe_suit": [kf(B["b3"], OFF, 0, "jump", "shocked"),
                         kf(B["b3"] + 1, EDGE_POS, 0, "jump", "shocked"),
                         kf(S3, [0, 14, 0], 0, "jump", "shocked")],
        },
    })

    # 3. FALL FASTER - Zoe drops down the shaft, bubble carries the speed number
    scenes.append({
        "id": "fall", "location": "tunnel", "skyColor": "#1E293B",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": split_shots(S3, S4, [
            lambda a, b: shot(a, b, [2, 26, 3], [2, 22, 3], [0, 8, -1], [0, 2, -1], 55),
            lambda a, b: shot(a, b, [0, -2, 4], [0, -1, 4], [0, 30, -1], [0, 28, -1], 55),
            lambda a, b: shot(a, b, [6, 10, 6], [5, 8, 6], [0, 5, 0], [0, 3, 0], 55),
        ]),
        "characters": {
            "zoe_suit": [kf(S3, [0, 14, 0], 0, "jump", "shocked"),
                         kf(B["b5"], [0, 6, 0], 0, "jump", "panic", bubble="18,000 mph!"),
                         kf(S4, [0, 0, 0], 0, "jump", "panic")],
        },
    })

    # 4. CENTRE FLIP - she reaches the core, gravity flips, she slows all the way up
    scenes.append({
        "id": "flip", "location": "tunnel", "skyColor": "#1E293B",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": split_shots(S4, S5, [
            lambda a, b: shot(a, b, [0, 5, 7.5], [0, 4, 7], [0, -5, -1], [0, -5, -1], 55),
            lambda a, b: shot(a, b, [-5, 12, -5], [-4, 10, -5], [0, 0, 0], [0, -2, 0], 55),
            lambda a, b: shot(a, b, [0, -4, 4], [0, -2, 4], [0, 28, -1], [0, 26, -1], 55),
            lambda a, b: shot(a, b, [7, 10, 7], [6, 10, 7], [0, 7, 0], [0, 7, 0], 55),
        ]),
        "characters": {
            "zoe_suit": [kf(S4, [0, 0, 0], 0, "jump", "panic"),
                         kf(B["b7"], CENTRE, 0, "jump", "shocked", bubble="Gravity flips!"),
                         kf(B["b8"], CENTRE, 0, "jump", "shocked"),
                         kf(B["b9"], [0, 2, 0], 0, "jump", "smile"),
                         kf(S5, RISE_END, 0, "jump", "smile")],
        },
    })

    # 5. EXIT - the other side: a sunny front yard. Zoe drops out of the sky,
    # floats in mid-air, dad reaches up and grabs her hand.
    scenes.append({
        "id": "exit", "location": "house", "variant": "blue",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": split_shots(S5, S6, [
            lambda a, b: shot(a, b, [0, 10, 22], [0, 9, 21], [0, 6, 0], [0, 5, 0], 55),
            lambda a, b: shot(a, b, [1, 7, 14], [1, 6, 13], [0, 4, 0], [0, 3.5, 0], 50),
            lambda a, b: shot(a, b, [-1.5, 7, 11], [-1.5, 6.5, 10.5], [-1.5, 4.5, 0], [-1.5, 4.5, 0], 50),
        ]),
        "characters": {
            "zoe_suit": [kf(S5, [-1.5, 10, 0], 0, "jump", "shocked", bubble="42 minutes!"),
                         kf(B["b11"], [-1.5, 5, 0], 0, "jump", "shocked"),
                         kf(B["b11"] + 30, [-1.5, 2.5, 0], 0, "idle", "smile"),
                         kf(S6, [-1.5, 2.5, 0], 0, "idle", "smile")],
            "dad": hold(S5, S6, YARD_DAD, face(YARD_DAD, YARD_ZOE), "wave", "smile"),
        },
    })

    # 6. CTA - Zoe lands beside dad; the takeaway, then the question.
    scenes.append({
        "id": "cta", "location": "house", "variant": "blue",
        "startFrame": S6, "endFrame": END,
        "cameraShots": split_shots(S6, END, [
            lambda a, b: shot(a, b, [1, 7, 14], [1, 6.5, 13], [1, 4, 0], [1, 4, 0], 50),
            lambda a, b: shot(a, b, [-1.5, 5, 8], [-1.5, 4.8, 7.5], [-1.5, 4.4, 0], [-1.5, 4.4, 0], 44),
            lambda a, b: shot(a, b, [-1, 5, 7], [-1, 4.8, 6.5], [3.5, 4.4, 0], [3.5, 4.4, 0], 44),
        ]),
        "characters": {
            "zoe_suit": [kf(S6, [-1.5, 2.5, 0], 0, "idle", "smile"),
                         kf(B["b12"] + 15, YARD_ZOE, 0, "idle", "smile"),
                         kf(B["b13"], YARD_ZOE, 0, "idle", "laugh"),
                         kf(END, YARD_ZOE, 0, "idle", "laugh")],
            "dad": [kf(S6, YARD_DAD, face(YARD_DAD, YARD_ZOE), "wave", "smile"),
                    kf(B["b13"], YARD_DAD, face(YARD_DAD, YARD_ZOE), "wave", "laugh"),
                    kf(END, YARD_DAD, face(YARD_DAD, YARD_ZOE), "wave", "laugh")],
        },
    })

    return scenes
