"""HOW AN UNFINISHED WEDDING CAKE SAVED AN ENTIRE TOWN - One Strange Rule batch.

Script 6 of 10 (the maintainer, 2026-12-14): leftovers never disappear until eaten;
a baker dams a flood with forty unfinished wedding cakes.

Fix round 1 (v2): escalation split into tiny-portion pedestal / warehouse
interior with giant broccoli / free-sample scenes (no camera through shop
geometry); payoff = two-row cake wall (7 stacks) with the flood slab
advancing from behind and stopping touching the back row, baker + townsfolk
whole in the foreground; loop mirrors the hook exactly (same adult baker,
same camera, same airborne fries over the same static pile, same bubble).
All shots are wide whole-body framings; actors pulled in from the edges.

Build: python scripts/make_short.py stories/leftovers_forever.py --skip-tts --stills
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


def W(a, b, dist=20, cx=0, h=7.2, ty=4.0, fov=57):
    """Wide whole-body static framing (no medium crops anywhere)."""
    return static_shot(a, b, [cx, h, dist], [cx, ty, -1], fov)


# --- fries: static pile + airborne set whose f0 state the loop returns to ---
PILE = [(1.2, 0.4, 0.6), (2.0, 0.4, 1.4), (2.8, 0.4, 0.5), (1.6, 0.75, 1.0),
        (2.4, 0.75, 1.1), (3.3, 0.4, 1.5), (0.7, 0.4, 1.6), (2.0, 1.05, 0.9)]
AIR = [(0.9, 7.6, 0.8), (1.7, 8.6, 1.3), (2.5, 7.9, 0.6), (3.2, 8.9, 1.2),
       (1.3, 6.7, 1.6), (2.9, 6.9, 1.7), (2.1, 9.4, 0.9), (3.6, 7.8, 0.7)]


def fries_pile(prefix, start, end):
    fx = []
    for i, (x, y, z) in enumerate(PILE):
        fx.append({"id": f"{prefix}pile{i}", "shape": "box", "size": [0.24, 1.15, 0.24],
                   "color": "#FACC15" if i % 3 else "#F59E0B", "roughness": 0.8,
                   "rotation": [0.9 * math.sin(i), i * 0.7, 1.1 * math.cos(i)],
                   "keyframes": [{"frame": start, "position": [x, y, z]},
                                 {"frame": end, "position": [x, y, z]}]})
    for i in range(3):
        fx.append({"id": f"{prefix}carton{i}", "shape": "box", "size": [0.95, 1.05, 0.6],
                   "color": "#DC2626", "roughness": 0.7, "rotation": [0.25 * i, i * 1.1, 0.15],
                   "keyframes": [{"frame": start, "position": [1.1 + i * 1.15, 0.55, 2.1]},
                                 {"frame": end, "position": [1.1 + i * 1.15, 0.55, 2.1]}]})
    return fx


def fries_air(prefix, keys_fn):
    """keys_fn(i, x, y, z) -> keyframe list for airborne fry i (y = hook f0 height)."""
    fx = []
    for i, (x, y, z) in enumerate(AIR):
        fx.append({"id": f"{prefix}air{i}", "shape": "box", "size": [0.24, 1.15, 0.24],
                   "color": "#FACC15" if i % 3 else "#F59E0B", "roughness": 0.8,
                   "rotation": [0.5 * math.sin(i), i * 0.7, 0.6 * math.cos(i)],
                   "keyframes": keys_fn(i, x, y, z)})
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


def box(fid, start, end, pos, size, color, rotation=None, opacity=None):
    fx = {"id": fid, "shape": "box", "size": size, "color": color, "roughness": 0.85,
          "keyframes": [{"frame": start, "position": pos},
                        {"frame": end, "position": pos}]}
    if rotation:
        fx["rotation"] = rotation
    if opacity is not None:
        fx["opacity"] = opacity
    return fx


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # rule + flood stakes (street)
    S3 = B["b4"] - 1    # tiny portion (studio restaurant set)
    S3B = B["b4"] + 74  # warehouse broccoli (studio warehouse set)
    S3C = B["b4"] + 149  # free sample (shopfront, wide only)
    S4 = B["b5"] - 1    # dam breaks (street, barriers wash away)
    S5 = B["b7"] - 1    # baker twist (kitchen)
    S6 = B["b8"] - 1    # cake dam payoff (crossroads)
    S7 = B["b10"] - 1   # loop (bedroom mirror of hook)

    BAKER_P = [-1.3, 0, 1.2]
    HOOK_CAM = lambda a, b: static_shot(a, b, [0, 6.8, 19], [0, 3.8, 0], 56)
    scenes = []

    # 1. HOOK - bedroom: fries already airborne over the pile, then bury him.
    #    Frame 0 state (baker point/smile + bubble, airborne fries, pile) is
    #    exactly what the loop's final frame returns to.
    scenes.append({
        "id": "hook", "location": "bedroom", "variant": "blue",
        "startFrame": 0, "endFrame": S2,
        "cameraShots": [HOOK_CAM(0, 60), W(60, S2, dist=17, cx=0.4, h=6.2, ty=3.6, fov=55)],
        "fx": fries_pile("fry", 0, S2) + fries_air("fry", lambda i, x, y, z: [
            {"frame": 0, "position": [x, y, z]},
            {"frame": 26 + i * 5, "position": [x, y, z]},
            {"frame": 52 + i * 5, "position": [x, 0.6 + (i % 3) * 0.3, z]},
            {"frame": S2, "position": [x, 0.6 + (i % 3) * 0.3, z]}]),
        "characters": {
            "baker": [kf(0, BAKER_P, 0.5, "point", "smile", bubble="Ten years of fries!"),
                      kf(44, BAKER_P, 0.35, "idle", "shocked"),
                      kf(S2, BAKER_P, 0.35, "idle", "shocked")],
        },
    })

    # 2. STAKES - street: flood wall advancing from the left, townsfolk flee
    #    right, whole bodies, pulled in from both edges.
    scenes.append({
        "id": "flood_stakes", "location": "street",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [
            lambda a, b: W(a, b, dist=23, h=7.8, ty=4.2, fov=58),
            lambda a, b: W(a, b, dist=21, cx=0.5, h=7.2, ty=4.0, fov=57),
        ]),
        "fx": [
            flood_box("flood", [(S2, [-16, 2.1, 1.6]), (B["b3"], [-13, 2.1, 1.6]),
                                (S3, [-10.5, 2.1, 1.6])], w=13, h=4.4, opacity=0.8),
            {"id": "rain", "shape": "rain", "scale": 1.4, "color": "#93C5FD",
             "keyframes": [{"frame": S2, "position": [-4, 7, 0]},
                           {"frame": S3, "position": [-4, 7, 0]}]},
        ],
        "characters": {
            "woman": [kf(S2, [-3.4, 0, 0.2], HALF, "sprint", "panic"),
                      kf(S3, [1.7, 0, 0.2], HALF, "sprint", "panic")],
            "man": [kf(S2, [-1.7, 0, 5.0], HALF, "sprint", "shocked", bubble="FLOOD!"),
                    kf(S3, [3.3, 0, 5.0], HALF, "sprint", "shocked")],
        },
    })

    # 3a. TINY PORTION - studio set: one pea on a plate on a tall pedestal,
    #     shopper pointing, $50 bubble. No shop geometry to clip through.
    scenes.append({
        "id": "tiny_portion", "location": "studio", "variant": "white",
        "startFrame": S3, "endFrame": S3B,
        "cameraShots": [W(S3, S3B, dist=19, h=6.8, ty=3.8, fov=56)],
        "fx": [
            box("pedestal", S3, S3B, [1.9, 1.5, 0.4], [1.5, 3.0, 1.5], "#374151"),
            box("plate", S3, S3B, [1.9, 3.12, 0.4], [2.3, 0.22, 2.3], "#F8FAFC"),
            {"id": "pea", "shape": "sphere", "radius": 0.3, "color": "#22C55E",
             "roughness": 0.6,
             "keyframes": [{"frame": S3, "position": [1.9, 3.5, 0.4]},
                           {"frame": S3B, "position": [1.9, 3.5, 0.4]}]},
            box("menu_board", S3, S3B, [0.7, 6.4, -2.6], [4.2, 2.2, 0.3], "#78350F"),
            box("menu_line1", S3, S3B, [0.7, 6.85, -2.4], [3.2, 0.34, 0.1], "#FDE68A"),
            box("menu_line2", S3, S3B, [0.7, 6.1, -2.4], [2.3, 0.34, 0.1], "#FDE68A"),
            box("table_l", S3, S3B, [-3.9, 1.05, -1.6], [2.6, 0.25, 2.0], "#92400E"),
            box("table_l_leg", S3, S3B, [-3.9, 0.5, -1.6], [0.35, 1.0, 0.35], "#451A03"),
        ],
        "characters": {
            "shopper": [kf(S3, [-2.4, 0, 0.8], 0.55, "point", "shocked",
                           bubble="Tiny portion: $50?!"),
                        kf(S3B, [-2.4, 0, 0.8], 0.55, "idle", "angry")],
        },
    })

    # 3b. WAREHOUSE - studio set dressed as a warehouse interior: shelf
    #     racking both sides, stacked crates, one GIANT broccoli centre-right,
    #     kid staring up at his childhood leftovers.
    wh = []
    for side, sx in (("l", -4.7), ("r", 4.7)):
        for j, ux in enumerate((sx - 1.1, sx + 1.1)):
            wh.append(box(f"rack{side}u{j}", S3B, S3C, [ux, 3.6, -2.2],
                          [0.32, 7.2, 0.32], "#1D4ED8"))
        for j, sy in enumerate((1.2, 3.4, 5.6)):
            wh.append(box(f"rack{side}s{j}", S3B, S3C, [sx, sy, -2.2],
                          [2.8, 0.28, 1.9], "#F59E0B"))
            for k in range(2):
                wh.append(box(f"rack{side}c{j}{k}", S3B, S3C,
                              [sx - 0.68 + k * 1.36, sy + 0.78, -2.2],
                              [1.25, 1.25, 1.25], "#B45309" if (j + k) % 2 else "#92400E"))
    for i, (cx, cy, cz) in enumerate([(-4.0, 0.75, 1.4), (-4.0, 2.25, 1.4),
                                      (4.1, 0.75, 1.8), (4.1, 2.25, 1.8)]):
        wh.append(box(f"floorcrate{i}", S3B, S3C, [cx, cy, cz], [1.5, 1.5, 1.5],
                      "#92400E" if i % 2 else "#B45309"))
    # giant broccoli: thick pale-green trunk + clustered dark-green crown
    wh.append(box("broc_trunk", S3B, S3C, [1.5, 1.7, -0.6], [1.5, 3.4, 1.5], "#86EFAC"))
    for i, (dx, dy, dz, r) in enumerate([(0, 4.7, 0, 2.0), (-1.6, 4.0, 0.2, 1.45),
                                         (1.6, 4.0, 0.2, 1.45), (-0.85, 5.7, -0.3, 1.5),
                                         (0.9, 5.75, -0.2, 1.55), (0, 3.9, 1.0, 1.35)]):
        wh.append({"id": f"broc_crown{i}", "shape": "sphere", "radius": r,
                   "color": "#15803D" if i % 2 else "#16A34A", "roughness": 0.95,
                   "keyframes": [{"frame": S3B, "position": [1.5 + dx, dy, -0.6 + dz]},
                                 {"frame": S3C, "position": [1.5 + dx, dy, -0.6 + dz]}]})
    scenes.append({
        "id": "warehouse", "location": "studio", "variant": "white",
        "startFrame": S3B, "endFrame": S3C,
        "cameraShots": [W(S3B, S3C, dist=19.5, h=6.9, ty=4.0, fov=57)],
        "fx": wh,
        "characters": {
            "kid": [kf(S3B, [-2.3, 0, 3.0], 0.6, "point", "shocked",
                       bubble="My broccoli. From 2016."),
                    kf(S3C, [-2.3, 0, 3.0], 0.6, "idle", "deadpan")],
        },
    })

    # 3c. FREE SAMPLE - shopfront wide shot only: sample tray on a stand,
    #     both townsfolk backing away from it, whole bodies.
    scenes.append({
        "id": "free_sample", "location": "shop",
        "startFrame": S3C, "endFrame": S4,
        "cameraShots": [W(S3C, S4, dist=21, h=7.4, ty=4.1, fov=57)],
        "fx": [
            box("sample_stand", S3C, S4, [0, 1.1, 0.6], [1.3, 2.2, 1.3], "#DC2626"),
            box("sample_tray", S3C, S4, [0, 2.32, 0.6], [2.2, 0.2, 1.6], "#F8FAFC"),
            {"id": "sample_bite", "shape": "sphere", "radius": 0.34, "color": "#F59E0B",
             "roughness": 0.7,
             "keyframes": [{"frame": S3C, "position": [0, 2.72, 0.6]},
                           {"frame": S4, "position": [0, 2.72, 0.6]}]},
        ],
        "characters": {
            "woman": [kf(S3C, [-2.7, 0, 1.6], 0.7, "idle", "panic", bubble="Free sample? NO."),
                      kf(S4, [-3.1, 0, 1.6], 0.7, "idle", "panic")],
            "man": [kf(S3C, [2.7, 0, 1.6], -0.7, "idle", "shocked"),
                    kf(S4, [3.1, 0, 1.6], -0.7, "idle", "shocked")],
        },
    })

    # 4. DAM BREAKS - street: concrete barriers wash right, flood behind them
    barriers = []
    for i in range(3):
        barriers.append({"id": f"bar{i}", "shape": "box", "size": [1.1, 2.6, 3.4],
                         "color": "#9CA3AF", "roughness": 0.95,
                         "rotation": [0, 0, 0.12 * (i - 1)],
                         "keyframes": [
                             {"frame": S4, "position": [-4.6, 1.3, -2.6 + i * 3.8]},
                             {"frame": B["b5"] + 22, "position": [-4.6, 1.3, -2.6 + i * 3.8]},
                             {"frame": S5, "position": [0.0 + i * 1.8, 0.75, -2.6 + i * 2.0]}]})
    scenes.append({
        "id": "dam_breaks", "location": "street",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda a, b: W(a, b, dist=23, h=7.8, ty=4.2, fov=58),
            lambda a, b: W(a, b, dist=21, cx=-0.5, h=7.2, ty=4.0, fov=57),
        ]),
        "fx": barriers + [
            flood_box("flood2", [(S4, [-13, 2.1, 1.2]), (B["b5"] + 22, [-10.5, 2.2, 1.2]),
                                 (S5, [-7.2, 2.3, 1.2])], w=12, h=4.4, opacity=0.62),
            {"id": "rain2", "shape": "rain", "scale": 1.5, "color": "#93C5FD",
             "keyframes": [{"frame": S4, "position": [-3, 7, 0]},
                           {"frame": S5, "position": [-3, 7, 0]}]},
        ],
        "characters": {
            "woman": [kf(S4, [2.9, 0, 4.4], -0.5, "idle", "panic", bubble="The barriers!"),
                      kf(S5, [3.3, 0, 4.4], 0.6, "sprint", "panic")],
        },
    })

    # 5. TWIST - kitchen: baker + towering unfinished wedding cake, whole body
    scenes.append({
        "id": "baker_twist", "location": "kitchen", "variant": "blue",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [
            lambda a, b: W(a, b, dist=20, h=7.2, ty=4.0, fov=57),
            lambda a, b: W(a, b, dist=18.5, cx=-0.6, h=6.8, ty=3.9, fov=56),
        ]),
        "fx": cake("bigcake", S5, S6, 2.5, -0.6, s=1.35),
        "characters": {
            "baker": [kf(S5, [-2.5, 0, 0.8], 0.55, "point", "smile"),
                      kf(B["b7"] + 40, [-2.5, 0, 0.8], 0.3, "celebrate", "laugh",
                         bubble="Indestructible!"),
                      kf(S6, [-2.5, 0, 0.8], 0.3, "celebrate", "laugh")],
        },
    })

    # 6. PAYOFF - crossroads: TWO-ROW cake wall (4 back + 3 front stacks);
    #    the flood slab advances from behind and stops touching the back row.
    #    Baker + woman whole in the foreground, clear of the wall.
    dam = []
    for i, cx in enumerate((-5.4, -1.8, 1.8, 5.4)):
        dam += cake(f"damb{i}", S6, S7, cx, -3.2, s=1.45)
    for i, cx in enumerate((-3.6, 0.0, 3.6)):
        dam += cake(f"damf{i}", S6, S7, cx, 0.2, s=1.45)
    scenes.append({
        "id": "cake_dam", "location": "crossroads",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [
            lambda a, b: W(a, b, dist=26, h=9.6, ty=4.4, fov=58),
            lambda a, b: W(a, b, dist=23.5, h=8.8, ty=4.3, fov=57),
        ]),
        "fx": dam + [
            # front edge of the slab ends at z=-5.5, touching the back row
            # (back row centre z=-3.2, tier depth 4.64 -> back face z=-5.52)
            flood_box("flood3", [(S6, [0, 2.8, -12.5]), (B["b9"] + 14, [0, 2.8, -7.6]),
                                 (S7, [0, 2.8, -7.6])], w=20, h=5.7, d=4.2, opacity=0.85),
            {"id": "rain3", "shape": "rain", "scale": 1.3, "color": "#93C5FD",
             "keyframes": [{"frame": S6, "position": [-4, 8, -4]},
                           {"frame": S7, "position": [-4, 8, -4]}]},
        ],
        "characters": {
            "baker": [kf(S6, [3.55, 0, 5.4], -0.5, "point", "smile"),
                      kf(B["b9"] + 16, [3.55, 0, 5.4], -0.3, "celebrate", "laugh",
                         bubble="It stopped!"),
                      kf(S7, [3.55, 0, 5.4], -0.3, "celebrate", "laugh")],
            "woman": [kf(S6, [-3.55, 0, 5.4], 0.5, "idle", "shocked"),
                      kf(B["b9"] + 16, [-3.55, 0, 5.4], 0.3, "celebrate", "laugh"),
                      kf(S7, [-3.55, 0, 5.4], 0.3, "celebrate", "laugh")],
        },
    })

    # 7. LOOP - bedroom mirror of the hook: SAME adult baker, same camera for
    #    the final shot, airborne fries arrive back at their frame-0 heights
    #    over the same static pile, same point/smile/bubble at END.
    scenes.append({
        "id": "loop", "location": "bedroom", "variant": "blue",
        "startFrame": S7, "endFrame": END,
        "cameraShots": [W(S7, END - 75, dist=17, cx=0.4, h=6.2, ty=3.6, fov=55),
                        HOOK_CAM(END - 75, END)],
        "fx": fries_pile("loopfry", S7, END) + fries_air("loopfry", lambda i, x, y, z: [
            {"frame": S7, "position": [x, 12.5, z]},
            {"frame": END - 62 + i * 4, "position": [x, 12.5, z]},
            {"frame": END, "position": [x, y, z]}]),
        "characters": {
            "baker": [kf(S7, BAKER_P, 0.35, "idle", "deadpan", bubble="No veggies."),
                      kf(END - 30, BAKER_P, 0.5, "point", "smile",
                         bubble="Ten years of fries!"),
                      kf(END, BAKER_P, 0.5, "point", "smile",
                         bubble="Ten years of fries!")],
        },
    })

    return scenes
