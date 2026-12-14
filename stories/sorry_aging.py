"""HOW A 12-YEAR-OLD LEGALLY RETIRED IN 30 SECONDS - One Strange Rule batch.

Script 7 of 10 (the maintainer, 2026-12-14): saying "sorry" ages you one year;
a 12-year-old apologises his way to 65 to claim a fortune.

Cast (fresh): lead = R6 kid swapped kid -> teen -> adult -> elder across
scenes (same brown hair / green top family so he stays recognisable).
Hook gag: Bolt Boy bumps a mailbox and rapid-apologises into a grandpa.
Lawyer = suit preset; hallway pair + retail worker support.

Staging: aging = cast-entry swaps with the parking trick + "SORRY!" bubbles
+ age-number bubbles; fortune = gold fx box stack; classroom board carries
"65+ ONLY". Loop ending mirrors the hook street/mailbox framing.

Build: python scripts/make_short.py stories/sorry_aging.py --stills
"""
from shorts.scene import HALF, OFF, cover, face, hold, kf, medium, shot, static_shot, wide  # noqa: F401

TITLE = "HOW A 12-YEAR-OLD LEGALLY RETIRED IN 30 SECONDS"

BEATS = [
    {"id": "b1", "text": "One polite word turns a twenty-year-old into a senior citizen.", "pause": 0.10},
    {"id": "b2", "text": "In this town, saying sorry ages you one full year on the spot.", "pause": 0.08},
    {"id": "b3", "text": "And a twelve-year-old can't touch his grandfather's fortune until he's sixty-five.", "pause": 0.10},
    {"id": "b4", "text": "To stay young, everyone acts aggressively rude, even to grandmothers crossing the street.", "pause": 0.08},
    {"id": "b5", "text": "Bumping shoulders in a hallway becomes a silent stare-down.", "pause": 0.08},
    {"id": "b6", "text": "Polite retail workers retire before their first lunch break.", "pause": 0.10},
    {"id": "b7", "text": "The lawyer smirked. The kid would wait fifty years to collect a dime.", "pause": 0.10},
    {"id": "b8", "text": "Instead, the kid stepped back in and said sorry fifty-three times in thirty seconds.", "pause": 0.08},
    {"id": "b9", "text": "Before the lawyer could blink, he was legally sixty-five,", "pause": 0.08},
    {"id": "b10", "text": "collecting the fortune, plus a senior pension, on the spot.", "pause": 0.12},
    {"id": "b11", "text": "Because where sorry ages you a full year, forgetting to be rude means...", "pause": 0.30},
]

MUSIC = {"file": "music/moon-tide.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b7", "b8.end")]}

SFX = [
    ("b1", "whoosh"),
    ("b1+0.7", "pop", {"f": 600}),
    ("b1+1.4", "pop", {"f": 500}),
    ("b1+2.1", "pop_down"),
    ("b2+0.4", "ding_dong"),
    ("b3+0.6", "sparkle"),
    ("b5", "thud"),
    ("b6+0.8", "pop", {"f": 450}),
    ("b7", "bell_low"),
    ("b8+0.5", "riser", {"dur": 2.2}),
    ("b9", "reveal"),
    ("b10+0.4", "sparkle"),
    ("b11+0.8", "twist"),
]

KID = {"extends": "kid_boy", "hair": {"style": "messyFringe", "color": "brown"},
       "top": {"style": "hoodie", "color": "green", "secondary": "white"}, "scale": 0.8}
TEEN = {"extends": "cool_kid", "hair": {"style": "messyFringe", "color": "brown"},
        "top": {"style": "hoodie", "color": "green", "secondary": "white"}, "scale": 0.95}
ADULT = {"extends": "dad", "hair": {"style": "sidePart", "color": "brown"},
         "top": {"style": "jacket", "color": "green", "secondary": "white"}}
ELDER = {"extends": "grandpa", "hair": {"style": "grandpa", "color": "gray"},
         "top": {"style": "suit", "color": "darkGreen", "secondary": "gold"},
         "facialHair": "beard", "facialHairColor": "gray"}
CAST = {
    "bolt": {"kit": "boltboy"},
    "bolt_old": "grandpa",
    "kid": KID, "teen": TEEN, "adult": ADULT, "elder": ELDER,
    "lawyer": {"extends": "principal", "hair": {"style": "slickBack", "color": "black"},
               "top": {"style": "suit", "color": "charcoal", "secondary": "red"}},
    "rude_a": {"extends": "bully", "hair": {"style": "buzz", "color": "black"}},
    "rude_b": {"extends": "teen_girl", "hair": {"style": "wavyLong", "color": "purple"},
               "top": {"style": "jacket", "color": "black", "secondary": "purple"}},
    "retail": {"extends": "schoolgirl", "hair": {"style": "ponytail", "color": "blonde"},
               "top": {"style": "polo", "color": "sky"}},
    "retail_old": {"extends": "grandma", "hair": {"style": "bun", "color": "white"},
                   "top": {"style": "blouse", "color": "sky"}},
}


def gold_stack(prefix, start, end, x, z):
    fx = []
    for i, (dx, dy) in enumerate([(0, 0.35), (1.15, 0.35), (-1.15, 0.35),
                                  (0.55, 1.05), (-0.55, 1.05), (0, 1.75)]):
        fx.append({"id": f"{prefix}{i}", "shape": "box", "size": [1.05, 0.62, 0.7],
                   "color": "#F59E0B" if i % 2 else "#FBBF24", "roughness": 0.3,
                   "emissive": "#92400E", "emissiveIntensity": 0.25,
                   "keyframes": [{"frame": start, "position": [x + dx, dy, z]},
                                 {"frame": end, "position": [x + dx, dy, z]}]})
    return fx


def mailbox(start, end, x, z):
    return [
        {"id": "mailbox", "shape": "box", "size": [1.1, 1.5, 0.8], "color": "#1D4ED8",
         "roughness": 0.6,
         "keyframes": [{"frame": start, "position": [x, 1.55, z]},
                       {"frame": end, "position": [x, 1.55, z]}]},
        {"id": "mailpost", "shape": "box", "size": [0.28, 0.9, 0.28], "color": "#374151",
         "roughness": 0.8,
         "keyframes": [{"frame": start, "position": [x, 0.45, z]},
                       {"frame": end, "position": [x, 0.45, z]}]},
        {"id": "mailflag", "shape": "box", "size": [0.16, 0.8, 0.16], "color": "#DC2626",
         "roughness": 0.6,
         "keyframes": [{"frame": start, "position": [x + 0.62, 2.1, z]},
                       {"frame": end, "position": [x + 0.62, 2.1, z]}]},
    ]


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # rule + fortune stakes (classroom office)
    S3 = B["b4"] - 1    # rude world: hallway stare-down
    S4 = B["b6"] - 1    # retail worker retires (shop)
    S5 = B["b7"] - 1    # lawyer smirks (classroom)
    S6 = B["b8"] - 1    # rapid-fire sorry, aging swaps
    S7 = B["b10"] - 1   # payoff collect
    S8 = B["b11"] - 1   # loop street mirror

    HOOK_P = [-1.2, 0, 0.8]
    KID_P = [-2.6, 0, 1.2]
    LAW_P = [2.6, 0, 1.2]
    scenes = []

    # 1. HOOK - street: Bolt Boy bumps mailbox, apologises into a grandpa
    swap = B["b1"] + 52
    scenes.append({
        "id": "hook", "location": "street",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": cover(0, S2, [
            lambda a, b: shot(a, b, [0.5, 5.8, 15.5], [0.2, 5.5, 14.5], [-1, 3.6, 0.8], [-1, 3.6, 0.8], 52),
            lambda a, b: medium(a, b, HOOK_P, dist=12.5),
        ]),
        "fx": mailbox(0, S2, 1.6, 0.8),
        "characters": {
            "bolt": [kf(0, [-4.6, 0, 0.8], HALF, "walk", "smile"),
                     kf(B["b1"] + 24, HOOK_P, HALF, "idle", "shocked", bubble="Sorry!"),
                     kf(B["b1"] + 38, HOOK_P, 0.4, "idle", "panic", bubble="Sorry! Sorry!"),
                     kf(swap, HOOK_P, 0.3, "idle", "panic"),
                     kf(swap + 1, OFF, 0, "idle", "panic")],
            "bolt_old": [kf(swap, OFF, 0, "idle", "shocked"),
                         kf(swap + 1, HOOK_P, 0.3, "idle", "shocked", bubble="...oh no."),
                         kf(S2, HOOK_P, 0.3, "idle", "deadpan")],
        },
    })

    # 2. STAKES - classroom office: kid, lawyer, gold, 65+ board
    scenes.append({
        "id": "stakes", "location": "classroom",
        "boardText": ["GRANDPA'S FORTUNE", "65+ ONLY"],
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: wide(a, b, [0, 0, 0.8], 20),
            lambda a, b: medium(a, b, KID_P, dist=12),
        ]),
        "fx": gold_stack("gold", S2, S3, 0.2, -2.2),
        "characters": {
            "kid": [kf(S2, KID_P, 0.55, "idle", "shocked", bubble="I'm twelve!"),
                    kf(S3, KID_P, 0.55, "idle", "angry")],
            "lawyer": [kf(S2, LAW_P, -0.55, "point", "cool", bubble="Come back at 65."),
                       kf(S3, LAW_P, -0.55, "idle", "cool")],
        },
    })

    # 3. RUDE WORLD - hallway: collision, silent stare-down, nobody says it
    scenes.append({
        "id": "hallway", "location": "hallway",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda a, b: wide(a, b, [0, 0, 0.8], 20),
            lambda a, b: medium(a, b, [0, 0, 0.8], dist=12.5),
        ]),
        "characters": {
            "rude_a": [kf(S3, [-5.2, 0, 0.8], HALF, "walk", "deadpan"),
                       kf(B["b5"] + 16, [-2.4, 0, 0.8], HALF, "idle", "angry", bubble="..."),
                       kf(S4, [-2.4, 0, 0.8], HALF, "idle", "angry")],
            "rude_b": [kf(S3, [5.2, 0, 0.8], -HALF, "walk", "deadpan"),
                       kf(B["b5"] + 16, [2.4, 0, 0.8], -HALF, "idle", "angry", bubble="..."),
                       kf(S4, [2.4, 0, 0.8], -HALF, "idle", "angry")],
        },
    })

    # 4. RETAIL - shop: polite worker apologises, retires on the spot
    rswap = B["b6"] + 46
    scenes.append({
        "id": "retail", "location": "shop",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: wide(a, b, [0, 0, 0.6], 20),
            lambda a, b: medium(a, b, [-1.6, 0, 0.6], dist=12),
        ]),
        "characters": {
            "retail": [kf(S4, [-1.6, 0, 0.6], 0.5, "wave", "smile", bubble="Sorry! My fault!"),
                       kf(rswap, [-1.6, 0, 0.6], 0.4, "idle", "shocked"),
                       kf(rswap + 1, OFF, 0, "idle", "shocked")],
            "retail_old": [kf(rswap, OFF, 0, "idle", "deadpan"),
                           kf(rswap + 1, [-1.6, 0, 0.6], 0.4, "idle", "deadpan",
                              bubble="I retire."),
                           kf(S5, [-1.6, 0, 0.6], 0.4, "idle", "deadpan")],
            "rude_a": hold(S4, S5, [3.4, 0, 1.4], -0.6, "idle", "angry"),
        },
    })

    # 5. LAWYER SMIRK - classroom: kid walks out, lawyer certain
    scenes.append({
        "id": "smirk", "location": "classroom",
        "boardText": ["GRANDPA'S FORTUNE", "65+ ONLY"],
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: medium(a, b, LAW_P, dist=12),
            lambda a, b: wide(a, b, [0, 0, 0.8], 20),
        ]),
        "fx": gold_stack("gold2", S5, S6, 0.2, -2.2),
        "characters": {
            "kid": [kf(S5, KID_P, -HALF, "walk", "deadpan"),
                    kf(S6, [-6.4, 0, 1.2], -HALF, "walk", "deadpan")],
            "lawyer": [kf(S5, LAW_P, -0.55, "idle", "cool", bubble="Fifty years. Ha."),
                       kf(S6, LAW_P, -0.55, "idle", "laugh")],
        },
    })

    # 6. RAPID SORRY - classroom: kid returns, ages in swaps to 65
    t1 = B["b8"] + 30
    t2 = B["b8"] + 62
    t3 = B["b9"] - 6
    scenes.append({
        "id": "aging", "location": "classroom",
        "boardText": ["GRANDPA'S FORTUNE", "65+ ONLY"],
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: wide(a, b, [0, 0, 0.8], 20),
            lambda a, b: medium(a, b, KID_P, dist=12),
        ]),
        "fx": gold_stack("gold3", S6, S7, 0.2, -2.2),
        "characters": {
            "kid": [kf(S6, [-6.4, 0, 1.2], HALF, "walk", "cool"),
                    kf(B["b8"] + 18, KID_P, 0.55, "point", "cool", bubble="SORRY!"),
                    kf(t1, KID_P, 0.55, "point", "cool"),
                    kf(t1 + 1, OFF, 0, "idle", "cool")],
            "teen": [kf(t1, OFF, 0, "idle", "cool"),
                     kf(t1 + 1, KID_P, 0.55, "point", "cool", bubble="SORRY! 25!"),
                     kf(t2, KID_P, 0.55, "point", "cool"),
                     kf(t2 + 1, OFF, 0, "idle", "cool")],
            "adult": [kf(t2, OFF, 0, "idle", "cool"),
                      kf(t2 + 1, KID_P, 0.55, "point", "cool", bubble="SORRY! 45!"),
                      kf(t3, KID_P, 0.55, "point", "cool"),
                      kf(t3 + 1, OFF, 0, "idle", "cool")],
            "elder": [kf(t3, OFF, 0, "idle", "cool"),
                      kf(t3 + 1, KID_P, 0.45, "celebrate", "laugh", bubble="SORRY! 65!"),
                      kf(S7, KID_P, 0.45, "celebrate", "laugh")],
            "lawyer": [kf(S6, LAW_P, -0.55, "idle", "cool"),
                       kf(t2, LAW_P, -0.55, "idle", "shocked", bubble="Wait—"),
                       kf(S7, LAW_P, -0.55, "idle", "panic")],
        },
    })

    # 7. PAYOFF - elder collects gold + pension, lawyer stunned
    scenes.append({
        "id": "payoff", "location": "classroom",
        "boardText": ["PAID IN FULL"],
        "startFrame": S7, "endFrame": S8,
        "cameraShots": cover(S7, S8, [
            lambda a, b: wide(a, b, [0, 0, 0.8], 20),
            lambda a, b: medium(a, b, [0, 0, 0.8], dist=13),
        ]),
        "fx": gold_stack("gold4", S7, S8, -0.4, 0.2),
        "characters": {
            "elder": [kf(S7, KID_P, 0.45, "celebrate", "laugh", bubble="Fortune + pension!"),
                      kf(S8, KID_P, 0.45, "dance", "laugh")],
            "lawyer": hold(S7, S8, LAW_P, -0.55, "idle", "shocked"),
        },
    })

    # 8. LOOP - street mirror: young Bolt Boy, mailbox, mouth opens
    scenes.append({
        "id": "loop", "location": "street",
        "startFrame": S8, "endFrame": END,
        "cameraShots": cover(S8, END, [
            lambda a, b: shot(a, b, [0.5, 5.8, 15.5], [0.2, 5.5, 14.5], [-1, 3.6, 0.8], [-1, 3.6, 0.8], 52),
            lambda a, b: medium(a, b, HOOK_P, dist=12.5),
        ]),
        "fx": mailbox(S8, END, 1.6, 0.8),
        "characters": {
            "bolt": [kf(S8, [-4.6, 0, 0.8], HALF, "walk", "smile"),
                     kf(B["b11"] + 44, HOOK_P, 0.45, "idle", "shocked", bubble="Sor—"),
                     kf(END, HOOK_P, 0.45, "idle", "shocked")],
        },
    })

    return scenes
