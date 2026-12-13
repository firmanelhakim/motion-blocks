"""WHY DOES THUNDER ALWAYS SHOW UP LATE - character-led race Short.

Evening batch (the maintainer, 2026-12-03): video 3 of 3.
Lead: GRANDPA (fresh cast - no Max/Mia/Nia/Bolt Boy/Wingo/Noob/teacher/Mom/Tim/
Maya/Kai/bully). Solo story. The supplied script said Wingo - recast to Grandpa
everywhere, narration names changed to match.

The science: light ~186,282 mi/s, sound ~343 m/s (ratio ~874,000x - "almost a
million times slower"), 5 s = 1 mile, 3 s = 1 km. Takeaway stated plainly in
the narration: every five seconds between flash and boom = one mile away.

SAME counting rule as the lightning explainer Short
- the maintainer decided to build it anyway (different format: 42s character-led race
vs 56s explainer). Staging is deliberately DIFFERENT from lightning.py: no
classroom, no two kids on the street, Grandpa solo - porch + living-room
window instead. No split-screen (engine does not support it): the bolt in the
sky, Grandpa counting at the window, thunder arriving and rattling the window.
The live timer was NOT built - the count is caption beats + chat bubbles
("One Mississippi..." style).

Staging: house (yellow porch) + street for the storm, living_room (yellow,
night) for the count / BOOM / takeaway - Grandpa stands at the LEFT window
(x -7.5, in front of the glowing window at x -8.4). Storm dressing reuses
lightning.py's STORM_FX (LightningBolt + Rainfall + cloud slabs).

Build:   venv/bin/python scripts/make_short.py stories/thunder_race.py --stills
Render:  node scripts/render.mjs story thunder_race --port 3051 (stills + ffmpeg; never renderMedia)
"""
from shorts.scene import HALF, OFF, close_up, cover, face, hold, kf, medium, shot, static_shot, wide  # noqa: F401

TITLE = "WHY DOES THUNDER ALWAYS SHOW UP LATE"

# 1. SCRIPT ------------------------------------------------------------------
BEATS = [
    {"id": "b0", "text": "In this storm, a bolt of lightning and a clap of thunder start a race to reach Grandpa's window.", "pause": 0.08},
    {"id": "b1", "text": "Both leave the same dark cloud at the exact same second.", "pause": 0.08},
    {"id": "b2", "text": "Lightning streaks across the sky at 186,000 miles per second and hits Grandpa's eyes right away.", "pause": 0.10},
    {"id": "b3", "text": "Meanwhile, thunder is stuck crawling through thick air - almost a million times slower -", "pause": 0.10},
    {"id": "b4", "text": "shoving air molecules out of the way just to move forward.", "pause": 0.10},
    {"id": "b5", "text": "Grandpa counts one... two... three... four... five -", "pause": 0.12},
    {"id": "w1", "text": "BOOM!", "voice": "am_michael", "shout": True, "pause": 0.12},
    {"id": "b6", "text": "Finally, the sound waves rattle his window, a full mile behind.", "pause": 0.10},
    {"id": "b7", "text": "Every five seconds you count between flash and boom means the storm is one mile away.", "pause": 0.10},
    {"id": "b8", "text": "Try counting during the next storm!", "pause": 0.30},
]

# 2. MUSIC + SFX ---------------------------------------------------------------
MUSIC = {
    "file": "music/lightning.wav",
    "under_voice": 0.022,
    "gaps": 0.05,
    "dropouts": [("b5.end-0.2", "w1.end")],
}

SFX = [
    ("b0+0.5", "whoosh"),
    ("b2", "sparkle"),
    ("b4", "swish"),
    ("b5", "riser", {"dur": 2.5}),
    ("w1", "impact"),
    ("b6+0.3", "thud"),
    ("b7+0.5", "reveal"),
    ("b8+0.3", "sparkle"),
]

# 3. CAST ----------------------------------------------------------------------
CAST = {
    "grandpa": "grandpa",
}


# 4. SCENES ---------------------------------------------------------------------
def scenes(T):
    B, E, END = T.B, T.E, T.END

    S2 = B["b1"] - 1    # street storm: the race leaves the cloud
    S3 = B["b3"] - 1    # house porch: thunder crawling, Grandpa waiting
    S4 = B["b5"] - 1    # living room, night: the count at the window
    S5 = B["b7"] - 1    # living room, night: the takeaway + CTA

    GP_PORCH = [-3.5, 0, -2.6]  # yellow porch, between the columns (x -2/-5), in front of the left window — NOT x -2 (a column stands there and splits the face in close-up, found in preview round 1)
    GP_STREET = [-2, 0, 0.5]    # sidewalk in front of the house
    GP_WINDOW = [-7.5, 0, -4.0]  # living room, in front of the LEFT window (x -8.4)

    # Storm dressing, shared by the outdoor scenes: one jagged bolt, a sheet of
    # slanted rain, dark cloud slabs overhead (same parts as lightning.py).
    # Street bolt strikes behind the actors (z -6, open sky); house bolt stands
    # in the yard (z -1) so the front wall (z -4) does not hide it.
    def storm_fx(bolt_x, bolt_z):
        return [
            {"id": "bolt", "shape": "lightning", "color": "#FEF08A",
             "keyframes": [{"frame": 0, "position": [bolt_x, 0, bolt_z]}]},
            {"id": "rain", "shape": "rain", "color": "#DBEAFE",
             "keyframes": [{"frame": 0, "position": [0, 0, 0]}]},
            {"id": "cloud1", "shape": "box", "size": [26, 3, 10], "color": "#0F172A",
             "roughness": 0.9, "keyframes": [{"frame": 0, "position": [0, 18, -8]}]},
            {"id": "cloud2", "shape": "box", "size": [18, 3, 8], "color": "#1E293B",
             "roughness": 0.9, "keyframes": [{"frame": 0, "position": [-9, 20, -4]}]},
            {"id": "cloud3", "shape": "box", "size": [16, 3, 8], "color": "#1E293B",
             "roughness": 0.9, "keyframes": [{"frame": 0, "position": [10, 19, -10]}]},
            {"id": "cloud4", "shape": "box", "size": [8, 2, 8], "color": "#0F172A",
             "roughness": 0.9, "keyframes": [{"frame": 0, "position": [-9, 16, -8]}]},
            {"id": "cloud5", "shape": "box", "size": [6, 1.5, 8], "color": "#1E293B",
             "roughness": 0.9, "keyframes": [{"frame": 0, "position": [9, 16.5, -8]}]},
        ]

    scenes = []

    # 1. HOOK - house porch, storm. Grandpa points up at the flashing sky -----
    scenes.append({
        "id": "hook", "location": "house", "variant": "yellow", "skyColor": "#1E293B", "isNight": True,
        "startFrame": 0, "endFrame": S2,
        "cameraShots": cover(0, S2, [lambda a, b: static_shot(a, b, [0, 7.4, 24.5], [0, 4.8, -0.5], 58),
                                      lambda a, b: close_up(a, b, GP_PORCH)]),
        "fx": storm_fx(6, -1),
        "characters": {
            "grandpa": hold(0, S2, GP_PORCH, 0.2, "point", "shocked"),
        },
    })

    # 2. RACE LEAVES THE CLOUD - street storm. Bolt flashes; Grandpa watches ---
    scenes.append({
        "id": "race", "location": "street", "skyColor": "#1E293B", "isNight": True,
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [lambda a, b: static_shot(a, b, [0, 7.4, 24.5], [0, 4.8, -0.5], 58),
                                       lambda a, b: close_up(a, b, GP_STREET),
                                       lambda a, b: shot(a, b, [-1, 3, 15], [-1, 3.5, 13], [3, 8, -6], [3, 8, -6], 58)]),
        "fx": storm_fx(3, -6),
        "characters": {
            "grandpa": [kf(S2, GP_STREET, 0.2, "point", "shocked"),
                        kf(B["b2"], GP_STREET, 0.2, "idle", "shocked"),
                        kf(S3, GP_STREET, 0.2, "idle", "smile")],
        },
    })

    # 3. TWIST - house porch. Thunder crawling; Grandpa waits at the window ----
    scenes.append({
        "id": "crawl", "location": "house", "variant": "yellow", "skyColor": "#1E293B", "isNight": True,
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [lambda a, b: static_shot(a, b, [0, 7.4, 24.5], [0, 4.8, -0.5], 58),
                                       lambda a, b: close_up(a, b, GP_PORCH),
                                       lambda a, b: medium(a, b, GP_PORCH)]),
        "fx": storm_fx(6, -1),
        "characters": {
            "grandpa": [kf(S3, GP_PORCH, 0, "idle", "deadpan", bubble="Any second now..."),
                        kf(S4, GP_PORCH, 0, "idle", "deadpan", bubble="Any second now...")],
        },
    })

    # 4. COUNT + BOOM - living room, night. Grandpa at the left window ---------
    # Count bubbles: one per number, split evenly across b5.
    c0, c1 = B["b5"], E["b5"]
    step = (c1 - c0) // 5
    count_kfs = []
    for i, word in enumerate(["One...", "Two...", "Three...", "Four...", "Five..."]):
        f = c0 + i * step
        count_kfs.append(kf(f, GP_WINDOW, 0, "point", "smile", bubble=word))
    count_kfs.append(kf(B["w1"], GP_WINDOW, 0, "idle", "shocked"))
    count_kfs.append(kf(B["b6"], GP_WINDOW, 0, "idle", "smile"))
    count_kfs.append(kf(S5, GP_WINDOW, 0, "idle", "smile"))

    mid_count = (S4 + c1) // 2
    boom_end = E["w1"] + 30
    scenes.append({
        "id": "count", "location": "living_room", "variant": "yellow", "isNight": True,
        "startFrame": S4, "endFrame": S5,
        "cameraShots": [
            medium(S4, mid_count, GP_WINDOW),
            close_up(mid_count, c1, GP_WINDOW),
            close_up(c1, boom_end, GP_WINDOW, shake=0.08),
            medium(boom_end, S5, GP_WINDOW),
        ],
        "characters": {
            "grandpa": count_kfs,
        },
    })

    # 5. TAKEAWAY + CTA - living room, night. Grandpa at the window ------------
    scenes.append({
        "id": "takeaway", "location": "living_room", "variant": "yellow", "isNight": True,
        "startFrame": S5, "endFrame": END,
        "cameraShots": cover(S5, END, [lambda a, b: medium(a, b, GP_WINDOW),
                                         lambda a, b: close_up(a, b, GP_WINDOW)]),
        "characters": {
            "grandpa": [kf(S5, GP_WINDOW, 0, "idle", "smile", bubble="5 seconds = 1 mile"),
                        kf(B["b8"], GP_WINDOW, 0, "wave", "smile"),
                        kf(END, GP_WINDOW, 0, "wave", "smile")],
        },
    })

    return scenes
