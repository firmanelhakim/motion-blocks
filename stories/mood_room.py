"""HOW A PRISONER BLEW APART MAXIMUM SECURITY USING PURE JOY - One Strange Rule.

Script 8 of 10 (the maintainer, 2026-12-14): rooms resize with mood; a prisoner
laughs his cell apart into a ballroom and waltzes out.

Fix round 1 (v2):
- Hook walls start moving at f6 and are slammed in by f30.
- Payoff restaged on a plain studio set dressed as a grand hall: checkered
  dance floor, columns, chandelier, wall panels visibly bursting outward
  and falling, cell bars lying flat at the sides away from the prisoner.
  No bedroom furniture. Then a separate escape scene: he waltzes through
  the breached doorway on the street, past two whole guards, to freedom.
- Guards whole in frame (foreground pair) in miserable / joy / payoff /
  escape scenes; tenants pulled in; bars offset so the prisoner's face is
  never bisected; phone held at his hand.
- Argument: BOTH pink walls visibly close in across the whole scene.
- Loop final frame = hook frame 0 exactly (wide framing, smile, bubble,
  walls wide, phone in hand).

Build: python scripts/make_short.py stories/mood_room.py --skip-tts --stills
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


def W(a, b, dist=20, cx=0, h=7.2, ty=4.0, fov=57):
    """Wide whole-body static framing (no medium crops anywhere)."""
    return static_shot(a, b, [cx, h, dist], [cx, ty, -1], fov)


def walls(prefix, keys_left, keys_right, color="#F5EFE0"):
    """Two big mood walls; keys are (frame, x) lists, mirrored by caller sign."""
    def mk(fid, keys):
        return {"id": fid, "shape": "box", "size": [1.2, 10, 11], "color": color,
                "roughness": 0.95,
                "keyframes": [{"frame": f, "position": [x, 5, -0.5]} for f, x in keys]}
    return [mk(prefix + "L", keys_left), mk(prefix + "R", keys_right)]


BAR_X = (-3.3, -2.2, -1.1, 1.1, 2.2, 3.3)  # centre gap: face never bisected


def bars(prefix, keys_fn):
    """Cell bars; keys_fn(x0) -> keyframe list for the bar starting at x0."""
    fx = []
    for i, x0 in enumerate(BAR_X):
        fx.append({"id": f"{prefix}{i}", "shape": "box", "size": [0.22, 7.5, 0.22],
                   "color": "#1F2937", "roughness": 0.5, "keyframes": keys_fn(x0)})
    return fx


def bar_rail(prefix, keys):
    return [{"id": prefix + "top", "shape": "box", "size": [7.4, 0.35, 0.35],
             "color": "#1F2937", "roughness": 0.5,
             "keyframes": [{"frame": f, "position": p} for f, p in keys]}]


def phone(start, end):
    """Phone held at WingedBoy's right hand (he stands at [0,0,1])."""
    return [{"id": "phone", "shape": "blank-phone", "scale": 0.26, "color": "#111827",
             "keyframes": [{"frame": start, "position": [1.3, 2.95, 1.9]},
                           {"frame": end, "position": [1.3, 2.95, 1.9]}]}]


def box(fid, keys, size, color, rotation=None):
    fx = {"id": fid, "shape": "box", "size": size, "color": color, "roughness": 0.85,
          "keyframes": [{"frame": f, "position": p} for f, p in keys]}
    if rotation:
        fx["rotation"] = rotation
    return fx


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # rule + cell stakes (bedroom cell)
    S3 = B["b4"] - 1    # comedian lobby (living room)
    S4 = B["b5"] - 1    # argument crushes kitchen
    S5 = B["b6"] - 1    # prison miserable (cell)
    S6 = B["b7"] - 1    # twist: joy, walls move out
    S7 = B["b9"] - 1    # ballroom payoff (studio grand hall)
    S7B = B["b10"] - 1  # escape through the breach (street)
    S8 = B["b11"] - 1   # loop living room mirror

    WING_P = [0, 0, 1.0]
    CELL_P = [0, 0, -0.4]
    GUARD_L = [-3.1, 0, 4.6]
    GUARD_R = [3.1, 0, 4.6]
    HOOK_CAM = lambda a, b: static_shot(a, b, [0, 6.4, 18], [0, 3.7, 0.5], 56)
    scenes = []

    # 1. HOOK - living room: bad text; walls move from f6, slammed by f30.
    #    Frame 0 (wide, smile, "We're done.", walls wide) = loop final frame.
    scenes.append({
        "id": "hook", "location": "living_room", "variant": "blue",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": [HOOK_CAM(0, 62), W(62, S2, dist=16.5, h=6.0, ty=3.6, fov=55)],
        "fx": walls("hookwall",
                    [(0, -7.6), (6, -7.6), (30, -2.8), (S2, -2.8)],
                    [(0, 7.6), (6, 7.6), (30, 2.8), (S2, 2.8)])
              + phone(0, S2),
        "characters": {
            "wing": [kf(0, WING_P, 0.25, "idle", "smile", bubble="We're done."),
                     kf(20, WING_P, 0.15, "idle", "shocked"),
                     kf(34, WING_P, 0.1, "idle", "panic", bubble="THE WALLS!"),
                     kf(S2, WING_P, 0.1, "idle", "panic")],
        },
    })

    # 2. STAKES - cell: tight grey walls + bars (centre gap for his face)
    scenes.append({
        "id": "cell_stakes", "location": "bedroom", "variant": "white",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: W(a, b, dist=19.5, h=6.9, ty=3.9, fov=56),
            lambda a, b: W(a, b, dist=18, h=6.5, ty=3.8, fov=55),
        ]),
        "fx": walls("cellwall", [(S2, -3.5), (S3, -3.5)], [(S2, 3.5), (S3, 3.5)],
                    color="#D1D5DB")
              + bars("bar", lambda x0: [{"frame": S2, "position": [x0, 3.75, 2.6]},
                                        {"frame": S3, "position": [x0, 3.75, 2.6]}])
              + bar_rail("bar", [(S2, [0, 7.4, 2.6]), (S3, [0, 7.4, 2.6])]),
        "characters": {
            "prisoner": [kf(S2, CELL_P, 0.2, "idle", "deadpan", bubble="Maximum security."),
                         kf(S3, CELL_P, 0.2, "idle", "deadpan")],
        },
    })

    # 3. COMEDIAN - living room: tenants laugh, walls breathe outward.
    #    Tenants pulled in and whole; spacing kept via depth stagger.
    scenes.append({
        "id": "comedian", "location": "living_room", "variant": "green",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda a, b: W(a, b, dist=22, h=7.6, ty=4.1, fov=58),
            lambda a, b: W(a, b, dist=20.5, h=7.2, ty=4.0, fov=57),
        ]),
        "fx": walls("lobwall",
                    [(S3, -5.6), (S4, -8.8)], [(S3, 5.6), (S4, 8.8)]),
        "characters": {
            "comedian": [kf(S3, [0, 0, -1.0], 0.2, "dance", "laugh", bubble="Tough crowd!"),
                         kf(S4, [0, 0, -1.0], 0.2, "celebrate", "laugh")],
            "tenant_a": hold(S3, S4, [-3.2, 0, 2.4], 0.5, "celebrate", "laugh"),
            "tenant_b": hold(S3, S4, [3.2, 0, 2.4], -0.5, "celebrate", "laugh"),
        },
    })

    # 4. ARGUMENT - kitchen: BOTH pink walls visibly close in, in frame,
    #    across the whole scene (from the edges to just beside the pair).
    scenes.append({
        "id": "argument", "location": "kitchen", "variant": "yellow",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: W(a, b, dist=20.5, h=7.3, ty=4.0, fov=57),
            lambda a, b: W(a, b, dist=19.5, h=7.0, ty=3.9, fov=56),
        ]),
        "fx": walls("argwall",
                    [(S4, -6.6), (S5, -4.3)], [(S4, 6.6), (S5, 4.3)],
                    color="#F472B6"),
        "characters": {
            "tenant_a": [kf(S4, [-2.5, 0, 1.2], 0.7, "point", "angry",
                            bubble="YOU NEVER LISTEN!"),
                         kf(S5, [-2.5, 0, 1.2], 0.7, "point", "angry")],
            "tenant_b": [kf(S4, [2.5, 0, 1.2], -0.7, "point", "angry", bubble="ME?!"),
                         kf(B["b5"] + 40, [2.5, 0, 1.2], -0.4, "idle", "panic"),
                         kf(S5, [2.5, 0, 1.2], -0.4, "idle", "panic")],
        },
    })

    # 5. PRISON MISERABLE - cell tighter, grey food, BOTH guards whole in
    #    the foreground outside the bars.
    scenes.append({
        "id": "miserable", "location": "bedroom", "variant": "white",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: W(a, b, dist=22.5, h=7.8, ty=4.1, fov=58),
            lambda a, b: W(a, b, dist=21, h=7.4, ty=4.0, fov=57),
        ]),
        "fx": walls("miswall", [(S5, -3.3), (S6, -3.1)], [(S5, 3.3), (S6, 3.1)],
                    color="#D1D5DB")
              + bars("mbar", lambda x0: [{"frame": S5, "position": [x0, 3.75, 2.6]},
                                         {"frame": S6, "position": [x0, 3.75, 2.6]}])
              + bar_rail("mbar", [(S5, [0, 7.4, 2.6]), (S6, [0, 7.4, 2.6])])
              + [box("greyfood", [(S5, [1.5, 0.2, 0.9]), (S6, [1.5, 0.2, 0.9])],
                     [1.0, 0.35, 1.0], "#6B7280")],
        "characters": {
            "prisoner": [kf(S5, CELL_P, 0.15, "idle", "deadpan", bubble="Grey food again."),
                         kf(S6, CELL_P, 0.15, "idle", "deadpan")],
            "guard_a": hold(S5, S6, GUARD_L, 0.35, "idle", "cool"),
            "guard_b": hold(S5, S6, GUARD_R, -0.35, "idle", "cool"),
        },
    })

    # 6. TWIST - prisoner forces joy; walls creep out, bars spread wide and
    #    sink at the sides (never across his legs), guards whole + shocked.
    scenes.append({
        "id": "joy", "location": "bedroom", "variant": "white",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: W(a, b, dist=22.5, h=7.8, ty=4.1, fov=58),
            lambda a, b: W(a, b, dist=21, h=7.4, ty=4.0, fov=57),
        ]),
        "fx": walls("joywall",
                    [(S6, -3.1), (B["b8"], -5.0), (S7, -8.2)],
                    [(S6, 3.1), (B["b8"], 5.0), (S7, 8.2)], color="#E5E7EB")
              + bars("jbar", lambda x0: [
                    {"frame": S6, "position": [x0, 3.75, 2.6]},
                    {"frame": B["b8"], "position": [x0 * 1.7, 3.75, 2.6]},
                    {"frame": S7, "position": [x0 * 1.9, -3.6, 2.6]}])
              + bar_rail("jbar", [(S6, [0, 7.4, 2.6]), (B["b8"], [0, 7.4, 2.6]),
                                  (S7, [0, -1.5, 2.6])]),
        "characters": {
            "prisoner": [kf(S6, CELL_P, 0.15, "idle", "deadpan"),
                         kf(B["b8"], CELL_P, 0.2, "dance", "laugh", bubble="HA! HA! HA!"),
                         kf(S7, CELL_P, 0.2, "dance", "laugh")],
            "guard_a": [kf(S6, GUARD_L, 0.35, "idle", "cool"),
                        kf(B["b8"] + 20, GUARD_L, 0.35, "idle", "shocked",
                           bubble="The walls?!"),
                        kf(S7, GUARD_L, 0.35, "idle", "panic")],
            "guard_b": hold(S6, S7, GUARD_R, -0.35, "idle", "shocked"),
        },
    })

    # 7. PAYOFF - grand hall on the studio set: checkered dance floor,
    #    columns, chandelier; the cell wall panels BURST outward and fall;
    #    bars lie flat at the sides. Guards whole, prisoner dances centre.
    hall = []
    for ix in range(-3, 4):
        for iz in range(-1, 4):
            hall.append(box(f"tile{ix}_{iz}",
                            [(S7, [ix * 1.9, 0.06, iz * 1.9 - 0.6]),
                             (S7B, [ix * 1.9, 0.06, iz * 1.9 - 0.6])],
                            [1.86, 0.12, 1.86],
                            "#FEF3C7" if (ix + iz) % 2 else "#92400E"))
    for side, cx in (("l", -5.6), ("r", 5.6)):
        hall.append(box(f"column{side}", [(S7, [cx, 4.6, -3.2]), (S7B, [cx, 4.6, -3.2])],
                        [1.15, 9.2, 1.15], "#F8FAFC"))
        hall.append(box(f"capital{side}", [(S7, [cx, 9.4, -3.2]), (S7B, [cx, 9.4, -3.2])],
                        [1.8, 0.55, 1.8], "#F59E0B"))
        hall.append(box(f"colbase{side}", [(S7, [cx, 0.35, -3.2]), (S7B, [cx, 0.35, -3.2])],
                        [1.7, 0.7, 1.7], "#F59E0B"))
    hall.append(box("backwall", [(S7, [0, 5.2, -5.6]), (S7B, [0, 5.2, -5.6])],
                    [15, 10.4, 0.5], "#FDE68A"))
    hall.append(box("arch_l", [(S7, [-3.1, 3.4, -5.2]), (S7B, [-3.1, 3.4, -5.2])],
                    [1.0, 6.8, 0.4], "#B45309"))
    hall.append(box("arch_r", [(S7, [3.1, 3.4, -5.2]), (S7B, [3.1, 3.4, -5.2])],
                    [1.0, 6.8, 0.4], "#B45309"))
    hall.append(box("arch_top", [(S7, [0, 7.1, -5.2]), (S7B, [0, 7.1, -5.2])],
                    [7.2, 0.9, 0.4], "#B45309"))
    # chandelier: gold ring + glowing spheres + stem
    hall.append({"id": "chandelier", "shape": "ring", "radius": 1.7, "tube": 0.16,
                 "color": "#F59E0B", "emissive": "#92400E", "emissiveIntensity": 0.5,
                 "rotation": [1.5708, 0, 0],
                 "keyframes": [{"frame": S7, "position": [0, 8.6, -1.2]},
                               {"frame": S7B, "position": [0, 8.6, -1.2]}]})
    hall.append(box("chand_stem", [(S7, [0, 10.2, -1.2]), (S7B, [0, 10.2, -1.2])],
                    [0.18, 3.0, 0.18], "#92400E"))
    for i in range(6):
        import math
        ang = i * math.pi / 3
        hall.append({"id": f"chand_bulb{i}", "shape": "sphere", "radius": 0.34,
                     "color": "#FDE68A", "emissive": "#F59E0B", "emissiveIntensity": 0.9,
                     "keyframes": [{"frame": S7, "position": [1.7 * math.cos(ang), 8.85,
                                                              -1.2 + 1.7 * math.sin(ang)]},
                                   {"frame": S7B, "position": [1.7 * math.cos(ang), 8.85,
                                                               -1.2 + 1.7 * math.sin(ang)]}]})
    # bursting wall panels: start upright beside the cell, fly outward + fall
    burst = B["b9"] + 42
    hall.append(box("panel_l", [(S7, [-4.4, 4.4, 0.4]), (burst, [-7.3, 1.9, 0.4]),
                                (S7B, [-7.3, 1.9, 0.4])],
                    [1.1, 8.8, 7.5], "#D1D5DB", rotation=[0, 0, 0.42]))
    hall.append(box("panel_r", [(S7, [4.4, 4.4, 0.4]), (burst, [7.3, 1.9, 0.4]),
                                (S7B, [7.3, 1.9, 0.4])],
                    [1.1, 8.8, 7.5], "#D1D5DB", rotation=[0, 0, -0.42]))
    for i, (dx, dy) in enumerate([(-3.8, 6.5), (3.8, 6.8), (-4.4, 3.2), (4.4, 3.0)]):
        hall.append(box(f"debris{i}",
                        [(S7, [dx, dy, 1.2]), (burst, [dx * 1.65, 0.5, 1.6]),
                         (S7B, [dx * 1.65, 0.5, 1.6])],
                        [0.85, 0.85, 0.85], "#9CA3AF", rotation=[0.4 * i, 0.3, 0.5]))
    # fallen bars lying flat at the sides, away from the prisoner
    for i, bx in enumerate((-4.9, -4.35, 4.35, 4.9)):
        hall.append(box(f"fallenbar{i}", [(S7, [bx, 0.16, 1.4]), (S7B, [bx, 0.16, 1.4])],
                        [0.22, 0.22, 7.5], "#1F2937"))
    scenes.append({
        "id": "ballroom", "location": "studio", "variant": "white",
        "startFrame": S7, "endFrame": S7B,
        "cameraShots": cover(S7, S7B, [
            lambda a, b: W(a, b, dist=23, h=8.0, ty=4.3, fov=58),
            lambda a, b: W(a, b, dist=21.5, h=7.6, ty=4.2, fov=57),
        ]),
        "fx": hall,
        "characters": {
            "prisoner": [kf(S7, [0, 0, -0.4], 0.2, "dance", "laugh", bubble="FREEDOM!"),
                         kf(S7B, [0, 0, 1.0], 0.25, "dance", "laugh")],
            "guard_a": hold(S7, S7B, GUARD_L, 0.35, "idle", "panic"),
            "guard_b": hold(S7, S7B, GUARD_R, -0.35, "idle", "panic"),
        },
    })

    # 8. ESCAPE - street outside the breached wall: prisoner waltzes through
    #    the gap, past both whole guards, toward camera and freedom.
    scenes.append({
        "id": "escape", "location": "street",
        "startFrame": S7B, "endFrame": S8,
        "cameraShots": [W(S7B, S8, dist=23, h=8.0, ty=4.3, fov=58)],
        "fx": [
            box("breach_l", [(S7B, [-4.3, 4.0, -2.8]), (S8, [-4.3, 4.0, -2.8])],
                [4.6, 8.0, 0.7], "#9CA3AF"),
            box("breach_r", [(S7B, [4.3, 4.0, -2.8]), (S8, [4.3, 4.0, -2.8])],
                [4.6, 8.0, 0.7], "#9CA3AF"),
            box("breach_top", [(S7B, [0, 8.3, -2.8]), (S8, [0, 8.3, -2.8])],
                [4.2, 1.2, 0.7], "#9CA3AF"),
            box("breach_fallen", [(S7B, [-2.9, 0.8, -0.6]), (S8, [-2.9, 0.8, -0.6])],
                [3.4, 0.7, 2.2], "#6B7280", rotation=[0.12, 0.4, 0.08]),
            box("breach_rubble", [(S7B, [2.7, 0.45, -0.4]), (S8, [2.7, 0.45, -0.4])],
                [1.6, 0.9, 1.4], "#6B7280", rotation=[0.3, 0.2, 0.4]),
        ],
        "characters": {
            "prisoner": [kf(S7B, [0, 0, -2.2], 0.15, "dance", "laugh"),
                         kf(B["b10"] + 22, [0, 0, 1.2], 0.2, "dance", "laugh",
                            bubble="Freedom!"),
                         kf(S8, [0, 0, 3.4], 0.2, "celebrate", "laugh")],
            "guard_a": hold(S7B, S8, [-4.7, 0, 0.6], 0.7, "idle", "shocked"),
            "guard_b": hold(S7B, S8, [4.7, 0, 0.6], -0.7, "idle", "shocked"),
        },
    })

    # 9. LOOP - living room mirror: walls ease back wide as he smiles at the
    #    phone again; final frame = hook frame 0 exactly.
    scenes.append({
        "id": "loop", "location": "living_room", "variant": "blue",
        "startFrame": S8, "endFrame": END,
        "cameraShots": [W(S8, END - 72, dist=16.5, h=6.0, ty=3.6, fov=55),
                        HOOK_CAM(END - 72, END)],
        "fx": walls("loopwall",
                    [(S8, -4.6), (END - 36, -7.6), (END, -7.6)],
                    [(S8, 4.6), (END - 36, 7.6), (END, 7.6)])
              + phone(S8, END),
        "characters": {
            "wing": [kf(S8, WING_P, 0.15, "idle", "shocked", bubble="Another text?!"),
                     kf(END - 52, WING_P, 0.25, "idle", "smile", bubble="We're done."),
                     kf(END, WING_P, 0.25, "idle", "smile", bubble="We're done.")],
        },
    })

    return scenes
