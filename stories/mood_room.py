"""HOW A PRISONER BLEW APART MAXIMUM SECURITY USING PURE JOY - One Strange Rule.

Script 8 of 10 (the maintainer, 2026-12-14): rooms resize with mood; a prisoner
laughs his cell apart into a ballroom and waltzes out.

Cast (fresh): hook/loop = WingedBoy (bad text, walls slam in).
Prisoner = R6 builderman in grey plaid. Comedian + guards + neighbours R6.

Staging: mood walls = big cream fx boxes keyframed inward/outward over
living_room / bedroom; cell bars = thin dark fx boxes that spread and sink
as joy expands the cell; phone = blank-phone fx + chat bubble text.
Loop ending mirrors the hook living-room framing.

Build: python scripts/make_short.py stories/mood_room.py --stills
"""
from shorts.scene import HALF, OFF, cover, face, hold, kf, medium, shot, static_shot, wide  # noqa: F401

TITLE = "HOW A PRISONER BLEW APART MAXIMUM SECURITY USING PURE JOY"

BEATS = [
    {"id": "b1", "text": "One bad text message just slammed his apartment walls right into his face.", "pause": 0.10},
    {"id": "b2", "text": "Here, your room shrinks when you're stressed, and expands when you're happy.", "pause": 0.08},
    {"id": "b3", "text": "One inmate sits in the tightest cell in maximum security.", "pause": 0.10},
    {"id": "b4", "text": "Landlords hire stand-up comedians just to keep buildings from collapsing into shoeboxes.", "pause": 0.08},
    {"id": "b5", "text": "One bad argument crushes your neighbor's kitchen, and one sad song shrinks the whole floor.", "pause": 0.08},
    {"id": "b6", "text": "The prison kept inmates miserable on purpose, so their cells stayed cramped and inescapable.", "pause": 0.10},
    {"id": "b7", "text": "Nobody noticed one prisoner doing the exact opposite:", "pause": 0.08},
    {"id": "b8", "text": "forcing himself into pure, manic, unstoppable joy.", "pause": 0.10},
    {"id": "b9", "text": "His cell expanded into a fifty-foot ballroom, blowing the prison walls apart,", "pause": 0.08},
    {"id": "b10", "text": "and he waltzed straight out to freedom.", "pause": 0.12},
    {"id": "b11", "text": "Because where rooms resize with your mood, one rough morning is all it takes before...", "pause": 0.30},
]

MUSIC = {"file": "music/solar-drift.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b7", "b8.end")]}

SFX = [
    ("b1", "ding_dong"),
    ("b1+0.9", "impact"),
    ("b2+0.4", "pop", {"f": 500}),
    ("b3", "bell_low"),
    ("b4+0.6", "laugh"),
    ("b5", "thud"),
    ("b6", "sad"),
    ("b7+0.4", "riser", {"dur": 2.0}),
    ("b8", "laugh"),
    ("b9", "impact"),
    ("b9+1.0", "reveal"),
    ("b10+0.4", "sparkle"),
    ("b11+0.8", "twist"),
]

CAST = {
    "wing": {"kit": "wingedboy"},
    "prisoner": {"extends": "builderman", "hair": {"style": "buzz", "color": "black"},
                 "top": {"style": "plaid", "color": "gray", "secondary": "charcoal"},
                 "bottom": {"style": "pants", "color": "gray"}},
    "comedian": {"extends": "cool_kid", "hair": {"style": "fluffySwept", "color": "ginger"},
                 "top": {"style": "jacket", "color": "purple", "secondary": "yellow"},
                 "accessories": ["sunglasses"]},
    "tenant_a": {"extends": "real_mom", "hair": {"style": "bob", "color": "darkBrown"},
                 "top": {"style": "sweater", "color": "rose"}},
    "tenant_b": {"extends": "dad", "hair": {"style": "curly", "color": "black"},
                 "top": {"style": "pullover", "color": "teal"}},
    "guard_a": {"extends": "principal", "hair": {"style": "buzz", "color": "gray"},
                "top": {"style": "uniform", "color": "navy", "secondary": "sky"}},
    "guard_b": {"extends": "teacher_man", "hair": {"style": "sidePart", "color": "brown"},
                "top": {"style": "uniform", "color": "navy", "secondary": "sky"}},
}


def walls(prefix, keys_left, keys_right, color="#F5EFE0"):
    """Two big mood walls; keys are (frame, x) lists, mirrored by caller sign."""
    def mk(fid, keys):
        return {"id": fid, "shape": "box", "size": [1.2, 10, 11], "color": color,
                "roughness": 0.95,
                "keyframes": [{"frame": f, "position": [x, 5, -0.5]} for f, x in keys]}
    return [mk(prefix + "L", keys_left), mk(prefix + "R", keys_right)]


def bars(prefix, start, mid, end, spread=0.0, sink=0.0):
    """Cell bars across the front; spread widens gaps, sink drops them away."""
    fx = []
    for i in range(7):
        x0 = -3.0 + i * 1.0
        x1 = x0 * (1 + spread)
        fx.append({"id": f"{prefix}{i}", "shape": "box", "size": [0.22, 7.5, 0.22],
                   "color": "#1F2937", "roughness": 0.5,
                   "keyframes": [
                       {"frame": start, "position": [x0, 3.75, 3.2]},
                       {"frame": mid, "position": [x1, 3.75 - sink * 0.4, 3.2]},
                       {"frame": end, "position": [x1, 3.75 - sink, 3.2]}]})
    fx.append({"id": prefix + "top", "shape": "box", "size": [7.4, 0.35, 0.35],
               "color": "#1F2937", "roughness": 0.5,
               "keyframes": [{"frame": start, "position": [0, 7.4, 3.2]},
                             {"frame": mid, "position": [0, 7.4 - sink * 0.4, 3.2]},
                             {"frame": end, "position": [0, 7.4 - sink, 3.2]}]})
    return fx


def phone(start, end, x, y, z):
    return [{"id": "phone", "shape": "blank-phone", "scale": 0.26, "color": "#111827",
             "keyframes": [{"frame": start, "position": [x, y, z]},
                           {"frame": end, "position": [x, y, z]}]}]


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # rule + cell stakes (bedroom cell)
    S3 = B["b4"] - 1    # comedian lobby (living room)
    S4 = B["b5"] - 1    # argument crushes kitchen
    S5 = B["b6"] - 1    # prison miserable (cell)
    S6 = B["b7"] - 1    # twist: joy, walls move out
    S7 = B["b9"] - 1    # ballroom payoff
    S8 = B["b11"] - 1   # loop living room mirror

    WING_P = [0, 0, 1.0]
    CELL_P = [0, 0, 0.2]
    scenes = []

    # 1. HOOK - living room: bad text, walls slam into his face
    scenes.append({
        "id": "hook", "location": "living_room", "variant": "blue",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": cover(0, S2, [
            lambda a, b: static_shot(a, b, [0, 6.2, 17.5], [0, 3.6, 0.5], 54),
            lambda a, b: medium(a, b, WING_P, dist=12.5),
        ]),
        "fx": walls("hookwall",
                    [(0, -8.5), (B["b1"] + 26, -8.5), (B["b1"] + 44, -2.6), (S2, -2.6)],
                    [(0, 8.5), (B["b1"] + 26, 8.5), (B["b1"] + 44, 2.6), (S2, 2.6)])
              + phone(0, S2, 1.7, 2.7, 2.3),
        "characters": {
            "wing": [kf(0, WING_P, 0.25, "idle", "smile", bubble="We're done."),
                     kf(B["b1"] + 30, WING_P, 0.15, "idle", "shocked"),
                     kf(B["b1"] + 46, WING_P, 0.1, "idle", "panic", bubble="THE WALLS!"),
                     kf(S2, WING_P, 0.1, "idle", "panic")],
        },
    })

    # 2. STAKES - bedroom cell: tight walls + bars, prisoner cramped
    scenes.append({
        "id": "cell_stakes", "location": "bedroom", "variant": "white",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: static_shot(a, b, [0, 6.0, 16.5], [0, 3.5, 0], 54),
            lambda a, b: medium(a, b, CELL_P, dist=12),
        ]),
        "fx": walls("cellwall", [(S2, -3.6), (S3, -3.6)], [(S2, 3.6), (S3, 3.6)],
                    color="#D1D5DB")
              + bars("bar", S2, (S2 + S3) // 2, S3),
        "characters": {
            "prisoner": [kf(S2, CELL_P, 0.2, "idle", "deadpan", bubble="Maximum security."),
                         kf(S3, CELL_P, 0.2, "idle", "deadpan")],
        },
    })

    # 3. COMEDIAN - living room: tenants laugh, walls breathe outward
    scenes.append({
        "id": "comedian", "location": "living_room", "variant": "green",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda a, b: wide(a, b, [0, 0, 0.6], 21),
            lambda a, b: medium(a, b, [0, 0, 0.6], dist=15),
        ]),
        "fx": walls("lobwall",
                    [(S3, -5.2), (S4, -9.0)], [(S3, 5.2), (S4, 9.0)]),
        "characters": {
            "comedian": [kf(S3, [0, 0, 0.6], 0.2, "dance", "laugh", bubble="Tough crowd!"),
                         kf(S4, [0, 0, 0.6], 0.2, "celebrate", "laugh")],
            "tenant_a": hold(S3, S4, [-4.8, 0, 1.6], 0.5, "celebrate", "laugh"),
            "tenant_b": hold(S3, S4, [4.8, 0, 1.6], -0.5, "celebrate", "laugh"),
        },
    })

    # 4. ARGUMENT - kitchen: shouting match, wall crushes in from the right
    scenes.append({
        "id": "argument", "location": "kitchen", "variant": "yellow",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: static_shot(a, b, [0, 6.2, 17], [0, 3.6, 0], 54),
            lambda a, b: medium(a, b, [-1.5, 0, 0.8], dist=12.5),
        ]),
        "fx": walls("argwall",
                    [(S4, -9.0), (S5, -9.0)],
                    [(S4, 8.5), (B["b5"] + 18, 8.5), (S5, 3.1)], color="#FCA5A5"),
        "characters": {
            "tenant_a": [kf(S4, [-3.6, 0, 0.8], 0.7, "point", "angry", bubble="YOU NEVER LISTEN!"),
                         kf(S5, [-3.6, 0, 0.8], 0.7, "point", "angry")],
            "tenant_b": [kf(S4, [1.2, 0, 0.8], -0.7, "point", "angry", bubble="ME?!"),
                         kf(B["b5"] + 22, [1.2, 0, 0.8], -0.4, "idle", "panic"),
                         kf(S5, [1.0, 0, 0.8], -0.4, "idle", "panic")],
        },
    })

    # 5. PRISON MISERABLE - cell tighter, grey food, guards smug outside bars
    scenes.append({
        "id": "miserable", "location": "bedroom", "variant": "white",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: static_shot(a, b, [0, 6.0, 16.5], [0, 3.5, 0], 54),
            lambda a, b: medium(a, b, CELL_P, dist=12),
        ]),
        "fx": walls("miswall", [(S5, -3.2), (S6, -3.0)], [(S5, 3.2), (S6, 3.0)],
                    color="#D1D5DB")
              + bars("mbar", S5, (S5 + S6) // 2, S6)
              + [{"id": "greyfood", "shape": "box", "size": [1.0, 0.35, 1.0],
                  "color": "#6B7280", "roughness": 1.0,
                  "keyframes": [{"frame": S5, "position": [1.4, 0.2, 1.2]},
                                {"frame": S6, "position": [1.4, 0.2, 1.2]}]}],
        "characters": {
            "prisoner": [kf(S5, CELL_P, 0.15, "idle", "deadpan", bubble="Grey food again."),
                         kf(S6, CELL_P, 0.15, "idle", "deadpan")],
            "guard_a": hold(S5, S6, [-5.6, 0, 4.6], 0.6, "idle", "cool"),
            "guard_b": hold(S5, S6, [5.6, 0, 4.6], -0.6, "idle", "cool"),
        },
    })

    # 6. TWIST - prisoner forces joy; walls creep out, bars spread
    scenes.append({
        "id": "joy", "location": "bedroom", "variant": "white",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: medium(a, b, CELL_P, dist=12),
            lambda a, b: static_shot(a, b, [0, 6.0, 16.5], [0, 3.5, 0], 54),
        ]),
        "fx": walls("joywall",
                    [(S6, -3.0), (B["b8"], -4.6), (S7, -7.5)],
                    [(S6, 3.0), (B["b8"], 4.6), (S7, 7.5)], color="#E5E7EB")
              + bars("jbar", S6, B["b8"], S7, spread=0.55, sink=1.6),
        "characters": {
            "prisoner": [kf(S6, CELL_P, 0.15, "idle", "deadpan"),
                         kf(B["b8"], CELL_P, 0.2, "dance", "laugh", bubble="HA! HA! HA!"),
                         kf(S7, CELL_P, 0.2, "dance", "laugh")],
            "guard_a": [kf(S6, [-5.6, 0, 4.6], 0.6, "idle", "cool"),
                        kf(S7, [-5.6, 0, 4.6], 0.6, "idle", "shocked", bubble="The walls?!")],
            "guard_b": hold(S6, S7, [5.6, 0, 4.6], -0.6, "idle", "shocked"),
        },
    })

    # 7. PAYOFF - ballroom: walls gone wide, bars sunk, prisoner waltzes out
    scenes.append({
        "id": "ballroom", "location": "bedroom", "variant": "white",
        "startFrame": S7, "endFrame": S8,
        "cameraShots": cover(S7, S8, [
            lambda a, b: wide(a, b, [0, 0, 0.6], 22),
            lambda a, b: medium(a, b, [0, 0, 2.2], dist=13),
        ]),
        "fx": walls("ballwall",
                    [(S7, -7.5), (B["b9"] + 16, -13.5), (S8, -13.5)],
                    [(S7, 7.5), (B["b9"] + 16, 13.5), (S8, 13.5)], color="#FEF3C7")
              + bars("bbar", S7, B["b9"] + 16, S8, spread=1.3, sink=8.8),
        "characters": {
            "prisoner": [kf(S7, CELL_P, 0.2, "dance", "laugh", bubble="FREEDOM!"),
                         kf(B["b10"], [0, 0, 3.4], 0.3, "dance", "laugh"),
                         kf(S8, [0, 0, 4.6], 0.3, "celebrate", "laugh")],
            "guard_a": hold(S7, S8, [-5.8, 0, 4.8], 0.6, "idle", "panic"),
            "guard_b": hold(S7, S8, [5.8, 0, 4.8], -0.6, "idle", "panic"),
        },
    })

    # 8. LOOP - living room mirror: phone buzzes, walls twitch inward
    scenes.append({
        "id": "loop", "location": "living_room", "variant": "blue",
        "startFrame": S8, "endFrame": END,
        "cameraShots": cover(S8, END, [
            lambda a, b: static_shot(a, b, [0, 6.2, 17.5], [0, 3.6, 0.5], 54),
            lambda a, b: medium(a, b, WING_P, dist=12.5),
        ]),
        "fx": walls("loopwall",
                    [(S8, -8.5), (B["b11"] + 40, -8.5), (END, -5.4)],
                    [(S8, 8.5), (B["b11"] + 40, 8.5), (END, 5.4)])
              + phone(S8, END, 1.7, 2.7, 2.3),
        "characters": {
            "wing": [kf(S8, WING_P, 0.25, "idle", "smile", bubble="We need to talk."),
                     kf(B["b11"] + 44, WING_P, 0.15, "idle", "shocked"),
                     kf(END, WING_P, 0.1, "idle", "panic")],
        },
    })

    return scenes
