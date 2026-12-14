"""HOW AN UNFINISHED WEDDING CAKE SAVED AN ENTIRE TOWN - One Strange Rule batch.

Script 6 of 10 (the maintainer, 2026-12-14): leftovers never disappear until eaten;
a baker dams a flood with forty unfinished wedding cakes.

Cast (fresh): lead = CasualMan (the baker, also the hook closet victim).
Supporting R6 townsfolk. No Bolt Boy / WingedBoy / ClassicNoob leads here.

Staging: fries avalanche = small yellow fx boxes pouring in the bedroom +
static pile; flood = translucent blue fx box advancing down the street with
rain fx; cakes = stacked white/pink fx box tiers with a red sphere cherry;
cake dam = three cake stacks across the crossroads, flood stops dead at it.
Loop ending mirrors the hook bedroom framing with a kid and falling fries.

Build: python scripts/make_short.py stories/leftovers_forever.py --stills
"""
import math

from shorts.scene import HALF, OFF, cover, face, hold, kf, medium, shot, static_shot, wide  # noqa: F401

TITLE = "HOW AN UNFINISHED WEDDING CAKE SAVED AN ENTIRE TOWN"

BEATS = [
    {"id": "b1", "text": "He opened his closet, and ten years of cold fries buried his bedroom.", "pause": 0.10},
    {"id": "b2", "text": "Here, leftover food never rots or disappears until you eat it.", "pause": 0.08},
    {"id": "b3", "text": "And a massive flood is ten minutes from wiping out the whole town.", "pause": 0.10},
    {"id": "b4", "text": "Restaurants charge triple for tiny portions. Picky eaters rent warehouses for childhood broccoli. Nobody dares touch a free sample.", "pause": 0.10},
    {"id": "b5", "text": "When the dam broke, concrete barriers washed away like cardboard.", "pause": 0.08},
    {"id": "b6", "text": "Nothing on Earth was strong enough to stop that water.", "pause": 0.12},
    {"id": "b7", "text": "Until the baker realized leftovers are indestructible until the last crumb is eaten.", "pause": 0.10},
    {"id": "b8", "text": "He stacked forty unfinished wedding cakes across the valley,", "pause": 0.08},
    {"id": "b9", "text": "and the flood slammed into the frosting wall and stopped dead.", "pause": 0.12},
    {"id": "b10", "text": "Because where leftovers never vanish until you eat them, skipping your veggies is the exact reason...", "pause": 0.30},
]

MUSIC = {"file": "music/comet-hits.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b6", "b7.end")]}

SFX = [
    ("b1", "whoosh"),
    ("b1+0.8", "thud"),
    ("b2+0.4", "pop", {"f": 500}),
    ("b3", "riser", {"dur": 2.0}),
    ("b4+0.6", "pop", {"f": 700}),
    ("b5", "impact"),
    ("b6", "bell_low"),
    ("b7+0.5", "sparkle"),
    ("b8", "whoosh"),
    ("b9+0.4", "thud"),
    ("b9+1.2", "reveal"),
    ("b10+0.8", "twist"),
]

CAST = {
    "baker": {"kit": "casualman"},
    "woman": {"extends": "real_mom", "hair": {"style": "bun", "color": "auburn"},
              "top": {"style": "blouse", "color": "teal"}},
    "man": {"extends": "dad", "hair": {"style": "sidePart", "color": "darkBrown"},
            "top": {"style": "polo", "color": "mustard"}},
    "kid": {"extends": "little_brother", "hair": {"style": "curly", "color": "brown"},
            "top": {"style": "tshirt", "color": "lime", "secondary": "white"}, "scale": 0.75},
    "shopper": {"extends": "teen_girl", "hair": {"style": "ponytail", "color": "pink"},
                "top": {"style": "hoodie", "color": "lavender", "secondary": "white"}},
}


def fries_pour(prefix, start, end, cx, cz, count=16):
    """Yellow fry sticks falling from above into a pile around (cx, cz)."""
    fx = []
    for i in range(count):
        ang = i * 2.39996  # golden angle spread
        r = 0.6 + (i % 5) * 0.55
        tx, tz = cx + r * math.cos(ang), cz + r * math.sin(ang) * 0.7
        ty = 0.35 + (i % 4) * 0.28
        fall_start = start + int(i * (end - start) * 0.55 / count)
        fall_end = min(end, fall_start + 22)
        fx.append({
            "id": f"{prefix}{i}", "shape": "box", "size": [0.22, 1.1, 0.22],
            "color": "#FACC15" if i % 3 else "#F59E0B", "roughness": 0.8,
            "rotation": [0.5 * math.sin(i), i * 0.7, 0.6 * math.cos(i)],
            "keyframes": [
                {"frame": start, "position": [tx, 9.5, tz]},
                {"frame": fall_start, "position": [tx, 9.5, tz]},
                {"frame": fall_end, "position": [tx, ty, tz]},
                {"frame": end, "position": [tx, ty, tz]},
            ],
        })
    # red fry cartons in the pile
    for i in range(4):
        fx.append({
            "id": f"{prefix}carton{i}", "shape": "box", "size": [0.9, 1.0, 0.55],
            "color": "#DC2626", "roughness": 0.7,
            "rotation": [0.3 * i, i * 1.1, 0.2],
            "keyframes": [
                {"frame": start, "position": [cx + (i - 1.5) * 1.3, 10.5, cz + 0.4]},
                {"frame": start + 14 + i * 8, "position": [cx + (i - 1.5) * 1.3, 10.5, cz + 0.4]},
                {"frame": start + 36 + i * 8, "position": [cx + (i - 1.5) * 1.3, 0.55, cz + 0.4]},
                {"frame": end, "position": [cx + (i - 1.5) * 1.3, 0.55, cz + 0.4]},
            ],
        })
    return fx


def cake(prefix, start, end, x, z, s=1.0):
    """Three-tier wedding cake from fx boxes + cherry sphere. Base at y=0."""
    tiers = [([3.2, 1.1, 3.2], "#FFF7ED", 0.55), ([2.4, 1.0, 2.4], "#F9A8D4", 1.6),
             ([1.6, 0.9, 1.6], "#EC4899", 2.55)]
    fx = []
    for i, (size, color, y) in enumerate(tiers):
        fx.append({"id": f"{prefix}t{i}", "shape": "box",
                   "size": [size[0] * s, size[1] * s, size[2] * s], "color": color,
                   "roughness": 0.55,
                   "keyframes": [{"frame": start, "position": [x, y * s, z]},
                                 {"frame": end, "position": [x, y * s, z]}]})
    fx.append({"id": f"{prefix}cherry", "shape": "sphere", "radius": 0.34 * s,
               "color": "#DC2626", "roughness": 0.35,
               "keyframes": [{"frame": start, "position": [x, 3.3 * s, z]},
                             {"frame": end, "position": [x, 3.3 * s, z]}]})
    return fx


def flood_box(fid, keys, w=16, h=3.6, d=9, opacity=0.72):
    return {"id": fid, "shape": "box", "size": [w, h, d], "color": "#2563EB",
            "roughness": 0.15, "opacity": opacity,
            "keyframes": [{"frame": f, "position": p} for f, p in keys]}


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # rule + flood stakes (street)
    S3 = B["b4"] - 1    # portions / warehouses (shop)
    S4 = B["b5"] - 1    # dam breaks (street, barriers wash away)
    S5 = B["b7"] - 1    # baker twist (kitchen)
    S6 = B["b8"] - 1    # cake dam payoff (crossroads)
    S7 = B["b10"] - 1   # loop (bedroom mirror)

    BAKER_P = [-1.0, 0, 1.2]
    scenes = []

    # 1. HOOK - bedroom: closet fries avalanche buries the room
    scenes.append({
        "id": "hook", "location": "bedroom", "variant": "blue",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": [
            static_shot(0, (S2) // 2, [0, 6.4, 17.5], [0, 3.4, 0], 54),
            shot((S2) // 2, S2, [1.5, 5.6, 13.5], [1.2, 5.3, 12.5], [-0.5, 3.2, 0.8], [-0.5, 3.2, 0.8], 50),
        ],
        "fx": fries_pour("fry", 4, S2, 1.8, 1.0, count=22),
        "characters": {
            "baker": [kf(0, BAKER_P, 0.5, "point", "smile"),
                      kf(B["b1"] + 26, BAKER_P, 0.3, "idle", "shocked", bubble="Ten years of fries!"),
                      kf(S2, BAKER_P, 0.3, "idle", "shocked")],
        },
    })

    # 2. STAKES - street: flood wall advancing, townsfolk flee
    scenes.append({
        "id": "flood_stakes", "location": "street",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: wide(a, b, [-1, 0, 0.5], 22),
            lambda a, b: shot(a, b, [1.8, 7.5, 19], [1.4, 7.1, 18], [-3.0, 3.2, 0.5], [-3.0, 3.2, 0.5], 54),
        ]),
        "fx": [
            flood_box("flood", [(S2, [-18, 2.0, 1.6]), (B["b3"], [-13.5, 2.0, 1.6]),
                                (S3, [-9.2, 2.0, 1.6])], h=4.2, opacity=0.82),
            {"id": "rain", "shape": "rain", "scale": 1.4, "color": "#93C5FD",
             "keyframes": [{"frame": S2, "position": [-4, 7, 0]},
                           {"frame": S3, "position": [-4, 7, 0]}]},
        ],
        "characters": {
            "woman": [kf(S2, [-3.5, 0, 0.5], HALF, "sprint", "panic"),
                      kf(S3, [2.5, 0, 0.5], HALF, "sprint", "panic")],
            "man": [kf(S2, [-3.5, 0, 5.2], HALF, "sprint", "shocked", bubble="FLOOD!"),
                    kf(S3, [3.0, 0, 5.2], HALF, "sprint", "shocked")],
        },
    })

    # 3. ESCALATION - shop: tiny portion triple price, broccoli crates warehouse
    crates = []
    for i, (cx, cy) in enumerate([(-6.5, 0.8), (-4.8, 0.8), (-6.5, 2.4), (-4.8, 2.4), (-5.65, 4.0)]):
        crates.append({"id": f"crate{i}", "shape": "box", "size": [1.6, 1.6, 1.6],
                       "color": "#92400E" if i % 2 else "#B45309", "roughness": 0.9,
                       "keyframes": [{"frame": S3, "position": [cx, cy, -1.5]},
                                     {"frame": S4, "position": [cx, cy, -1.5]}]})
    broccoli = [{"id": f"broc{i}", "shape": "sphere", "radius": 0.55, "color": "#16A34A",
                 "roughness": 0.9,
                 "keyframes": [{"frame": S3, "position": [-5.65 + (i - 1) * 0.8, 5.15, -1.5]},
                               {"frame": S4, "position": [-5.65 + (i - 1) * 0.8, 5.15, -1.5]}]}
                for i in range(3)]
    scenes.append({
        "id": "portions", "location": "shop",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda a, b: wide(a, b, [-1, 0, 0], 21),
            lambda a, b: medium(a, b, [2.2, 0, 0.8], dist=12),
        ]),
        "fx": crates + broccoli,
        "characters": {
            "shopper": [kf(S3, [2.2, 0, 0.8], -0.4, "point", "shocked",
                           bubble="Tiny portion: $50?!"),
                        kf(S4, [2.2, 0, 0.8], -0.4, "idle", "angry")],
            "kid": hold(S3, S4, [-1.6, 0, 3.6], -0.7, "idle", "deadpan"),
        },
    })

    # 4. DAM BREAKS - street: concrete barriers slide away, water rises
    barriers = []
    for i in range(3):
        bx = -5.5 + i * 0.4
        barriers.append({"id": f"bar{i}", "shape": "box", "size": [1.1, 2.6, 4.6],
                         "color": "#9CA3AF", "roughness": 0.95,
                         "rotation": [0, 0, 0.12 * (i - 1)],
                         "keyframes": [
                             {"frame": S4, "position": [bx, 1.3, -2.5 + i * 4.8]},
                             {"frame": B["b5"] + 20, "position": [bx, 1.3, -2.5 + i * 4.8]},
                             {"frame": S5, "position": [bx + 9 + i * 2, 0.7, -2.0 + i * 4.8]}]})
    scenes.append({
        "id": "dam_breaks", "location": "street",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: wide(a, b, [-1, 0, 0.5], 23),
            lambda a, b: shot(a, b, [4, 6, 16], [3.4, 5.6, 15], [-3, 3.2, 0], [-3, 3.2, 0], 54),
        ]),
        "fx": barriers + [
            flood_box("flood2", [(S4, [-15, 1.9, 2.2]), (B["b5"] + 20, [-11.5, 2.1, 2.2]),
                                 (S5, [-6.0, 2.3, 2.2])], h=4.2, opacity=0.62),
            {"id": "rain2", "shape": "rain", "scale": 1.5, "color": "#93C5FD",
             "keyframes": [{"frame": S4, "position": [-3, 7, 0]},
                           {"frame": S5, "position": [-3, 7, 0]}]},
        ],
        "characters": {
            "woman": [kf(S4, [1.5, 0, 0.5], -HALF, "idle", "panic", bubble="The barriers!"),
                      kf(S5, [4.5, 0, 0.5], HALF, "sprint", "panic")],
        },
    })

    # 5. TWIST - kitchen: baker + towering unfinished wedding cake
    scenes.append({
        "id": "baker_twist", "location": "kitchen", "variant": "blue",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: static_shot(a, b, [0.5, 6.2, 17], [0.5, 3.6, -0.5], 54),
            lambda a, b: medium(a, b, [-2.6, 0, 0.8], dist=12),
        ]),
        "fx": cake("bigcake", S5, S6, 2.6, -0.6, s=1.35),
        "characters": {
            "baker": [kf(S5, [-2.6, 0, 0.8], 0.55, "point", "smile"),
                      kf(B["b7"] + 40, [-2.6, 0, 0.8], 0.3, "celebrate", "laugh",
                         bubble="Indestructible!"),
                      kf(S6, [-2.6, 0, 0.8], 0.3, "celebrate", "laugh")],
        },
    })

    # 6. PAYOFF - crossroads: cake dam wall, flood slams in and stops dead
    dam = []
    for i, (cx, cz) in enumerate([(-2.4, -3.4), (-2.4, 0.6), (-2.4, 4.6)]):
        dam += cake(f"dam{i}", S6, S7, cx, cz, s=1.25)
    scenes.append({
        "id": "cake_dam", "location": "crossroads",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: wide(a, b, [-1, 0, 0.5], 24),
            lambda a, b: shot(a, b, [6.5, 6.5, 15], [6.0, 6.1, 14.2], [-3, 3.2, 0.5], [-3, 3.2, 0.5], 54),
        ]),
        "fx": dam + [
            flood_box("flood3", [(S6, [-16, 2.1, 0.8]), (B["b9"] + 12, [-10.6, 2.1, 0.8]),
                                 (S7, [-10.6, 2.1, 0.8])], h=4.4, opacity=0.8),
            {"id": "rain3", "shape": "rain", "scale": 1.3, "color": "#93C5FD",
             "keyframes": [{"frame": S6, "position": [-6, 7, 0]},
                           {"frame": S7, "position": [-6, 7, 0]}]},
        ],
        "characters": {
            "baker": [kf(S6, [1.8, 0, 0.6], -0.5, "point", "smile"),
                      kf(B["b9"] + 14, [1.8, 0, 0.6], -0.3, "celebrate", "laugh",
                         bubble="It stopped!"),
                      kf(S7, [1.8, 0, 0.6], -0.3, "celebrate", "laugh")],
            "woman": hold(S6, S7, [6.6, 0, 0.6], -0.4, "celebrate", "laugh"),
            "man": hold(S6, S7, [6.4, 0, 5.4], -0.5, "wave", "smile"),
        },
    })

    # 7. LOOP - bedroom mirror of hook: kid, fries start falling again
    scenes.append({
        "id": "loop", "location": "bedroom", "variant": "blue",
        "startFrame": S7, "endFrame": END,
        "cameraShots": cover(S7, END, [
            lambda a, b: static_shot(a, b, [0, 6.4, 17.5], [0, 3.4, 0], 54),
            lambda a, b: shot(a, b, [1.5, 5.6, 13.5], [1.2, 5.3, 12.5], [-0.5, 3.0, 0.8], [-0.5, 3.0, 0.8], 50),
        ]),
        "fx": fries_pour("loopfry", S7 + 20, END, 1.8, 1.0, count=12),
        "characters": {
            "kid": [kf(S7, [-1.0, 0, 1.2], 0.5, "idle", "deadpan", bubble="No veggies."),
                    kf(END, [-1.0, 0, 1.2], 0.4, "idle", "shocked")],
        },
    })

    return scenes
