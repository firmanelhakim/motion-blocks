"""A SPORTS CAR COSTS 412 HOURS IN THIS ECONOMY - One Strange Rule batch.

Script 9 of 10 (the maintainer, 2026-12-14): currency is time spent waiting in
line; a founder's ZeroWait app eliminates waiting and crashes the economy.

Cast (fresh): lead = ClassicNoob founder. Queue of R6 townsfolk reused
across scenes; line-stander billionaire in a suit.

Staging: sports car = red fx boxes (body, cabin, spoiler) + sphere wheels,
"412 HOURS" chat bubble; queues = R6 lines facing the shop wall / DMV sign
(school_exterior with schoolName "DMV", gold facet statues, red rope boxes);
app launch = queue walks off, "00:00" bubble; crash = new queue outside the
founder. Loop ending mirrors the hook car + queue framing.

Build: python scripts/make_short.py stories/waiting_line_money.py --stills
"""
from shorts.scene import HALF, OFF, cover, face, hold, kf, medium, shot, static_shot, wide  # noqa: F401

TITLE = "A SPORTS CAR COSTS 412 HOURS IN THIS ECONOMY"

BEATS = [
    {"id": "b1", "text": "A sports car costs 412 hours here, and nobody uses money.", "pause": 0.10},
    {"id": "b2", "text": "In this town, the only currency is time you've spent waiting in line.", "pause": 0.08},
    {"id": "b3", "text": "And one founder is about to launch his dream app.", "pause": 0.10},
    {"id": "b4", "text": "Professional line-standers are billionaires, renting out their patience by the hour.", "pause": 0.08},
    {"id": "b5", "text": "The DMV is treated like a luxury bank.", "pause": 0.08},
    {"id": "b6", "text": "Shoppers fight for the slowest grocery lane to build savings.", "pause": 0.10},
    {"id": "b7", "text": "Everyone assumed humans would always have to wait.", "pause": 0.10},
    {"id": "b8", "text": "Then he released an app that scheduled every errand perfectly,", "pause": 0.08},
    {"id": "b9", "text": "eliminating wait times across the entire city overnight.", "pause": 0.10},
    {"id": "b10", "text": "No lines meant nobody could earn a single minute.", "pause": 0.08},
    {"id": "b11", "text": "People lined up outside his office just to afford lunch.", "pause": 0.12},
    {"id": "b12", "text": "Because where waiting is money, a line to a brick wall is how you get rich when...", "pause": 0.30},
]

MUSIC = {"file": "music/light-speed.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b7", "b8.end")]}

SFX = [
    ("b1", "whoosh"),
    ("b1+0.8", "sparkle"),
    ("b2+0.4", "pop", {"f": 500}),
    ("b3+0.5", "ding_dong"),
    ("b4", "sparkle"),
    ("b5+0.4", "pop", {"f": 650}),
    ("b6", "whoosh"),
    ("b7", "bell_low"),
    ("b8+0.4", "riser", {"dur": 1.8}),
    ("b9", "pop_down"),
    ("b10", "sad"),
    ("b11+0.5", "pop", {"f": 450}),
    ("b12+0.8", "twist"),
]

CAST = {
    "founder": {"kit": "classicnoob"},
    "rich": {"extends": "principal", "hair": {"style": "slickBack", "color": "goldenBlonde"},
             "top": {"style": "suit", "color": "navy", "secondary": "gold"},
             "accessories": ["sunglasses"]},
    "q1": {"extends": "real_mom", "hair": {"style": "wavyLong", "color": "auburn"},
           "top": {"style": "blouse", "color": "rose"}},
    "q2": {"extends": "dad", "hair": {"style": "buzz", "color": "black"},
           "top": {"style": "polo", "color": "olive"}},
    "q3": {"extends": "teen_girl", "hair": {"style": "pigtails", "color": "blue"},
           "top": {"style": "hoodie", "color": "cyan", "secondary": "white"}},
    "q4": {"extends": "grandpa", "hair": {"style": "grandpa", "color": "white"},
           "top": {"style": "sweater", "color": "brown"}},
}

QUEUE_X = -4.6
QUEUE_Z = [-2.2, 2.4, 7.0]  # 4.6 studs apart, facing the shop wall (-Z)


def sports_car(prefix, start, end, x, z):
    fx = [
        {"id": prefix + "body", "shape": "box", "size": [5.6, 1.0, 2.4],
         "color": "#DC2626", "roughness": 0.25,
         "keyframes": [{"frame": start, "position": [x, 0.95, z]},
                       {"frame": end, "position": [x, 0.95, z]}]},
        {"id": prefix + "nose", "shape": "box", "size": [1.6, 0.55, 2.2],
         "color": "#B91C1C", "roughness": 0.25,
         "keyframes": [{"frame": start, "position": [x + 3.2, 0.72, z]},
                       {"frame": end, "position": [x + 3.2, 0.72, z]}]},
        {"id": prefix + "cabin", "shape": "box", "size": [2.4, 0.8, 2.0],
         "color": "#111827", "roughness": 0.15,
         "keyframes": [{"frame": start, "position": [x - 0.3, 1.78, z]},
                       {"frame": end, "position": [x - 0.3, 1.85, z]}]},
        {"id": prefix + "spoiler", "shape": "box", "size": [0.5, 0.18, 2.5],
         "color": "#7F1D1D", "roughness": 0.3,
         "keyframes": [{"frame": start, "position": [x - 2.9, 1.75, z]},
                       {"frame": end, "position": [x - 2.9, 1.75, z]}]},
    ]
    for i, (dx, dz) in enumerate([(1.9, 1.25), (1.9, -1.25), (-1.9, 1.25), (-1.9, -1.25)]):
        fx.append({"id": f"{prefix}wheel{i}", "shape": "sphere", "radius": 0.62,
                   "color": "#111827", "roughness": 0.6,
                   "keyframes": [{"frame": start, "position": [x + dx, 0.62, z + dz]},
                                 {"frame": end, "position": [x + dx, 0.62, z + dz]}]})
    return fx


def gold_stack(prefix, start, end, x, z):
    fx = []
    for i, (dx, dy) in enumerate([(0, 0.35), (1.15, 0.35), (0.55, 1.05)]):
        fx.append({"id": f"{prefix}{i}", "shape": "box", "size": [1.05, 0.62, 0.7],
                   "color": "#FBBF24", "roughness": 0.3,
                   "emissive": "#92400E", "emissiveIntensity": 0.25,
                   "keyframes": [{"frame": start, "position": [x + dx, dy, z]},
                                 {"frame": end, "position": [x + dx, dy, z]}]})
    return fx


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # currency rule + founder (street)
    S3 = B["b4"] - 1    # line-stander billionaire (shop queue)
    S4 = B["b5"] - 1    # DMV luxury bank (school_exterior as DMV)
    S5 = B["b6"] - 1    # slowest grocery lane fight (shop)
    S6 = B["b8"] - 1    # app launch, lines vanish (street)
    S7 = B["b10"] - 1   # crash: queue outside founder office (shop)
    S8 = B["b12"] - 1   # loop hook mirror

    FOUNDER_P = [3.4, 0, 3.2]
    scenes = []

    # 1. HOOK - shop: sports car, 412 HOURS bubble, queue to a blank wall
    scenes.append({
        "id": "hook", "location": "shop",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": cover(0, S2, [
            lambda a, b: shot(a, b, [-6.5, 7.2, 17.5], [-6.0, 6.9, 16.8], [0.5, 3.0, 0.5], [0.5, 3.0, 0.5], 54),
            lambda a, b: shot(a, b, [5.5, 5.6, 16], [5.0, 5.3, 15], [1.5, 3.2, 1], [1.5, 3.2, 1], 52),
        ]),
        "fx": sports_car("car", 0, S2, 3.2, -1.6),
        "characters": {
            "founder": [kf(0, [0.2, 0, 2.6], 0.45, "point", "smile", bubble="412 HOURS"),
                        kf(S2, [0.2, 0, 2.6], 0.45, "point", "smile")],
            "q1": hold(0, S2, [QUEUE_X, 0, QUEUE_Z[0]], 3.14, "idle", "deadpan"),
            "q2": hold(0, S2, [QUEUE_X, 0, QUEUE_Z[1]], 3.14, "idle", "deadpan"),
            "q3": hold(0, S2, [QUEUE_X, 0, QUEUE_Z[2]], 3.14, "idle", "deadpan"),
        },
    })

    # 2. STAKES - street: founder + phone, ZeroWait pitch
    scenes.append({
        "id": "founder", "location": "street",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: medium(a, b, FOUNDER_P, dist=12.5),
            lambda a, b: wide(a, b, [0, 0, 1], 21),
        ]),
        "fx": [{"id": "phone", "shape": "blank-phone", "scale": 0.26, "color": "#111827",
                "keyframes": [{"frame": S2, "position": [4.7, 2.8, 4.4]},
                              {"frame": S3, "position": [4.7, 2.8, 4.4]}]}],
        "characters": {
            "founder": [kf(S2, FOUNDER_P, 0.3, "point", "smile", bubble="ZeroWait app!"),
                        kf(S3, FOUNDER_P, 0.3, "celebrate", "smile")],
            "q1": hold(S2, S3, [-3.8, 0, 0.6], 3.14, "idle", "deadpan"),
            "q2": hold(S2, S3, [-3.8, 0, 5.2], 3.14, "idle", "deadpan"),
        },
    })

    # 3. BILLIONAIRE - shop queue front: suit, gold, sunglasses
    scenes.append({
        "id": "billionaire", "location": "shop",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda a, b: shot(a, b, [-7.5, 7.2, 16.5], [-7.0, 6.9, 15.8], [-2.0, 3.0, 0.5], [-2.0, 3.0, 0.5], 54),
            lambda a, b: medium(a, b, [-2.2, 0, -0.6], dist=12.5),
        ]),
        "fx": gold_stack("gold", S3, S4, -0.6, -2.4),
        "characters": {
            "rich": [kf(S3, [-2.2, 0, -0.6], 0.35, "celebrate", "cool", bubble="10,000 hours rich."),
                     kf(S4, [-2.2, 0, -0.6], 0.35, "celebrate", "cool")],
            "q1": hold(S3, S4, [QUEUE_X - 1.6, 0, QUEUE_Z[1]], 3.14, "idle", "deadpan"),
            "q2": hold(S3, S4, [QUEUE_X - 1.6, 0, QUEUE_Z[2]], 3.14, "idle", "deadpan"),
        },
    })

    # 4. DMV BANK - school exterior relabelled DMV, gold statues, velvet rope
    statues = [{"id": f"statue{i}", "shape": "facet", "radius": 1.15, "detail": 0,
                "color": "#F59E0B", "roughness": 0.3,
                "emissive": "#92400E", "emissiveIntensity": 0.3,
                "keyframes": [{"frame": S4, "position": [sx, 1.15, -3.4]},
                              {"frame": S5, "position": [sx, 1.15, -3.4]}]}
               for i, sx in enumerate([-5.6, 5.6])]
    ropes = [{"id": f"rope{i}", "shape": "box", "size": [2.6, 0.22, 0.22],
              "color": "#991B1B", "roughness": 0.8,
              "keyframes": [{"frame": S4, "position": [rx, 1.55, 0.6]},
                            {"frame": S5, "position": [rx, 1.55, 0.6]}]}
             for i, rx in enumerate([-3.4, 0.0, 3.4])]
    scenes.append({
        "id": "dmv", "location": "school_exterior", "schoolName": "DMV",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: wide(a, b, [0, 0, 1], 23),
            lambda a, b: shot(a, b, [-4, 6, 17], [-3.5, 5.7, 16], [0, 3.8, 0], [0, 3.8, 0], 54),
        ]),
        "fx": statues + ropes,
        "characters": {
            "q1": hold(S4, S5, [-2.3, 0, 2.6], 3.14, "idle", "smile"),
            "q2": hold(S4, S5, [2.3, 0, 2.6], 3.14, "idle", "smile"),
            "q3": [kf(S4, [0, 0, 6.8], 3.14, "idle", "smile", bubble="Luxury waiting."),
                   kf(S5, [0, 0, 6.8], 3.14, "idle", "smile")],
        },
    })

    # 5. SLOWEST LANE - shop: shoppers sprint to join the longest queue
    scenes.append({
        "id": "slow_lane", "location": "shop",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: shot(a, b, [-8, 7.8, 18.5], [-7.5, 7.5, 17.8], [-1.0, 3.0, 2.0], [-1.0, 3.0, 2.0], 54),
            lambda a, b: shot(a, b, [2.5, 6.2, 15], [2.1, 5.9, 14.3], [-4.2, 3.2, 3.5], [-4.2, 3.2, 3.5], 52),
        ]),
        "characters": {
            "q1": hold(S5, S6, [QUEUE_X, 0, QUEUE_Z[0]], 3.14, "idle", "smile"),
            "q2": hold(S5, S6, [QUEUE_X, 0, QUEUE_Z[1]], 3.14, "idle", "smile"),
            "q3": [kf(S5, [5.6, 0, 7.4], -HALF, "sprint", "panic", bubble="Slowest lane!"),
                   kf(B["b6"] + 44, [QUEUE_X + 0.4, 0, QUEUE_Z[2]], -HALF, "sprint", "panic"),
                   kf(S6, [QUEUE_X, 0, QUEUE_Z[2]], 3.14, "idle", "laugh")],
            "q4": [kf(S5, [6.2, 0, 2.8], -HALF, "sprint", "shocked"),
                   kf(S6, [1.2, 0, QUEUE_Z[1]], -HALF, "sprint", "shocked")],
        },
    })

    # 6. LAUNCH - street: founder taps, queue walks off, balances hit zero
    scenes.append({
        "id": "launch", "location": "street",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: medium(a, b, FOUNDER_P, dist=12.5),
            lambda a, b: wide(a, b, [0, 0, 1.5], 22),
        ]),
        "fx": [{"id": "phone2", "shape": "blank-phone", "scale": 0.26, "color": "#111827",
                "keyframes": [{"frame": S6, "position": [4.7, 2.8, 4.4]},
                              {"frame": S7, "position": [4.7, 2.8, 4.4]}]}],
        "characters": {
            "founder": [kf(S6, FOUNDER_P, 0.3, "point", "smile", bubble="LAUNCH!"),
                        kf(B["b9"], FOUNDER_P, 0.3, "celebrate", "smile"),
                        kf(S7, FOUNDER_P, 0.3, "idle", "shocked", bubble="00:00 ?!")],
            "q1": [kf(S6, [-3.8, 0, 0.6], HALF, "idle", "smile"),
                   kf(B["b9"] + 10, [-3.8, 0, 0.6], -HALF, "walk", "smile"),
                   kf(S7, [-9.6, 0, 0.6], -HALF, "walk", "smile")],
            "q2": [kf(S6, [-3.8, 0, 5.2], HALF, "idle", "smile"),
                   kf(B["b9"] + 16, [-3.8, 0, 5.2], -HALF, "walk", "smile"),
                   kf(S7, [-9.6, 0, 5.2], -HALF, "walk", "smile")],
        },
    })

    # 7. CRASH - shop: empty shelves vibe, queue forms outside founder office
    scenes.append({
        "id": "crash", "location": "shop",
        "startFrame": S7, "endFrame": S8,
        "cameraShots": cover(S7, S8, [
            lambda a, b: shot(a, b, [-7, 7.4, 17.5], [-6.5, 7.1, 16.8], [1.2, 3.0, 2.0], [1.2, 3.0, 2.0], 54),
            lambda a, b: shot(a, b, [7.5, 6.2, 13.5], [7.1, 5.9, 12.8], [2.4, 3.4, 0.8], [2.4, 3.4, 0.8], 52),
        ]),
        "characters": {
            "founder": [kf(S7, [2.6, 0, -0.8], 0.1, "idle", "panic", bubble="I broke money."),
                        kf(S8, [2.6, 0, -0.8], 0.1, "idle", "panic")],
            "q1": [kf(S7, [2.6, 0, 3.8], 3.14, "idle", "angry", bubble="Can't afford lunch!"),
                   kf(S8, [2.6, 0, 3.8], 3.14, "idle", "angry")],
            "q2": hold(S7, S8, [2.6, 0, 8.4], 3.14, "idle", "deadpan"),
            "q3": hold(S7, S8, [-2.6, 0, 6.2], 3.14, "idle", "deadpan"),
        },
    })

    # 8. LOOP - shop mirror of hook: car, queue, 412 HOURS
    scenes.append({
        "id": "loop", "location": "shop",
        "startFrame": S8, "endFrame": END,
        "cameraShots": cover(S8, END, [
            lambda a, b: shot(a, b, [-6.5, 7.2, 17.5], [-6.0, 6.9, 16.8], [0.5, 3.0, 0.5], [0.5, 3.0, 0.5], 54),
            lambda a, b: shot(a, b, [5.5, 5.6, 16], [5.0, 5.3, 15], [1.5, 3.2, 1], [1.5, 3.2, 1], 52),
        ]),
        "fx": sports_car("loopcar", S8, END, 3.2, -1.6),
        "characters": {
            "founder": [kf(S8, [0.2, 0, 2.6], 0.45, "point", "smile", bubble="412 HOURS"),
                        kf(END, [0.2, 0, 2.6], 0.45, "point", "smile")],
            "q1": hold(S8, END, [QUEUE_X, 0, QUEUE_Z[0]], 3.14, "idle", "deadpan"),
            "q2": hold(S8, END, [QUEUE_X, 0, QUEUE_Z[1]], 3.14, "idle", "deadpan"),
            "q3": hold(S8, END, [QUEUE_X, 0, QUEUE_Z[2]], 3.14, "idle", "deadpan"),
        },
    })

    return scenes
