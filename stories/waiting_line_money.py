"""A SPORTS CAR COSTS 412 HOURS IN THIS ECONOMY - One Strange Rule batch.

Fix round 1 staging: hook is a wide static profile shot - low red sports
car (sleek body, glass cabin, spoiler, four attached wheels with hubs)
whole in frame left, a diagonal queue of three townsfolk beside it, front
of queue pointing with the "412 HOURS" bubble. All cameras pulled back
(z ~25-29, fov 54) so whole bodies and signs stay in frame, no cropped
foreground backs. Launch raises a big seven-segment "00:00" board.
Crash is staged at a school_exterior relabelled "ZeroWait HQ" (office
building/sign), founder whole in the foreground, queue behind him, and
the two bubbles are staggered in time so they never overlap. Loop scene
repeats the hook composition exactly (same static camera, positions,
car, bubble) so the final frame matches frame 0.

Build: python scripts/make_short.py stories/waiting_line_money.py --skip-tts --stills
"""
import math

from shorts.scene import HALF, OFF, cover as _cover, face, hold, kf, shot  # noqa: F401


def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=2.0)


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
           "top": {"style": "blouse", "color": "rose"}, "scale": 0.85},
    "q2": {"extends": "dad", "hair": {"style": "buzz", "color": "black"},
           "top": {"style": "polo", "color": "olive"}, "scale": 0.85},
    "q3": {"extends": "teen_girl", "hair": {"style": "pigtails", "color": "blue"},
           "top": {"style": "hoodie", "color": "cyan", "secondary": "white"}, "scale": 0.85},
    "q4": {"extends": "grandpa", "hair": {"style": "grandpa", "color": "white"},
           "top": {"style": "sweater", "color": "brown"}, "scale": 0.85},
}


def cam(a, b, cx=0, dist=21.5, ty=3.5):
    """Pulled-back wide shot (z=dist; farther hits the buildings across
    the street): whole bodies, signs whole, captions clear."""
    return shot(a, b, [cx, 6.4, dist], [cx, 6.1, dist - 0.8],
                [cx, ty, 0], [cx, ty, 0], 60)


def school_cam(a, b, cx=0, dist=30, ty=4.2):
    """Schoolyard is open, so the camera can sit much farther back."""
    return shot(a, b, [cx, 6.4, dist], [cx, 6.1, dist - 1.2],
                [cx, ty, 0], [cx, ty, 0], 54)


def static_cam(a, b, cx=0, dist=19, ty=3.5):
    """Fully static camera so hook frame 0 and loop final frame match."""
    return shot(a, b, [cx, 6.4, dist], [cx, 6.4, dist],
                [cx, ty, 0], [cx, ty, 0], 60)


def box(fid, a, b, pos, size, color, rot=None, emissive=None, ei=0.6, rough=0.5):
    d = {"id": fid, "shape": "box", "size": size, "color": color, "roughness": rough,
         "keyframes": [{"frame": a, "position": list(pos)},
                       {"frame": b, "position": list(pos)}]}
    if rot:
        d["rotation"] = rot
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = ei
    return d


def sports_car(prefix, start, end, x, z):
    """Low sleek sports car in side profile, nose to +X, whole in frame."""
    red, dark, glass = "#DC2626", "#7F1D1D", "#1E3A5F"
    fx = [
        box(prefix + "skirt", start, end, [x, 0.46, z], [6.1, 0.36, 2.45], "#450A0A", rough=0.4),
        box(prefix + "body", start, end, [x, 0.94, z], [5.8, 0.82, 2.3], red, rough=0.22),
        # sloped nose wedge + hood stripe
        box(prefix + "nose", start, end, [x + 3.15, 0.76, z], [2.0, 0.46, 2.12],
            "#B91C1C", rot=[0, 0, -0.17], rough=0.22),
        box(prefix + "stripe", start, end, [x + 1.55, 1.39, z], [3.4, 0.1, 0.55],
            "#FFFFFF", rough=0.3),
        box(prefix + "sidestripe", start, end, [x - 0.2, 0.98, z + 1.19],
            [4.7, 0.2, 0.08], "#FFFFFF", rough=0.3),
        # glass cabin with sloped windshield / rear window and red roof
        box(prefix + "cabin", start, end, [x - 0.35, 1.68, z], [2.5, 0.74, 1.95],
            glass, rough=0.12),
        box(prefix + "windshield", start, end, [x + 1.0, 1.62, z], [1.35, 0.12, 1.85],
            "#7DD3FC", rot=[0, 0, -0.52], rough=0.1),
        box(prefix + "rearwindow", start, end, [x - 1.72, 1.62, z], [1.25, 0.12, 1.85],
            "#7DD3FC", rot=[0, 0, 0.52], rough=0.1),
        box(prefix + "roof", start, end, [x - 0.35, 2.12, z], [1.75, 0.16, 1.9],
            red, rough=0.22),
        # rear spoiler on two struts
        box(prefix + "spoiler", start, end, [x - 3.25, 2.08, z], [0.78, 0.16, 2.72],
            "#111827", rough=0.3),
        box(prefix + "strut0", start, end, [x - 3.25, 1.62, z + 0.88],
            [0.18, 0.8, 0.18], "#111827"),
        box(prefix + "strut1", start, end, [x - 3.25, 1.62, z - 0.88],
            [0.18, 0.8, 0.18], "#111827"),
        # lights, mirror, exhaust, door shut-line
        box(prefix + "head0", start, end, [x + 3.92, 0.86, z + 0.68],
            [0.2, 0.3, 0.62], "#FEF9C3", emissive="#FDE68A", ei=0.9),
        box(prefix + "head1", start, end, [x + 3.92, 0.86, z - 0.68],
            [0.2, 0.3, 0.62], "#FEF9C3", emissive="#FDE68A", ei=0.9),
        box(prefix + "tail0", start, end, [x - 2.98, 1.08, z + 0.72],
            [0.16, 0.26, 0.66], "#EF4444", emissive="#DC2626", ei=0.8),
        box(prefix + "mirror", start, end, [x + 0.95, 1.78, z + 1.12],
            [0.42, 0.26, 0.14], dark),
        box(prefix + "doorline", start, end, [x + 0.35, 0.95, z + 1.19],
            [0.09, 0.78, 0.08], dark),
        box(prefix + "exhaust", start, end, [x - 3.15, 0.42, z + 0.72],
            [0.34, 0.22, 0.34], "#D1D5DB", rough=0.25),
    ]
    # four wheels tucked under the body, silver hubs on the camera side
    for i, (dx, dz) in enumerate([(1.95, 1.02), (1.95, -1.02), (-1.95, 1.02), (-1.95, -1.02)]):
        fx.append({"id": f"{prefix}wheel{i}", "shape": "sphere", "radius": 0.62,
                   "color": "#111827", "roughness": 0.65,
                   "keyframes": [{"frame": start, "position": [x + dx, 0.62, z + dz]},
                                 {"frame": end, "position": [x + dx, 0.62, z + dz]}]})
        if dz > 0:
            fx.append(box(f"{prefix}hub{i}", start, end, [x + dx, 0.62, z + 1.56],
                          [0.54, 0.54, 0.14], "#E5E7EB", rough=0.25))
            fx.append({"id": f"{prefix}hubcap{i}", "shape": "sphere", "radius": 0.15,
                       "color": "#374151", "roughness": 0.4,
                       "keyframes": [{"frame": start, "position": [x + dx, 0.62, z + 1.66]},
                                     {"frame": end, "position": [x + dx, 0.62, z + 1.66]}]})
    return fx


def queue_lane(prefix, start, end, p1, p2):
    """Yellow floor strip marking the queue line from p1 to p2."""
    cx, cz = (p1[0] + p2[0]) / 2, (p1[2] + p2[2]) / 2
    length = math.hypot(p2[0] - p1[0], p2[2] - p1[2]) + 1.6
    ang = math.atan2(p2[0] - p1[0], p2[2] - p1[2])
    return [box(prefix + "lane", start, end, [cx, 0.07, cz], [0.4, 0.12, length],
                "#FACC15", rot=[0, ang, 0], emissive="#A16207", ei=0.35)]


def gold_stack(prefix, start, end, x, z):
    fx = []
    for i, (dx, dy) in enumerate([(0, 0.35), (1.15, 0.35), (0.55, 1.05), (0.55, 1.72)]):
        fx.append(box(f"{prefix}{i}", start, end, [x + dx, dy, z], [1.05, 0.62, 0.72],
                      "#FBBF24", emissive="#92400E", ei=0.3, rough=0.3))
    return fx


def zero_board(prefix, keys, cx, z):
    """Big dark board with seven-segment 00:00 digits; keys=[(frame, board_cy)]."""
    def moving(fid, dx, dy, dz, size, color, emissive=None):
        d = {"id": fid, "shape": "box", "size": size, "color": color, "roughness": 0.45,
             "keyframes": [{"frame": f, "position": [cx + dx, cy + dy, z + dz]}
                           for f, cy in keys]}
        if emissive:
            d["emissive"] = emissive
            d["emissiveIntensity"] = 0.85
        return d

    fx = [moving(prefix + "board", 0, 0, 0, [5.1, 2.15, 0.24], "#111827"),
          moving(prefix + "post0", -2.0, -2.7, -0.1, [0.3, 4.8, 0.3], "#374151"),
          moving(prefix + "post1", 2.0, -2.7, -0.1, [0.3, 4.8, 0.3], "#374151")]
    # digit segments for "0": top, bottom, upper/lower left+right
    segs = [(0, 0.62, [0.72, 0.17, 0.1]), (0, -0.62, [0.72, 0.17, 0.1]),
            (-0.36, 0.32, [0.17, 0.55, 0.1]), (0.36, 0.32, [0.17, 0.55, 0.1]),
            (-0.36, -0.32, [0.17, 0.55, 0.1]), (0.36, -0.32, [0.17, 0.55, 0.1])]
    for di, dx in enumerate([-1.82, -0.88, 0.88, 1.82]):
        for si, (sx, sy, size) in enumerate(segs):
            fx.append(moving(f"{prefix}d{di}s{si}", dx + sx, sy, 0.2, size,
                             "#FFFFFF", emissive="#FDE68A"))
    for ci, cy in enumerate([0.34, -0.34]):
        fx.append(moving(f"{prefix}colon{ci}", 0, cy, 0.2, [0.2, 0.2, 0.1],
                         "#FFFFFF", emissive="#FDE68A"))
    return fx


def brick_wall(prefix, start, end, cx, z):
    """Freestanding brick wall segment facing the camera: red-brown courses
    with pale mortar lines and staggered vertical joints, stone cap."""
    fx = [box(prefix + "wall", start, end, [cx, 4.6, z], [3.6, 9.2, 0.7],
              "#9A3412", rough=0.95),
          box(prefix + "cap", start, end, [cx, 9.45, z], [4.0, 0.5, 1.0],
              "#D6D3D1", rough=0.8),
          box(prefix + "base", start, end, [cx, 0.35, z + 0.1], [3.9, 0.7, 0.9],
              "#78716C", rough=0.9)]
    for row in range(9):
        y = 1.15 + row * 0.95
        fx.append(box(f"{prefix}mortar{row}", start, end, [cx, y, z + 0.37],
                      [3.6, 0.13, 0.06], "#E7E5E4", rough=0.9))
        offset = 0.45 if row % 2 else -0.45
        for j, dx in enumerate((-1.2, 0.0, 1.2)):
            fx.append(box(f"{prefix}joint{row}_{j}", start, end,
                          [cx + dx + offset, y + 0.47, z + 0.37],
                          [0.13, 0.82, 0.06], "#E7E5E4", rough=0.9))
    return fx


# Hook / loop composition (identical in both scenes): a single-file line in
# profile facing a brick wall at the right, sports car beside the line.
HOOK_Q = [[2.3, 0, -1.5], [-0.7, 0, 0.9], [-3.8, 0, 3.4]]
WALL_X, WALL_Z = 5.1, -1.6
CAR_X, CAR_Z = -1.0, -3.3


def hook_scene(sid, start, end, prefix):
    street_set = [
        box(prefix + "sky", start, end, [0, 10, -8.5], [36, 22, 0.5], "#7DD3FC", rough=1.0),
        box(prefix + "hills", start, end, [-6, 2.2, -8.0], [16, 4.4, 0.5], "#86EFAC", rough=1.0),
        box(prefix + "hills2", start, end, [7, 1.7, -8.0], [15, 3.4, 0.5], "#4ADE80", rough=1.0),
        box(prefix + "pavement", start, end, [0, -0.05, 0.5], [30, 0.1, 17], "#D1D5DB", rough=0.95),
        box(prefix + "road", start, end, [0, 0.02, 7.6], [30, 0.12, 5.5], "#374151", rough=0.95),
        box(prefix + "curb", start, end, [0, 0.1, 4.95], [30, 0.22, 0.5], "#F8FAFC", rough=0.9),
    ]
    street_set.append({"id": prefix + "sun", "shape": "sphere", "radius": 1.5,
                       "color": "#FDE68A", "emissive": "#F59E0B", "emissiveIntensity": 0.8,
                       "keyframes": [{"frame": start, "position": [-6.2, 11.5, -7.9]},
                                     {"frame": end, "position": [-6.2, 11.5, -7.9]}]})
    for i, dx in enumerate((-6.5, -2.2, 2.2, 6.5)):
        street_set.append(box(f"{prefix}dash{i}", start, end, [dx, 0.1, 7.6],
                              [2.2, 0.06, 0.42], "#F8FAFC", rough=0.9))
    return {
        "id": sid, "location": "studio", "variant": "blue",
        "startFrame": start, "endFrame": end,
        "cameraShots": cover(start, end, [
            lambda a, b: static_cam(a, b, cx=0.2, dist=22.5, ty=3.6)]),
        "fx": street_set + sports_car(prefix + "car", start, end, CAR_X, CAR_Z)
              + brick_wall(prefix, start, end, WALL_X, WALL_Z),
        "characters": {
            "q1": [kf(start, HOOK_Q[0], HALF, "point", "shocked", bubble="412 HOURS"),
                   kf(end, HOOK_Q[0], HALF, "point", "shocked", bubble="412 HOURS")],
            "q2": hold(start, end, HOOK_Q[1], 1.25, "idle", "deadpan"),
            "q3": hold(start, end, HOOK_Q[2], 1.25, "idle", "deadpan"),
        },
    }


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b2"] - 1    # currency rule + founder (street)
    S3 = B["b4"] - 1    # line-stander billionaire (shop queue)
    S4 = B["b5"] - 1    # DMV luxury bank (school_exterior as DMV)
    S5 = B["b6"] - 1    # slowest grocery lane fight (shop)
    S6 = B["b8"] - 1    # app launch, lines vanish (street)
    S7 = B["b10"] - 1   # crash: queue outside founder office (ZeroWait HQ)
    S8 = B["b12"] - 1   # loop hook mirror

    scenes = [hook_scene("hook", 0, S2, "")]

    # 2. STAKES - street: founder whole left, queue behind right, phone in hand
    scenes.append({
        "id": "founder", "location": "street",
        "startFrame": S2, "endFrame": S3,
        "cameraShots": cover(S2, S3, [lambda a, b: cam(a, b, cx=0.2, dist=21.5, ty=3.5)]),
        "fx": [{"id": "phone", "shape": "blank-phone", "scale": 0.34, "color": "#111827",
                "keyframes": [{"frame": S2, "position": [-1.5, 3.1, 3.4]},
                              {"frame": S3, "position": [-1.5, 3.1, 3.4]}]}],
        "characters": {
            "founder": [kf(S2, [-3.2, 0, 2.2], 0.35, "point", "smile", bubble="ZeroWait app!"),
                        kf(B["b3"], [-3.2, 0, 2.2], 0.35, "celebrate", "smile"),
                        kf(S3, [-3.2, 0, 2.2], 0.35, "celebrate", "smile")],
            "q1": hold(S2, S3, [1.4, 0, 1.2], face([1.4, 0, 1.2], [-3.2, 0, 2.2]), "idle", "deadpan"),
            "q2": hold(S2, S3, [3.4, 0, -2.6], face([3.4, 0, -2.6], [-3.2, 0, 2.2]), "idle", "deadpan"),
        },
    })

    # 3. BILLIONAIRE - shop: suit + gold stacks, queue behind him
    scenes.append({
        "id": "billionaire", "location": "shop",
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [lambda a, b: cam(a, b, cx=0.2, dist=21.5, ty=3.5)]),
        "fx": gold_stack("gold", S3, S4, -0.9, -2.2) + gold_stack("goldb", S3, S4, 0.9, -2.8),
        "characters": {
            "rich": [kf(S3, [-2.5, 0, 1.8], 0.3, "celebrate", "cool", bubble="10,000 hours rich."),
                     kf(S4, [-2.5, 0, 1.8], 0.3, "celebrate", "cool")],
            "q1": hold(S3, S4, [1.9, 0, 0.8], face([1.6, 0, 0.8], [-2.5, 0, 1.8]), "idle", "deadpan"),
            "q2": hold(S3, S4, [4.2, 0, -2.4], face([4.2, 0, -2.4], [-2.5, 0, 1.8]), "idle", "deadpan"),
        },
    })

    # 4. DMV BANK - school exterior relabelled DMV, gold statues, red carpet
    statues = [{"id": f"statue{i}", "shape": "facet", "radius": 1.25, "detail": 0,
                "color": "#F59E0B", "roughness": 0.3,
                "emissive": "#92400E", "emissiveIntensity": 0.35,
                "keyframes": [{"frame": S4, "position": [sx, 1.5, -2.6]},
                              {"frame": S5, "position": [sx, 1.5, -2.6]}]}
               for i, sx in enumerate([-5.4, 5.4])]
    scenes.append({
        "id": "dmv", "location": "school_exterior", "schoolName": "DMV",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [lambda a, b: school_cam(a, b, cx=0, dist=30, ty=4.3)]),
        "fx": statues + [box("carpet", S4, S5, [0, 0.07, 1.2], [8.6, 0.14, 3.4], "#991B1B", rough=0.9)],
        "characters": {
            "q1": hold(S4, S5, [-4.0, 0, 1.4], 0.15, "wave", "smile"),
            "q2": [kf(S4, [0, 0, 0.6], 0, "celebrate", "smile", bubble="Luxury waiting."),
                   kf(S5, [0, 0, 0.6], 0, "celebrate", "smile")],
            "q3": hold(S4, S5, [4.0, 0, 1.4], -0.15, "wave", "smile"),
        },
    })

    # 5. SLOWEST LANE - shop: queue diagonal left, shoppers sprint to join its end
    scenes.append({
        "id": "slow_lane", "location": "shop",
        "startFrame": S5, "endFrame": S6,
        "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, cx=0.2, dist=21.5, ty=3.4)]),
        "fx": [],
        "characters": {
            "q1": hold(S5, S6, [-4.3, 0, -1.6], -HALF, "idle", "smile"),
            "q2": hold(S5, S6, [-2.1, 0, 1.8], -HALF, "idle", "smile"),
            "q3": [kf(S5, [4.7, 0, 3.0], -HALF, "sprint", "panic", bubble="Slowest lane!"),
                   kf(B["b6"] + 40, [2.2, 0, 3.8], -HALF, "sprint", "panic"),
                   kf(S6, [1.1, 0, 4.3], -HALF, "idle", "laugh")],
            "q4": [kf(S5, [4.9, 0, -2.6], -HALF + 0.3, "sprint", "shocked"),
                   kf(S6, [3.2, 0, -0.8], -HALF, "idle", "shocked")],
        },
    })

    # 6. LAUNCH - street: founder taps, 00:00 board rises, queue walks off right
    scenes.append({
        "id": "launch", "location": "street",
        "startFrame": S6, "endFrame": S7,
        "cameraShots": cover(S6, S7, [lambda a, b: cam(a, b, cx=0.2, dist=21.5, ty=3.7)]),
        "fx": zero_board("zero", [(S6, -2.2), (B["b9"] - 8, -2.2),
                                  (B["b9"] + 16, 5.6), (S7, 5.6)], cx=0.6, z=-3.8)
              + [{"id": "phone2", "shape": "blank-phone", "scale": 0.34, "color": "#111827",
                  "keyframes": [{"frame": S6, "position": [-1.5, 3.1, 3.6]},
                                {"frame": S7, "position": [-1.5, 3.1, 3.6]}]}],
        "characters": {
            "founder": [kf(S6, [-3.2, 0, 2.4], 0.35, "point", "smile", bubble="LAUNCH!"),
                        kf(B["b9"] + 16, [-3.2, 0, 2.4], 0.2, "celebrate", "shocked",
                           bubble="00:00", bubble_anchor=[0.6, 7.3, -3.8]),
                        kf(S7, [-3.2, 0, 2.4], 0.2, "idle", "shocked")],
            "q1": [kf(S6, [1.8, 0, 2.8], HALF, "idle", "smile"),
                   kf(B["b9"] + 8, [1.8, 0, 2.8], HALF, "walk", "smile"),
                   kf(S7, [4.6, 0, 2.4], HALF, "walk", "smile")],
            "q2": [kf(S6, [2.2, 0, -2.6], HALF, "idle", "smile"),
                   kf(B["b9"] + 14, [2.2, 0, -2.6], HALF, "walk", "smile"),
                   kf(S7, [5.2, 0, -3.0], HALF, "walk", "smile")],
        },
    })

    # 7. CRASH - office: founder at the HQ door (left) facing a single-file
    # queue in side profile; desperation bubbles staggered in time.
    founder_p = [-4.6, 0, -0.8]
    door_fx = [
        box("hqdoorframe", S7, S8, [-5.5, 3.4, -2.2], [3.2, 6.8, 0.45], "#F59E0B", rough=0.5),
        box("hqdoor", S7, S8, [-5.5, 3.15, -1.95], [2.6, 6.3, 0.35], "#1E3A5F", rough=0.4),
        box("hqdoorwin", S7, S8, [-5.5, 4.9, -1.72], [1.7, 1.9, 0.15], "#7DD3FC", rough=0.2),
        box("hqstep", S7, S8, [-5.5, 0.22, -1.2], [3.6, 0.44, 1.6], "#9CA3AF", rough=0.85),
        box("hqknob", S7, S8, [-4.55, 3.0, -1.68], [0.28, 0.28, 0.2], "#FBBF24", rough=0.3),
    ]
    scenes.append({
        "id": "crash", "location": "school_exterior", "schoolName": "ZeroWait HQ",
        "startFrame": S7, "endFrame": S8,
        "cameraShots": cover(S7, S8, [lambda a, b: school_cam(a, b, cx=0.4, dist=31, ty=4.2)]),
        "fx": door_fx,
        "characters": {
            "founder": [kf(S7, founder_p, HALF, "idle", "panic", bubble="I broke money."),
                        kf(B["b11"] - 24, founder_p, HALF, "idle", "panic"),
                        kf(S8, founder_p, HALF, "idle", "panic")],
            "q1": [kf(S7, [-0.4, 0, -0.2], -HALF, "idle", "angry"),
                   kf(B["b11"] + 8, [-0.4, 0, -0.2], -HALF, "point", "angry",
                      bubble="Can't afford lunch!"),
                   kf(S8, [-0.4, 0, -0.2], -HALF, "point", "angry")],
            "q2": [kf(S7, [3.4, 0, 0.9], -HALF, "idle", "deadpan"),
                   kf(B["b11"] + 42, [3.4, 0, 0.9], -HALF, "point", "panic",
                      bubble="Please!"),
                   kf(S8, [3.4, 0, 0.9], -HALF, "idle", "deadpan")],
            "q3": hold(S7, S8, [6.6, 0, 3.4], -HALF, "idle", "deadpan"),
        },
    })

    # 8. LOOP - exact mirror of the hook composition
    scenes.append(hook_scene("loop", S8, END, "loop"))

    return scenes
