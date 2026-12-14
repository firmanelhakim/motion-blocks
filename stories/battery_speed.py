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


def museum_set(a, b, diamond_pos=(0.6, 4.7, -1.2)):
    """Full museum interior filling the frame: stone back wall with tall
    glowing windows + panels, columns with capitals, entablature, checker
    marble floor, red carpet to the centred pedestal, laser grid, diamond
    (constant radius 1.1 everywhere)."""
    fx = []
    # back wall + wainscot + entablature
    fx.append(box("museum-wall", a, b, [0, 8.5, -5.6], [26, 17.5, 0.6], "#E7E5E4"))
    fx.append(box("museum-wainscot", a, b, [0, 1.6, -5.25], [24, 3.2, 0.25], "#A8A29E"))
    fx.append(box("museum-beam", a, b, [0, 14.4, -5.2], [26, 1.6, 0.9], "#78716C"))
    fx.append(box("museum-cornice", a, b, [0, 13.45, -5.15], [26, 0.45, 1.0], "#D6D3D1"))
    # tall arched-look windows (glowing panes + mullions) and wall panels
    for i, x in enumerate([-7.6, -3.8, 3.8, 7.6]):
        fx.append(box(f"win-frame{i}", a, b, [x, 7.6, -5.24], [2.5, 6.4, 0.22], "#57534E"))
        fx.append(box(f"win-glass{i}", a, b, [x, 7.6, -5.1], [2.15, 6.0, 0.14],
                      "#BAE6FD", emissive="#7DD3FC"))
        fx.append(box(f"win-mull-v{i}", a, b, [x, 7.6, -5.0], [0.16, 6.0, 0.1], "#57534E"))
        fx.append(box(f"win-mull-h{i}", a, b, [x, 7.6, -5.0], [2.15, 0.16, 0.1], "#57534E"))
        fx.append(box(f"win-arch{i}", a, b, [x, 10.95, -5.18], [2.5, 0.5, 0.24], "#78716C"))
    for i, x in enumerate([-5.7, 0, 5.7]):
        fx.append(box(f"panel{i}", a, b, [x, 7.4, -5.22], [1.7, 5.6, 0.18], "#D6D3D1"))
        fx.append(box(f"panel-in{i}", a, b, [x, 7.4, -5.1], [1.3, 5.1, 0.12], "#F5F5F4"))
    # columns with bases + capitals, flanking the pedestal
    for i, x in enumerate([-6.4, 6.4]):
        fx.append(box(f"column{i}", a, b, [x, 6.9, -3.4], [1.25, 13.8, 1.25], "#F5F5F4"))
        fx.append(box(f"column-base{i}", a, b, [x, 0.55, -3.4], [1.8, 1.1, 1.8], "#A8A29E"))
        fx.append(box(f"column-cap{i}", a, b, [x, 13.55, -3.4], [1.9, 0.8, 1.9], "#A8A29E"))
        fx.append(box(f"column-flute{i}", a, b, [x, 6.9, -2.72], [0.28, 12.6, 0.14], "#D6D3D1"))
    # checker marble floor filling the bottom of frame + red carpet
    fx.append(box("museum-floor", a, b, [0, 0.01, 6.0], [28, 0.22, 32], "#292524"))
    for row in range(9):
        for col in range(8):
            if (row + col) % 2 == 0:
                fx.append(box(f"tile-{row}-{col}", a, b,
                              [-8.75 + col * 2.5, 0.135, -3.6 + row * 2.5],
                              [2.45, 0.05, 2.45], "#E7E5E4"))
    fx.append(box("carpet", a, b, [0.6, 0.17, 5.0], [3.6, 0.07, 15], "#991B1B"))
    fx.append(box("carpet-edge-l", a, b, [-1.05, 0.18, 5.0], [0.28, 0.08, 15], "#FACC15"))
    fx.append(box("carpet-edge-r", a, b, [2.25, 0.18, 5.0], [0.28, 0.08, 15], "#FACC15"))
    # centred pedestal + diamond + spotlight cone glow above
    fx += laser_grid(a, b, cx=0.6)
    fx.append(box("pedestal", a, b, [0.6, 1.5, -1.2], [2.4, 3.0, 2.4], "#44403C"))
    fx.append(box("pedestal-top", a, b, [0.6, 3.1, -1.2], [2.9, 0.35, 2.9], "#78716C"))
    fx.append(box("pedestal-trim", a, b, [0.6, 0.35, -1.2], [2.75, 0.5, 2.75], "#A8A29E"))
    fx.append(diamond(a, b, list(diamond_pos), radius=1.1))
    fx.append(box("spot-fixture", a, b, [0.6, 10.9, -1.2], [1.1, 0.55, 1.1], "#111827"))
    fx.append(box("spot-glow", a, b, [0.6, 10.55, -1.2], [0.85, 0.25, 0.85], "#FEF9C3",
                  emissive="#FDE047"))
    fx.append(box("spot-cone", a, b, [0.6, 7.9, -1.2], [2.5, 5.0, 2.5], "#FEF9C3",
                  opacity=0.13, emissive="#FDE68A"))
    return fx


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


def cam(a, b, cx=0, dist=15, ty=3.6, static=False):
    if static:
        return shot(a, b, [cx, 6.25, dist + 8.25], [cx, 6.25, dist + 8.25],
                    [cx, ty, 0], [cx, ty, 0], 54)
    return shot(a, b, [cx, 6.4, dist + 9], [cx, 6.1, dist + 7.5], [cx, ty, 0], [cx, ty, 0], 54)


def hook_scene(sid, start, end):
    """Crawl-vs-blur hook, reused verbatim for the loop. Static camera;
    thief crawls in place at x=-2.5 (3%); runner blur-passes on an integer
    number of cycles fitted to the scene duration, starting AND ending at
    x=1.6 (visible right of the thief, 98% bubble clear of the 3%), so the
    final frame matches frame 0 exactly -- no loop pop, no hidden runner."""
    dur = end - start
    cycles = max(2, round(dur / 30))
    cycle = dur / cycles
    x_start, x_lo, x_hi = 1.6, -8.6, 8.6
    phase = (x_start - x_lo) / (x_hi - x_lo)  # fraction of cycle at t=0
    passes = [(start, x_start)]
    t = start + (1 - phase) * cycle
    while t < end - 1:
        passes.append((round(t), x_hi))
        passes.append((round(t) + 1, x_lo))
        t += cycle
    passes.append((end, x_start))
    runner_kfs = [kf(f, [x, 0, -3.2], HALF, "sprint", "cool", bubble="98%")
                  for f, x in passes]
    return {
        "id": sid, "location": "crossroads", "startFrame": start, "endFrame": end,
        "cameraShots": cover(start, end, [lambda a, b: cam(a, b, 0.3, 15, static=True)]),
        "characters": {
            "thief": [kf(start, [-2.5, 0, 1.4], 0.85, "walk", "panic", bubble="3%"),
                      kf(end, [-2.5, 0, 1.4], 0.85, "walk", "panic")],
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
                "thief": [kf(S2, [-4.0, 0.12, 0.8], 0.6, "point", "cool", bubble="1%"),
                          kf(S3, [-4.0, 0.12, 0.8], 0.6, "point", "cool")],
                "guard": hold(S2, S3, [4.3, 0.12, 0.8], -0.5, "idle", "cool"),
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
        {   # unplug ACTED OUT: dealer creeps to the nightstand, reaches
            # his pointing hand right onto the charger plug in the phone,
            # yanks it out (plug + dangling cable travel with his hand,
            # phone screen dies), THEN the bubble flips 98% -> 2%
            "id": "unplug", "location": "bedroom", "variant": "blue",
            "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, -2.4, 14, 3.5)]),
            "characters": {
                "sleeper": [kf(S4, [-7, 2.15, -5.3], 0, "sit", "sleeping",
                               bubble="98% +", bubble_anchor=[-6.1, 7.9, -5.0]),
                            kf(S4 + 52, [-7, 2.15, -5.3], 0, "sit", "panic",
                               bubble="2%", bubble_anchor=[-6.1, 7.2, -5.0]),
                            kf(S5, [-7, 2.15, -5.3], 0, "sit", "panic",
                               bubble="2%", bubble_anchor=[-6.1, 7.2, -5.0])],
                "dealer": [kf(S4, [1.6, 0, 0.9], -HALF, "walk", "cool"),
                           kf(S4 + 26, [-2.35, 0, 0.65], -HALF, "walk", "cool"),
                           # reach: point arm extends -X, hand lands on the plug
                           kf(S4 + 36, [-2.45, 0, 0.65], -HALF, "point", "cool"),
                           kf(S4 + 44, [-2.45, 0, 0.65], -HALF, "point", "cool"),
                           # yank back with the plug in hand
                           kf(S4 + 56, [-1.55, 0, 0.95], -0.7, "point", "cool"),
                           kf(S5, [-1.35, 0, 1.0], -0.5, "celebrate", "laugh")],
            },
            "fx": [
                box("nightstand", S4, S5, [-4.45, 1.15, 0.65], [1.8, 2.3, 1.8],
                    "#92400E"),
                box("nightstand-top", S4, S5, [-4.45, 2.38, 0.65], [2.05, 0.18, 2.05],
                    "#B45309"),
                box("drawer-knob", S4, S5, [-4.45, 1.75, 1.58], [0.28, 0.28, 0.14],
                    "#FACC15"),
                # phone standing on the nightstand, bright screen -> dies
                box("phone", S4, S5, [-4.45, 3.2, 0.65], [0.9, 1.5, 0.24], "#111827"),
                box("phone-screen-dark", S4, S5, [-4.45, 3.2, 0.79], [0.7, 1.28, 0.06],
                    "#1F2937"),
                box("phone-screen", S4, S5, [-4.45, 3.2, 0.84], [0.7, 1.28, 0.06],
                    "#A5F3FC", emissive="#22D3EE",
                    kfs=[{"frame": S4, "position": [-4.45, 3.2, 0.84]},
                         {"frame": S4 + 48, "position": [-4.45, 3.2, 0.84]},
                         {"frame": S4 + 54, "position": [-4.45, 1.9, 0.84]},
                         {"frame": S5, "position": [-4.45, 1.9, 0.84]}]),
                # charger plug IN the phone bottom; hand grabs it at +36..44,
                # then it travels with the hand as he yanks back
                box("plug", S4, S5, [-4.45, 2.38, 0.65], [0.58, 0.68, 0.58], "#EF4444",
                    kfs=[{"frame": S4, "position": [-4.45, 2.38, 0.65]},
                         {"frame": S4 + 44, "position": [-4.45, 2.38, 0.65]},
                         {"frame": S4 + 56, "position": [-3.05, 3.6, 1.55]},
                         {"frame": S5, "position": [-2.85, 3.9, 1.6]}]),
                # cable: fixed run from power strip up the nightstand, plus
                # the dangling end that follows the plug after the yank
                box("power-strip", S4, S5, [-4.45, 0.22, 2.35], [1.7, 0.4, 0.7],
                    "#F8FAFC"),
                box("strip-light", S4, S5, [-4.9, 0.46, 2.35], [0.3, 0.12, 0.3],
                    "#EF4444", emissive="#DC2626"),
                box("cable-fixed", S4, S5, [-4.45, 1.25, 1.95], [0.14, 2.1, 0.14],
                    "#111827", rotation=[0.5, 0, 0]),
                box("cable-dangle", S4, S5, [-4.45, 2.0, 0.85], [0.19, 0.85, 0.19],
                    "#111827",
                    kfs=[{"frame": S4, "position": [-4.45, 2.05, 0.85]},
                         {"frame": S4 + 44, "position": [-4.45, 2.05, 0.85]},
                         {"frame": S4 + 56, "position": [-3.05, 3.05, 1.55]},
                         {"frame": S5, "position": [-2.85, 3.35, 1.6]}]),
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
                "guard": [kf(S6, [-4.0, 0.12, 0.8], 0.4, "celebrate", "cool", bubble="100%"),
                          kf(S7, [-4.0, 0.12, 0.8], 0.4, "celebrate", "cool")],
                "thief": [kf(S6, [4.1, 0.12, 0.8], -0.4, "walk", "deadpan", bubble="1%"),
                          kf(S7, [3.8, 0.12, 0.8], -0.4, "walk", "deadpan")],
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
        {   # creep through the grid, grab the diamond (constant size)
            # into his pointing hand, power bank rises into the other hand
            "id": "creep", "location": "studio", "startFrame": S8, "endFrame": S9,
            "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, 0.2, 16, 3.8)]),
            "characters": {
                "thief": [kf(S8, [-4.9, 0.12, 0.9], HALF, "walk", "cool",
                             bubble="1%"),
                          kf(S9 - 20, [-1.15, 0.12, 0.9], HALF, "point", "cool"),
                          kf(S9, [-1.0, 0.12, 0.9], 0.4, "point", "cool")],
                "guard": hold(S8, S9, [4.3, 0.12, 0.8], -0.5, "sleep", "sleeping"),
            },
            "fx": [f for f in museum_set(S8, S9) if f["id"] != "diamond"] + [
                diamond(S8, S9, [0.6, 4.7, -1.2], radius=1.1, kfs=[
                    {"frame": S8, "position": [0.6, 4.7, -1.2]},
                    {"frame": S9 - 20, "position": [0.6, 4.7, -1.2]},
                    {"frame": S9 - 7, "position": [0.55, 4.25, 0.9]},
                    {"frame": S9, "position": [0.7, 4.25, 0.9]}]),
                box("powerbank", S8, S9, [-2.0, -2.5, 0.9], [1.7, 0.9, 0.6], "#14532D",
                    emissive="#22C55E",
                    kfs=[{"frame": S8, "position": [-2.0, -2.5, 0.9]},
                         {"frame": S9 - 12, "position": [-2.0, -2.5, 0.9]},
                         {"frame": S9, "position": [-2.0, 3.55, 0.9]}]),
            ],
        },
        {   # snap on the power bank, sprint out past the guard, speed lines;
            # diamond keeps its exact grab size in his hand the whole way
            "id": "escape", "location": "studio", "startFrame": S9, "endFrame": S10,
            "cameraShots": cover(S9, S10, [lambda a, b: cam(a, b, 0.4, 16, 3.8)]),
            "characters": {
                "thief": [kf(S9, [-1.0, 0.12, 0.9], 0.4, "idle", "cool", bubble="100%!"),
                          kf(S9 + 14, [-0.8, 0.12, 0.9], HALF, "sprint", "cool"),
                          kf(S10, [8.8, 0.12, 0.9], HALF, "sprint", "cool")],
                "guard": hold(S9, S10, [4.4, 0.12, -3.6], 0, "jump", "shocked"),
            },
            "fx": [f for f in museum_set(S9, S10) if f["id"] != "diamond"] + [
                diamond(S9, S10, [0.7, 4.25, 0.9], radius=1.1, kfs=[
                    {"frame": S9, "position": [0.7, 4.25, 0.9]},
                    {"frame": S9 + 14, "position": [0.9, 4.25, 0.9]},
                    {"frame": S10, "position": [10.5, 4.25, 0.9]}]),
                box("powerbank", S9, S10, [-2.0, 3.55, 0.9], [1.7, 0.9, 0.6], "#14532D",
                    emissive="#22C55E",
                    kfs=[{"frame": S9, "position": [-2.0, 3.55, 0.9]},
                         {"frame": S9 + 14, "position": [-1.8, 3.55, 0.9]},
                         {"frame": S10, "position": [7.8, 3.55, 0.9]}]),
            ] + speed_lines([(S9 + 14, -0.8), (S10, 8.8)], z=0.9),
        },
        hook_scene("loop", S10, END),
    ]
