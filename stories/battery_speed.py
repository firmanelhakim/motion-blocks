"""HOW A THIEF WALKED RIGHT PAST SECURITY LASERS AT 1%
One Strange Rule batch A, script 4. Lead: WingedBoy thief.
Fix round 1: hook separated (crawl vs blur passes + speed lines), museum
tightened with a real laser grid + big diamond, grab shown, unplug gag
acted out in bed, marathon track staging, drain tapping 20->10->1,
sprint-out with speed lines, loop mirrors hook staging exactly."""
import math

from shorts.scene import HALF, OFF, cover as _cover, face, hold, kf, shot  # noqa: F401

def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=2.0)


TITLE = "HOW A THIEF WALKED RIGHT PAST SECURITY LASERS AT 1%"

BEATS = [
    {"id": "b1", "text": "He's crawling across the crosswalk while everyone blurs past him.", "pause": 0.08},
    {"id": "b2", "text": "In this town, your walking speed matches your phone battery.", "pause": 0.08},
    {"id": "b3", "text": "And one thief plans to rob the museum on a dying phone.", "pause": 0.08},
    {"id": "b4", "text": "Power banks trade like black-market steroids.", "pause": 0.08},
    {"id": "b5", "text": "Pickpockets unplug chargers to trap people in bed.", "pause": 0.08},
    {"id": "b6", "text": "Marathon runners get banned for using Low Power Mode.", "pause": 0.08},
    {"id": "b7", "text": "Museum guards stay charged at one hundred percent all shift.", "pause": 0.08},
    {"id": "b8", "text": "So nobody feared a thief moving at one percent.", "pause": 0.10},
    {"id": "b9", "text": "But he drained his battery on purpose, because motion sensors...", "pause": 0.08},
    {"id": "b10", "text": "only trigger on fast-moving targets.", "pause": 0.10},
    {"id": "b11", "text": "He crept through the lasers, grabbed the diamond,", "pause": 0.08},
    {"id": "b12", "text": "snapped on a power bank, and sprinted out.", "pause": 0.12},
    {"id": "b13", "text": "Because when speed matches battery, forgetting to charge means...", "pause": 0.30},
]

MUSIC = {"file": "music/light-speed.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b9", "b10.end")]}
SFX = [("b1", "whoosh"), ("b4", "pop", {"f": 500}), ("b6", "bell_low"),
       ("b9+0.4", "riser", {"dur": 1.6}), ("b11", "sparkle"), ("b12", "whoosh"),
       ("b13+0.5", "twist")]

CAST = {
    "thief": {"kit": "wingedboy"},
    "runner": {"extends": "cool_kid", "hair": {"style": "spikyAnime", "color": "red"},
               "top": {"style": "tank", "color": "lime", "secondary": "white"}},
    "dealer": {"extends": "bully", "hair": {"style": "buzz", "color": "black"},
               "top": {"style": "hoodie", "color": "charcoal", "secondary": "red"},
               "accessories": ["sunglasses"]},
    "sleeper": {"extends": "kid_girl", "hair": {"style": "pigtails", "color": "brown"},
                "top": {"style": "pullover", "color": "lavender", "secondary": "white"}},
    "guard": {"extends": "dad", "hair": {"style": "buzz", "color": "gray"},
              "top": {"style": "uniform", "color": "navy", "secondary": "yellow"}},
    "official": {"extends": "teacher_woman", "hair": {"style": "bun", "color": "black"},
                 "top": {"style": "suit", "color": "royal", "secondary": "white"},
                 "accessories": ["glasses"]},
}


def box(fid, a, b, pos, size, color, pos2=None, opacity=None, emissive=None,
        rotation=None, kfs=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": kfs or [{"frame": a, "position": pos},
                              {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 1.0
    if rotation:
        d["rotation"] = rotation
    return d


def laser_grid(a, b, cx=1.3, z=-0.4):
    """Security grid around the diamond: 4 horizontal + 5 vertical red beams
    between two dark emitter posts. Thief crosses it on screen."""
    out = []
    for i, y in enumerate([1.2, 2.7, 4.2, 5.7]):
        out.append(box(f"laser-h{i}", a, b, [cx, y, z], [5.6, 0.13, 0.13],
                       "#EF4444", emissive="#DC2626"))
    for i, dx in enumerate([-2.5, -1.25, 0, 1.25, 2.5]):
        out.append(box(f"laser-v{i}", a, b, [cx + dx, 3.45, z], [0.13, 5.9, 0.13],
                       "#EF4444", emissive="#DC2626"))
    for i, dx in enumerate([-2.95, 2.95]):
        out.append(box(f"laser-post{i}", a, b, [cx + dx, 3.3, z], [0.42, 6.6, 0.42],
                       "#1F2937"))
        out.append(box(f"laser-eye{i}", a, b, [cx + dx, 6.75, z], [0.55, 0.35, 0.55],
                       "#EF4444", emissive="#DC2626"))
    return out


def diamond(a, b, pos, pos2=None, kfs=None, radius=1.55):
    return {"id": "diamond", "shape": "facet", "radius": radius, "detail": 0,
            "color": "#A5F3FC", "emissive": "#22D3EE", "emissiveIntensity": 0.7,
            "keyframes": kfs or [{"frame": a, "position": pos},
                                 {"frame": b, "position": pos2 or pos}]}


def museum_set(a, b):
    return laser_grid(a, b) + [
        diamond(a, b, [1.3, 4.7, -1.2]),
        box("pedestal", a, b, [1.3, 1.5, -1.2], [2.4, 3.0, 2.4], "#374151"),
        box("pedestal-top", a, b, [1.3, 3.1, -1.2], [2.9, 0.35, 2.9], "#4B5563"),
        box("spot-glow", a, b, [1.3, 6.6, -1.2], [1.4, 0.3, 1.4], "#FEF9C3",
            emissive="#FDE047"),
    ]


def speed_lines(frames_x, z, ys=(2.3, 3.7, 5.1), color="#F8FAFC"):
    """White streaks trailing a sprinter. frames_x: [(frame, actor_x), ...]"""
    out = []
    for i, y in enumerate(ys):
        out.append(box(f"speed{i}", frames_x[0][0], frames_x[-1][0],
                       [frames_x[0][1] - 2.0, y, z], [2.8, 0.18, 0.18], color,
                       emissive="#E0F2FE",
                       kfs=[{"frame": f, "position": [x - 2.0, y, z]}
                            for f, x in frames_x]))
    return out


def cam(a, b, cx=0, dist=15, ty=3.6):
    return shot(a, b, [cx, 6.4, dist + 9], [cx, 6.1, dist + 7.5], [cx, ty, 0], [cx, ty, 0], 54)


def hook_scene(sid, start, end):
    """Crawl-vs-blur hook, reused verbatim for the loop. Thief left-of-centre
    barely moving (hunched walk), runner already past him at frame 0 and
    blurring across again and again on the far lane (dz 4.6 keeps spacing)."""
    dur = end - start
    # runner blur-passes on a 31-frame cycle: already past the thief at
    # frame 0, exits right, re-enters left, repeat. Cycle matches the
    # preview-still spacing so stills catch him separated from the thief.
    passes = [(start, 1.6)]
    t = start
    while t < end:
        passes.append((t + 12, 8.6))
        passes.append((t + 13, -8.6))
        t += 31
    passes = [(f, x) for f, x in passes if f < end]
    last_f, last_x = passes[-1]
    end_x = last_x + 0.573 * (end - last_f)
    passes.append((end, round(min(end_x, 8.6), 2)))
    runner_kfs = []
    for i, (f, x) in enumerate(passes):
        runner_kfs.append(kf(f, [x, 0, -3.2], HALF, "sprint", "cool",
                             bubble="98%"))
    return {
        "id": sid, "location": "crossroads", "startFrame": start, "endFrame": end,
        "cameraShots": cover(start, end, [lambda a, b: cam(a, b, 0.3, 15)]),
        "characters": {
            "thief": [kf(start, [-2.7, 0, 1.4], 0.85, "walk", "panic",
                         bubble="3%"),
                      kf(end, [-2.3, 0, 1.4], 0.85, "walk", "panic")],
            "runner": runner_kfs,
        },
        "fx": speed_lines(passes, z=-3.2),
    }


def scenes(T):
    B, END = T.B, T.END
    S2, S3, S4 = B["b3"] - 1, B["b4"] - 1, B["b5"] - 1
    S5, S6, S7 = B["b6"] - 1, B["b7"] - 1, B["b9"] - 1
    S8, S9, S10 = B["b11"] - 1, B["b12"] - 1, B["b13"] - 1
    return [
        hook_scene("hook", 0, S2),
        {   # museum: big diamond behind a laser grid, thief sizing it up
            "id": "museum", "location": "studio", "startFrame": S2, "endFrame": S3,
            "cameraShots": cover(S2, S3, [lambda a, b: cam(a, b, 0.2, 16, 3.8)]),
            "characters": {
                "thief": [kf(S2, [-4.2, 0, 0.8], 0.6, "point", "cool", bubble="1%"),
                          kf(S3, [-4.2, 0, 0.8], 0.6, "point", "cool")],
                "guard": hold(S2, S3, [4.8, 0, 0.8], -0.5, "idle", "cool"),
            },
            "fx": museum_set(S2, S3),
        },
        {   # power bank deal
            "id": "deal", "location": "crossroads", "startFrame": S3, "endFrame": S4,
            "cameraShots": cover(S3, S4, [lambda a, b: cam(a, b, 0.2, 16)]),
            "characters": {
                "dealer": [kf(S3, [-3.2, 0, 0.6], 0.5, "point", "cool", bubble="Power bank?"),
                           kf(S4, [-3.2, 0, 0.6], 0.5, "celebrate", "laugh")],
                "runner": hold(S3, S4, [2.9, 0, 0.6], -0.5, "jump", "shocked"),
            },
            "fx": [box("powerbank", S3, S4, [-0.2, 3.7, 0.6], [2.2, 1.15, 0.7], "#14532D",
                       emissive="#22C55E"),
                   box("powerbank-light", S3, S4, [-0.2, 4.45, 0.6], [1.6, 0.22, 0.5],
                       "#BBF7D0", emissive="#4ADE80")],
        },
        {   # unplug: sleeper sitting up in bed, phone charging on the
            # bedside table; dealer creeps in and yanks the plug out,
            # screen dies, bubble drops 98% -> 2%
            "id": "unplug", "location": "bedroom", "variant": "blue",
            "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, -2.6, 14, 3.5)]),
            "characters": {
                "sleeper": [kf(S4, [-7, 2.15, -5.3], 0, "sit", "sleeping",
                               bubble="98% +", bubble_anchor=[-6.1, 7.9, -5.0]),
                            kf(S4 + 46, [-7, 2.15, -5.3], 0, "sit", "panic",
                               bubble="2%", bubble_anchor=[-6.1, 7.2, -5.0]),
                            kf(S5, [-7, 2.15, -5.3], 0, "sit", "panic",
                               bubble="2%", bubble_anchor=[-6.1, 7.2, -5.0])],
                "dealer": [kf(S4, [1.9, 0, 0.6], -0.6, "walk", "cool"),
                           kf(S4 + 38, [-2.2, 0, -0.6], -0.7, "point", "cool"),
                           kf(S5, [-1.8, 0, 0.0], -0.5, "celebrate", "laugh")],
            },
            "fx": [
                box("bedside-table", S4, S5, [-4.4, 1.15, 0.3], [1.7, 2.3, 1.7],
                    "#92400E"),
                # phone charging on the table, bright screen
                box("phone", S4, S5, [-4.4, 3.05, 0.3], [0.85, 1.45, 0.22], "#111827",
                    kfs=[{"frame": S4, "position": [-4.4, 3.05, 0.3]},
                         {"frame": S4 + 42, "position": [-4.4, 3.05, 0.3]},
                         {"frame": S4 + 56, "position": [-4.0, 2.85, 0.55]},
                         {"frame": S5, "position": [-4.0, 2.85, 0.55]}]),
                box("phone-screen", S4, S5, [-4.4, 3.05, 0.48], [0.67, 1.22, 0.06],
                    "#A5F3FC", emissive="#22D3EE",
                    kfs=[{"frame": S4, "position": [-4.4, 3.05, 0.48]},
                         {"frame": S4 + 42, "position": [-4.4, 3.05, 0.48]},
                         {"frame": S4 + 50, "position": [-4.15, 2.35, 0.5]},
                         {"frame": S5, "position": [-4.15, 1.7, 0.5]}]),
                # plug in the phone + cable to the wall; plug yanked to hand
                box("socket", S4, S5, [-4.6, 2.6, -7.8], [0.75, 0.75, 0.18], "#F8FAFC"),
                box("plug", S4, S5, [-4.4, 2.2, 0.3], [0.4, 0.4, 0.4], "#111827",
                    kfs=[{"frame": S4, "position": [-4.4, 2.2, 0.3]},
                         {"frame": S4 + 42, "position": [-4.4, 2.2, 0.3]},
                         {"frame": S4 + 56, "position": [-1.35, 3.9, -0.6]},
                         {"frame": S5, "position": [-1.0, 4.2, 0.0]}]),
                box("cable", S4, S5, [-4.5, 2.35, -3.7], [0.13, 0.13, 7.8], "#111827",
                    kfs=[{"frame": S4, "position": [-4.35, 2.35, -5.4]},
                         {"frame": S4 + 42, "position": [-4.5, 2.35, -3.7]},
                         {"frame": S4 + 56, "position": [-2.8, 3.1, -2.6]},
                         {"frame": S5, "position": [-2.5, 3.3, -2.0]}]),
            ],
        },
        {   # marathon ban on a track: runner sprints in, official bans him
            "id": "marathon", "location": "playground", "startFrame": S5, "endFrame": S6,
            "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, 0, 20, 3.6)]),
            "characters": {
                "runner": [kf(S5, [-4.7, 0, 0.6], HALF, "sprint", "cool", bubble="Low Power!"),
                           kf(S5 + 42, [-0.7, 0, 0.6], HALF, "idle", "shocked"),
                           kf(S6, [-0.7, 0, 0.6], 0.4, "idle", "shocked")],
                "official": [kf(S5, [4.5, 0, 0.6], -0.5, "point", "angry"),
                             kf(S5 + 42, [4.5, 0, 0.6], -0.5, "point", "angry",
                                bubble="BANNED!"),
                             kf(S6, [4.5, 0, 0.6], -0.5, "point", "angry",
                                bubble="BANNED!")],
            },
            "fx": [box("track", S5, S6, [0, 0.04, 0.6], [17, 0.08, 6.6], "#C2410C"),
                   box("lane1", S5, S6, [0, 0.1, -1.5], [17, 0.06, 0.2], "#F8FAFC"),
                   box("lane2", S5, S6, [0, 0.1, 0.6], [17, 0.06, 0.2], "#F8FAFC"),
                   box("lane3", S5, S6, [0, 0.1, 2.7], [17, 0.06, 0.2], "#F8FAFC"),
                   box("start-line", S5, S6, [-4.7, 0.11, 0.6], [0.5, 0.07, 6.6], "#F8FAFC"),
                   box("finish-line", S5, S6, [-0.1, 0.11, 0.6], [0.5, 0.07, 6.6], "#111827"),
                   {"id": "cone1", "shape": "facet", "radius": 0.5, "detail": 0,
                    "color": "#F97316",
                    "keyframes": [{"frame": S5, "position": [-2.2, 0.5, 3.4]},
                                  {"frame": S6, "position": [-2.2, 0.5, 3.4]}]},
                   {"id": "cone2", "shape": "facet", "radius": 0.5, "detail": 0,
                    "color": "#F97316",
                    "keyframes": [{"frame": S5, "position": [1.6, 0.5, -2.4]},
                                  {"frame": S6, "position": [1.6, 0.5, -2.4]}]}],
        },
        {   # guards 100%, nobody fears 1% (same tight museum set)
            "id": "guards", "location": "studio", "startFrame": S6, "endFrame": S7,
            "cameraShots": cover(S6, S7, [lambda a, b: cam(a, b, 0.2, 16, 3.8)]),
            "characters": {
                "guard": [kf(S6, [-4.2, 0, 0.8], 0.4, "celebrate", "cool", bubble="100%"),
                          kf(S7, [-4.2, 0, 0.8], 0.4, "celebrate", "cool")],
                "thief": [kf(S6, [4.5, 0, 0.8], -0.4, "walk", "deadpan", bubble="1%"),
                          kf(S7, [4.1, 0, 0.8], -0.4, "walk", "deadpan")],
            },
            "fx": museum_set(S6, S7),
        },
        {   # drain on purpose: tapping the phone, bubble steps 20 -> 10 -> 1
            "id": "drain", "location": "crossroads", "startFrame": S7, "endFrame": S8,
            "cameraShots": cover(S7, S8, [lambda a, b: cam(a, b, 0.2, 15)]),
            "characters": {
                "thief": [kf(S7, [-3.0, 0, 0.8], 0.5, "point", "cool", bubble="20%"),
                          kf(S7 + 26, [-2.85, 0, 0.8], 0.5, "idle", "cool"),
                          kf(S7 + 52, [-3.0, 0, 0.8], 0.5, "point", "cool", bubble="10%"),
                          kf(S7 + 78, [-2.85, 0, 0.8], 0.5, "idle", "cool"),
                          kf(S7 + 104, [-3.0, 0, 0.8], 0.5, "point", "cool", bubble="1%"),
                          kf(S8, [-3.0, 0, 0.8], 0.5, "idle", "cool", bubble="1%")],
                "guard": [kf(S7, [3.4, 0, 0.8], -0.4, "idle", "shocked"),
                          kf(S7 + 104, [3.4, 0, 0.8], -0.4, "jump", "shocked"),
                          kf(S8, [3.4, 0, 0.8], -0.4, "jump", "shocked")],
            },
            "fx": [box("phone", S7, S8, [-1.75, 3.95, 0.95], [0.85, 1.5, 0.22], "#111827"),
                   box("phone-screen", S7, S8, [-1.75, 3.95, 1.09], [0.68, 1.28, 0.06],
                       "#FEF08A", emissive="#FACC15"),
                   box("tap-spark1", S7, S8, [-1.75, 4.9, 1.1], [0.34, 0.34, 0.1],
                       "#FDE047", emissive="#FACC15",
                       kfs=[{"frame": S7 + d, "position": [-1.75, 4.9 + (0.55 if i % 2 else 0), 1.1]}
                            for i, d in enumerate(range(0, S8 - S7, 13))]),
                   box("tap-spark2", S7, S8, [-2.25, 4.55, 1.1], [0.26, 0.26, 0.1],
                       "#FDE047", emissive="#FACC15",
                       kfs=[{"frame": S7 + d, "position": [-2.25, 4.55 + (0.45 if i % 2 else 0), 1.1]}
                            for i, d in enumerate(range(6, S8 - S7, 13))])],
        },
        {   # creep through the grid, grab the diamond into his hand,
            # power bank rises into the other hand
            "id": "creep", "location": "studio", "startFrame": S8, "endFrame": S9,
            "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, 0.2, 16, 3.8)]),
            "characters": {
                "thief": [kf(S8, [-5.0, 0, 0.9], HALF, "walk", "cool",
                             bubble="1%"),
                          kf(S9 - 20, [-0.9, 0, 0.9], HALF, "point", "cool"),
                          kf(S9, [-0.7, 0, 0.9], 0.4, "point", "cool")],
                "guard": hold(S8, S9, [4.8, 0, 0.8], -0.5, "sleep", "sleeping"),
            },
            "fx": laser_grid(S8, S9) + [
                box("pedestal", S8, S9, [1.3, 1.5, -1.2], [2.4, 3.0, 2.4], "#374151"),
                box("pedestal-top", S8, S9, [1.3, 3.1, -1.2], [2.9, 0.35, 2.9], "#4B5563"),
                diamond(S8, S9, [1.3, 4.7, -1.2], kfs=[
                    {"frame": S8, "position": [1.3, 4.7, -1.2]},
                    {"frame": S9 - 20, "position": [1.3, 4.7, -1.2]},
                    {"frame": S9 - 7, "position": [0.15, 4.45, 0.9]},
                    {"frame": S9, "position": [0.15, 4.45, 0.9]}]),
                box("powerbank", S8, S9, [-1.7, -2.5, 0.9], [1.7, 0.9, 0.6], "#14532D",
                    emissive="#22C55E",
                    kfs=[{"frame": S8, "position": [-1.7, -2.5, 0.9]},
                         {"frame": S9 - 12, "position": [-1.7, -2.5, 0.9]},
                         {"frame": S9, "position": [-1.7, 3.55, 0.9]}]),
            ],
        },
        {   # snap on the power bank, sprint out past the guard, speed lines
            "id": "escape", "location": "studio", "startFrame": S9, "endFrame": S10,
            "cameraShots": cover(S9, S10, [lambda a, b: cam(a, b, 0.4, 16, 3.8)]),
            "characters": {
                "thief": [kf(S9, [-0.7, 0, 0.9], 0.4, "idle", "cool", bubble="100%!"),
                          kf(S9 + 14, [-0.5, 0, 0.9], HALF, "sprint", "cool"),
                          kf(S10, [8.8, 0, 0.9], HALF, "sprint", "cool")],
                "guard": hold(S9, S10, [4.9, 0, -3.9], 0, "jump", "shocked"),
            },
            "fx": laser_grid(S9, S10) + [
                box("pedestal", S9, S10, [1.3, 1.5, -1.2], [2.4, 3.0, 2.4], "#374151"),
                box("pedestal-top", S9, S10, [1.3, 3.1, -1.2], [2.9, 0.35, 2.9], "#4B5563"),
                diamond(S9, S10, [0.15, 4.45, 0.9], radius=0.9, kfs=[
                    {"frame": S9, "position": [0.15, 4.45, 0.9]},
                    {"frame": S9 + 14, "position": [0.35, 4.45, 0.9]},
                    {"frame": S10, "position": [9.65, 4.45, 0.9]}]),
                box("powerbank", S9, S10, [-1.7, 3.55, 0.9], [1.7, 0.9, 0.6], "#14532D",
                    emissive="#22C55E",
                    kfs=[{"frame": S9, "position": [-1.7, 3.55, 0.9]},
                         {"frame": S9 + 14, "position": [-1.5, 3.55, 0.9]},
                         {"frame": S10, "position": [7.8, 3.55, 0.9]}]),
            ] + speed_lines([(S9 + 14, -0.5), (S10, 8.8)], z=0.9),
        },
        hook_scene("loop", S10, END),
    ]
