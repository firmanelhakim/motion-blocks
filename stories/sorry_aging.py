"""HOW A 12-YEAR-OLD LEGALLY RETIRED IN 30 SECONDS - One Strange Rule batch.

Script 7 of 10 (the maintainer, 2026-12-14): saying "sorry" ages you one year;
a 12-year-old apologises his way to 65 to claim a fortune.

Fix round 1 (v2):
- Hook frame 0 = loop final frame exactly: same young adult lead, whole in
  frame, same camera, same point/shocked pose, same "Sorry!" bubble.
- Aging matches the narration: he stays young through the "twenty-year-old"
  caption (f38-66) despite repeated sorries, greys only as "into a senior"
  lands (mid-grey swap f70, elder f86). One sorry = one year, so the gag is
  many sorries, shown in the bubbles.
- One identity at every age: same preset, skin, hair style and green hoodie;
  only scale, hair colour (brown -> grey-brown -> grey) and posture change.
  Retail worker's old self likewise keeps her skin/hair style/top.
- Classroom board always whole in frame: wide shots only, actors in the
  foreground so bubbles sit below the board text. Payoff board readable.
- Hallway pair pulled in, banner whole; no medium crops anywhere.

Build: python scripts/make_short.py stories/sorry_aging.py --skip-tts --stills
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


def _age(scale, hair_color):
    """The lead at any age: identical preset/skin/hair style/top, only the
    scale and hair colour progress (brown -> grey-brown -> grey)."""
    return {"extends": "kid_boy", "skin": "light",
            "hair": {"style": "messyFringe", "color": hair_color},
            "top": {"style": "hoodie", "color": "green", "secondary": "white"},
            "bottom": {"style": "jeans", "color": "denim"},
            "shoes": {"color": "white", "sole": "white"}, "scale": scale}


CAST = {
    "kid": _age(0.8, "brown"), "teen": _age(0.95, "brown"),
    "adult": _age(1.0, "brown"), "mid": _age(1.0, "#8D7B68"),
    "elder": _age(0.97, "gray"),
    "lawyer": {"extends": "principal", "hair": {"style": "slickBack", "color": "black"},
               "top": {"style": "suit", "color": "charcoal", "secondary": "red"},
               "facialHair": None, "accessories": ["glasses"]},
    "rude_a": {"extends": "bully", "hair": {"style": "buzz", "color": "black"}},
    "rude_b": {"extends": "teen_girl", "hair": {"style": "wavyLong", "color": "purple"},
               "top": {"style": "jacket", "color": "black", "secondary": "purple"}},
    "retail": {"extends": "schoolgirl", "skin": "fair",
               "hair": {"style": "ponytail", "color": "blonde"},
               "top": {"style": "polo", "color": "sky"}},
    "retail_old": {"extends": "schoolgirl", "skin": "fair",
                   "hair": {"style": "ponytail", "color": "white"},
                   "top": {"style": "polo", "color": "sky"}, "scale": 0.97},
}


def W(a, b, dist=20, cx=0, h=7.2, ty=4.0, fov=57):
    """Wide whole-body static framing (no medium crops anywhere)."""
    return static_shot(a, b, [cx, h, dist], [cx, ty, -1], fov)


def board_cam(a, b, dist=23.5):
    """Classroom framing that keeps the whole board + both actors in frame."""
    return static_shot(a, b, [0, 8.2, dist], [0, 4.9, -2], 57)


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

    HOOK_P = [-1.0, 0, 0.8]
    KID_P = [-3.2, 0, 4.6]   # foreground: heads/bubbles below the board text
    LAW_P = [3.2, 0, 4.6]
    HOOK_CAM = lambda a, b: static_shot(a, b, [0, 6.6, 18.5], [-0.2, 3.7, 0.5], 56)
    scenes = []

    # 1. HOOK - street: twenty-year-old bumps the mailbox and apologises.
    #    Frame 0 (whole, centred, "Sorry!" bubble) = loop final frame.
    #    He stays YOUNG through the "twenty-year-old" caption (f38-66) while
    #    the sorries pile up; grey arrives with "into a senior" (f67-88):
    #    grey-brown at f70, full elder at f86.
    scenes.append({
        "id": "hook", "location": "street",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": [HOOK_CAM(0, 58), W(58, S2, dist=17, cx=-0.4, h=6.2, ty=3.6, fov=55)],
        "fx": mailbox(0, S2, 2.3, 0.8),
        "characters": {
            "adult": [kf(0, HOOK_P, 0.4, "point", "shocked", bubble="Sorry!"),
                      kf(24, HOOK_P, 0.4, "point", "panic", bubble="Sorry! Sorry!"),
                      kf(46, HOOK_P, 0.4, "point", "panic",
                         bubble="Sorry! Sorry! Sorry!"),
                      kf(69, HOOK_P, 0.4, "point", "panic"),
                      kf(70, OFF, 0, "idle", "panic")],
            "mid": [kf(69, OFF, 0, "idle", "panic"),
                    kf(70, HOOK_P, 0.4, "point", "panic",
                       bubble="SORRY SORRY SORRY!"),
                    kf(85, HOOK_P, 0.35, "idle", "panic", rz=0.06),
                    kf(86, OFF, 0, "idle", "panic")],
            "elder": [kf(85, OFF, 0, "idle", "shocked"),
                      kf(86, HOOK_P, 0.35, "idle", "shocked", bubble="...oh no.", rz=0.1),
                      kf(S2, HOOK_P, 0.35, "idle", "deadpan", rz=0.1)],
        },
    })

    # 2. STAKES - classroom office: kid, lawyer, gold, whole 65+ board
    scenes.append({
        "id": "stakes", "location": "classroom",
        "boardText": ["GRANDPA'S FORTUNE", "65+ ONLY"],
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: board_cam(a, b, 23.5),
            lambda a, b: board_cam(a, b, 22.8),
        ]),
        "fx": gold_stack("gold", S2, S3, 0.0, -0.6),
        "characters": {
            "kid": [kf(S2, KID_P, 0.55, "idle", "shocked", bubble="I'm twelve!"),
                    kf(S3, KID_P, 0.55, "idle", "angry")],
            "lawyer": [kf(S2, LAW_P, -0.55, "point", "cool", bubble="Back at 65."),
                       kf(S3, LAW_P, -0.55, "idle", "cool")],
        },
    })

    # 3. RUDE WORLD - hallway: collision, silent stare-down, nobody says it.
    #    Pair pulled in, banner whole, bodies whole in both shots.
    scenes.append({
        "id": "hallway", "location": "hallway",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda a, b: W(a, b, dist=21.5, h=7.6, ty=4.4, fov=57),
            lambda a, b: W(a, b, dist=20, h=7.2, ty=4.2, fov=56),
        ]),
        "characters": {
            "rude_a": [kf(S3, [-3.3, 0, 1.0], HALF, "walk", "deadpan"),
                       kf(B["b5"] + 16, [-2.5, 0, 1.0], HALF, "idle", "angry", bubble="..."),
                       kf(S4, [-2.5, 0, 1.0], HALF, "idle", "angry")],
            "rude_b": [kf(S3, [3.3, 0, 1.0], -HALF, "walk", "deadpan"),
                       kf(B["b5"] + 16, [2.5, 0, 1.0], -HALF, "idle", "angry", bubble="..."),
                       kf(S4, [2.5, 0, 1.0], -HALF, "idle", "angry")],
        },
    })

    # 4. RETAIL - shop: polite worker apologises herself into retirement;
    #    same skin/hair style/top, hair goes blonde -> white.
    rswap = B["b6"] + 46
    scenes.append({
        "id": "retail", "location": "shop",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: W(a, b, dist=20.5, h=7.4, ty=4.1, fov=57),
            lambda a, b: W(a, b, dist=19, cx=-0.5, h=6.9, ty=3.9, fov=56),
        ]),
        "characters": {
            "retail": [kf(S4, [-2.5, 0, 0.8], 0.5, "wave", "smile", bubble="Sorry! My fault!"),
                       kf(rswap, [-2.5, 0, 0.8], 0.4, "idle", "shocked"),
                       kf(rswap + 1, OFF, 0, "idle", "shocked")],
            "retail_old": [kf(rswap, OFF, 0, "idle", "deadpan"),
                           kf(rswap + 1, [-2.5, 0, 0.8], 0.4, "idle", "deadpan",
                              bubble="I retire.", rz=0.08),
                           kf(S5, [-2.5, 0, 0.8], 0.4, "idle", "deadpan", rz=0.08)],
            "rude_a": hold(S4, S5, [2.7, 0, 1.4], -0.6, "idle", "angry"),
        },
    })

    # 5. LAWYER SMIRK - classroom: kid storms to the edge (stays whole),
    #    lawyer certain. Board whole in both shots.
    scenes.append({
        "id": "smirk", "location": "classroom",
        "boardText": ["GRANDPA'S FORTUNE", "65+ ONLY"],
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: board_cam(a, b, 22.8),
            lambda a, b: board_cam(a, b, 23.5),
        ]),
        "fx": gold_stack("gold2", S5, S6, 0.0, -0.6),
        "characters": {
            "kid": [kf(S5, KID_P, -HALF, "walk", "deadpan"),
                    kf(S6, [-3.6, 0, 4.6], -HALF, "walk", "deadpan")],
            "lawyer": [kf(S5, LAW_P, -0.55, "idle", "cool", bubble="Fifty years. Ha."),
                       kf(S6, LAW_P, -0.55, "idle", "laugh")],
        },
    })

    # 6. RAPID SORRY - classroom: kid steps back in, ages swap by swap with
    #    one identity (brown -> grey-brown -> grey), board whole throughout.
    t1 = B["b8"] + 34    # teen, 25
    t2 = B["b8"] + 78    # adult, 45
    t3 = B["b9"] - 18    # grey-brown, 60
    t4 = B["b9"] + 20    # elder, 65, as "legally sixty-five" lands
    scenes.append({
        "id": "aging", "location": "classroom",
        "boardText": ["GRANDPA'S FORTUNE", "65+ ONLY"],
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: board_cam(a, b, 23.5),
            lambda a, b: board_cam(a, b, 22.8),
        ]),
        "fx": gold_stack("gold3", S6, S7, 0.0, -0.6),
        "characters": {
            "kid": [kf(S6, [-3.6, 0, 4.6], HALF, "walk", "cool"),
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
            "mid": [kf(t3, OFF, 0, "idle", "cool"),
                    kf(t3 + 1, KID_P, 0.5, "point", "cool", bubble="SORRY! 60!", rz=0.05),
                    kf(t4, KID_P, 0.5, "point", "cool", rz=0.05),
                    kf(t4 + 1, OFF, 0, "idle", "cool")],
            "elder": [kf(t4, OFF, 0, "idle", "cool"),
                      kf(t4 + 1, KID_P, 0.45, "celebrate", "laugh",
                         bubble="SORRY! 65!", rz=0.08),
                      kf(S7, KID_P, 0.45, "celebrate", "laugh", rz=0.08)],
            "lawyer": [kf(S6, LAW_P, -0.55, "idle", "cool"),
                       kf(t2, LAW_P, -0.55, "idle", "shocked", bubble="Wait—"),
                       kf(S7, LAW_P, -0.55, "idle", "panic")],
        },
    })

    # 7. PAYOFF - elder collects gold + pension; board fully readable in a
    #    wide shot, gold low between them, bubbles below the board text.
    scenes.append({
        "id": "payoff", "location": "classroom",
        "boardText": ["PAID IN FULL", "GRANDPA'S FORTUNE", "65+ ONLY"],
        "startFrame": S7, "endFrame": S8,
        "cameraShots": cover(S7, S8, [
            lambda a, b: board_cam(a, b, 23.5),
            lambda a, b: board_cam(a, b, 24.5),
        ]),
        "fx": gold_stack("gold4", S7, S8, 0.0, 1.6),
        "characters": {
            "elder": [kf(S7, KID_P, 0.45, "celebrate", "laugh",
                         bubble="Paid + pension!", rz=0.08),
                      kf(S8, KID_P, 0.45, "dance", "laugh", rz=0.08)],
            "lawyer": hold(S7, S8, LAW_P, -0.55, "idle", "shocked"),
        },
    })

    # 8. LOOP - street mirror: young adult walks back to the mailbox and the
    #    final frame is the hook's frame 0 exactly (camera, pose, bubble).
    scenes.append({
        "id": "loop", "location": "street",
        "startFrame": S8, "endFrame": END,
        "cameraShots": [W(S8, END - 70, dist=17, cx=-0.4, h=6.2, ty=3.6, fov=55),
                        HOOK_CAM(END - 70, END)],
        "fx": mailbox(S8, END, 2.3, 0.8),
        "characters": {
            "adult": [kf(S8, [-3.6, 0, 0.8], HALF, "walk", "smile"),
                      kf(END - 34, HOOK_P, 0.4, "point", "shocked", bubble="Sorry!"),
                      kf(END, HOOK_P, 0.4, "point", "shocked", bubble="Sorry!")],
        },
    })

    return scenes
