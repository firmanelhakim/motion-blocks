"""WHY DO ONIONS MAKE YOU CRY? - Science seven, Mon 4 Jan 2027.
HOOK PUSH camera arm. Lead WingedBoy kit + dad. Music fallen-down.mp3.
Frame 1: extreme close shocked/teary face + giant onion, CHEMICAL ATTACK!
bubble, gas wisps + tears. Loop mirrors hook framing/pose."""
import math
from shorts.scene import HALF, OFF, close_up, cover, face, hold, kf, medium, shot, wide  # noqa: F401

TITLE = "WHY DO ONIONS MAKE YOU CRY?"

BEATS = [
    {"id": "b1", "text": "Why do onions make you cry?", "pause": 0.10},
    {"id": "b2", "text": "This vegetable is chemically attacking your eyes.", "pause": 0.10},
    {"id": "b3", "text": "Every chop breaks tiny cells hiding inside the onion.", "pause": 0.10},
    {"id": "b4", "text": "Those cells release a stinging gas, and it floats straight up.", "pause": 0.10},
    {"id": "b5", "text": "The gas hits the water on your eyes and turns into weak acid.", "pause": 0.10},
    {"id": "b6", "text": "Your eyes panic. Tears flood in to wash the attacker away.", "pause": 0.10},
    {"id": "b6b", "text": "Some people swear by goggles. Others just accept the tears.", "pause": 0.10},
    {"id": "b7", "text": "That is why chefs cry over dinner, not sad movies.", "pause": 0.10},
    {"id": "b7b", "text": "The onion is not evil. It is defending itself from being eaten.", "pause": 0.10},
    {"id": "b8", "text": "Chill the onion first, and the gas slows way down.", "pause": 0.10},
    {"id": "b9", "text": "Cut near running water, and the tears never stand a chance.", "pause": 0.10},
    {"id": "b10", "text": "So you are not emotional. You are under chemical attack.", "pause": 0.10},
    {"id": "b11", "text": "Which is why one little onion always...", "pause": 0.30},
]

# Fixed wording at default speed measured 30.2s (< 35s floor): narration
# slowed to 0.97 and pauses widened, wording untouched.

MUSIC = {"file": "music/fallen-down.mp3", "under_voice": 0.022, "gaps": 0.05}

SFX = [
    ("b1", "pop", {"f": 600}),
    ("b2", "riser", {"dur": 1.2}),
    ("b3+0.3", "thud"),
    ("b4+0.5", "bubbles"),
    ("b5+0.5", "sparkle"),
    ("b6+0.5", "bubbles"),
    ("b7", "laugh"),
    ("b8+0.3", "sparkle"),
    ("b9+0.3", "bubbles"),
    ("b10", "impact"),
    ("b11+0.5", "twist"),
]

CAST = {
    "hero": {"kit": "wingedboy"},
    "dad": {"extends": "dad", "hair": {"style": "sidePart", "color": "darkBrown"},
            "top": {"style": "polo", "color": "teal", "secondary": "white"},
            "bottom": {"style": "pants", "color": "khaki"},
            "shoes": {"color": "brown", "sole": "white"}},
}

HERO_P = [-0.4, 0, 0.5]
DAD_P = [4.2, 0, -1.2]


def _fx(fid, shape, a, b, pos, pos2=None, **kw):
    d = {"id": fid, "shape": shape,
         "keyframes": [{"frame": a, "position": pos},
                       {"frame": b, "position": pos2 or pos}]}
    d.update(kw)
    return d


def onion(a, b, cx, cy, cz, r, tag="onion", drift=None):
    """Giant onion: cream sphere, purple layer rings, green sprouts, roots."""
    end = drift or [cx, cy, cz]
    fx = [_fx(f"{tag}-body", "sphere", a, b, [cx, cy, cz], end,
              radius=r, color="#FFF3D6", roughness=0.45)]
    for i, (rr, dy, tilt) in enumerate([(0.99, 0.0, 0.15), (0.88, r * 0.42, -0.1),
                                        (0.88, -r * 0.42, 0.25), (0.62, r * 0.74, 0.0)]):
        fx.append(_fx(f"{tag}-ring{i}", "ring", a, b, [cx, cy + dy, cz],
                      [end[0], end[1] + dy, end[2]],
                      radius=r * rr, tube=0.09, color="#9333EA",
                      rotation=[math.pi / 2 + tilt, 0, tilt]))
    for i, dx in enumerate([-0.35, 0.0, 0.35]):
        fx.append(_fx(f"{tag}-sprout{i}", "box", a, b,
                      [cx + dx * r * 0.6, cy + r * 1.12, cz],
                      [end[0] + dx * r * 0.6, end[1] + r * 1.12, end[2]],
                      size=[0.22, r * 0.75, 0.22], color="#22C55E",
                      rotation=[0, 0, dx * 0.7]))
    fx.append(_fx(f"{tag}-roots", "box", a, b, [cx, cy - r * 1.02, cz],
                  [end[0], end[1] - r * 1.02, end[2]],
                  size=[r * 0.5, 0.28, r * 0.5], color="#D6A15C"))
    return fx


def gas(a, b, x, y0, z, tag="gas", n=6, rise=3.2, spread=0.9, color="#A3E635"):
    """Translucent gas wisps rising in a sawtooth loop."""
    fx = []
    span = max(24, (b - a) // 3)
    for i in range(n):
        dx = (i - (n - 1) / 2) * spread / max(1, n - 1) * 2
        kfs = []
        f = a - (i * 7) % span
        while f < b:
            kfs.append({"frame": max(a, f), "position": [x + dx, y0, z]})
            kfs.append({"frame": min(b, f + span), "position": [x + dx * 1.6, y0 + rise, z]})
            f += span
            if f < b:  # teleport back down (1-frame reset)
                kfs.append({"frame": min(b, f + 1), "position": [x + dx, y0, z]})
                f += 1
        fx.append({"id": f"{tag}{i}", "shape": "sphere", "radius": 0.34 + 0.07 * (i % 3),
                   "color": color, "opacity": 0.5, "emissive": color,
                   "emissiveIntensity": 0.35, "keyframes": kfs})
    return fx


def tears(a, b, hx, hy, hz, tag="tear"):
    """Blue tear drops streaming down both cheeks, sawtooth loop."""
    fx = []
    span = 26
    for i, dx in enumerate([-0.42, 0.42, -0.62, 0.62]):
        kfs = []
        f = a - i * 6
        while f < b:
            kfs.append({"frame": max(a, f), "position": [hx + dx, hy, hz]})
            kfs.append({"frame": min(b, f + span), "position": [hx + dx * 1.15, hy - 1.25, hz]})
            f += span
            if f < b:
                kfs.append({"frame": min(b, f + 1), "position": [hx + dx, hy, hz]})
                f += 1
        fx.append({"id": f"{tag}{i}", "shape": "sphere", "radius": 0.10,
                   "color": "#38BDF8", "emissive": "#0EA5E9", "emissiveIntensity": 0.5,
                   "keyframes": kfs})
    return fx


def hook_scene(a, b, scene_id, bubble=True):
    """Hook framing (reused for loop): extreme close face left, giant onion
    right, tears + gas. HOOK PUSH: dist 8.5 -> 6.0 over first 2.0s, fov 42,
    manual shot() aimed between face and onion; then cover 1.9s
    close -> medium -> consequence-wide."""
    push_end = a + 60
    shots = [shot(a, push_end, [0.7, 5.6, 8.8], [0.7, 5.5, 6.3],
                  [0.7, 5.1, 0.3], [0.7, 5.1, 0.3], 42)]
    if b > push_end + 30:
        shots += cover(push_end, b, [
            lambda x, y: close_up(x, y, HERO_P, scale=1.35, dist=7.5, fov=42),
            lambda x, y: medium(x, y, [0.8, 0, 0], dist=13),
            lambda x, y: shot(x, y, [0, 6.4, 19], [0, 6.2, 17.5], [0.4, 4.2, -0.5], [0.4, 4.2, -0.5], 54),
        ], target_sec=1.9)
    hero_kf = [kf(a, HERO_P, 0.25, "point", "shocked",
                  bubble="CHEMICAL ATTACK!" if bubble else None),
               kf(a + 55, HERO_P, 0.25, "point", "shocked"),
               # airborne recoil hop back-left (feet clear, pitch), land, hold
               kf(a + 68, [-0.95, 0.85, 0.5], 0.25, "jump", "panic", rz=0.16),
               kf(a + 80, [-1.5, 0, 0.5], 0.25, "idle", "panic", rz=0.05),
               kf(b - 25, [-1.5, 0, 0.5], 0.25, "idle", "shocked", rz=0),
               kf(b, HERO_P, 0.25, "point", "shocked")] if scene_id == "loop" else [
               kf(a, HERO_P, 0.25, "point", "shocked",
                  bubble="CHEMICAL ATTACK!" if bubble else None),
               kf(a + 55, HERO_P, 0.25, "point", "shocked"),
               kf(a + 68, [-0.95, 0.85, 0.5], 0.25, "jump", "panic", rz=0.16),
               kf(a + 80, [-1.5, 0, 0.5], 0.25, "idle", "panic", rz=0.05),
               kf(b, [-1.5, 0, 0.5], 0.25, "idle", "shocked", rz=0)]
    # loop: final hop back to exact frame-1 pose is airborne (b-25..b jump)
    if scene_id == "loop":
        hero_kf[-2] = kf(b - 25, [-1.5, 0, 0.5], 0.25, "jump", "shocked", rz=-0.1)
        hero_kf.insert(-1, kf(b - 12, [-0.95, 0.85, 0.5], 0.25, "jump", "shocked", rz=-0.05))
    return {
        "id": scene_id, "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": shots,
        "characters": {
            "hero": hero_kf,
            "dad": hold(a, b, DAD_P, -0.3, "point", "shocked"),
        },
        "fx": onion(a, b, 2.35, 3.7, -0.3, 1.85)
              + gas(a, b, 1.3, 4.6, 0.6, n=6, rise=2.6)
              + tears(a, b, HERO_P[0], 5.2, 1.05),
    }


def scenes(T):
    B, E, END = T.B, T.E, T.END
    S2 = B["b3"] - 1    # chop
    S3 = B["b5"] - 1    # classroom
    S4 = B["b8"] - 1    # tips (chill + water/goggles)
    S5 = B["b10"] - 1   # loop closer
    out = [hook_scene(0, S2, "hook")]

    # CHOP: onion halves split apart on counter-height slab, gas burst up.
    chop_a, chop_b = S2, S3
    mid = (chop_a + chop_b) // 2
    halves = []
    for i, (x0, x1) in enumerate([(0.9, -0.4), (0.9, 2.2)]):
        halves.append({"id": f"half{i}", "shape": "sphere", "radius": 1.45,
                       "color": "#FFF3D6", "roughness": 0.45,
                       "keyframes": [{"frame": chop_a, "position": [x0, 3.1, -0.6]},
                                     {"frame": mid, "position": [x0, 3.1, -0.6]},
                                     {"frame": mid + 18, "position": [x1, 3.35, -0.6]},
                                     {"frame": chop_b, "position": [x1, 3.35, -0.6]}]})
        halves.append({"id": f"half{i}-face", "shape": "ring", "radius": 1.05, "tube": 0.16,
                       "color": "#C084FC", "rotation": [0.2, 0, 0],
                       "keyframes": [{"frame": chop_a, "position": [x0, 3.1, 0.55]},
                                     {"frame": mid, "position": [x0, 3.1, 0.55]},
                                     {"frame": mid + 18, "position": [x1, 3.35, 0.55]},
                                     {"frame": chop_b, "position": [x1, 3.35, 0.55]}]})
    knife = [_fx("knife-blade", "box", chop_a, chop_b, [0.9, 6.4, -0.6],
                 size=[0.16, 2.6, 0.9], color="#E5E7EB", rotation=[0, 0, 0.12]),
             _fx("knife-handle", "box", chop_a, chop_b, [0.62, 8.1, -0.6],
                 size=[0.34, 1.1, 0.4], color="#374151", rotation=[0, 0, 0.12])]
    # knife chops down at mid (rewrite keyframes with the plunge)
    for k, (y_top, y_bot) in zip(knife, [(6.4, 4.9), (8.1, 6.6)]):
        x = k["keyframes"][0]["position"][0]
        k["keyframes"] = [{"frame": chop_a, "position": [x, y_top, -0.6]},
                          {"frame": mid - 6, "position": [x, y_top + 0.5, -0.6]},
                          {"frame": mid + 8, "position": [x, y_bot, -0.6]},
                          {"frame": chop_b, "position": [x, y_bot + 1.2, -0.6]}]
    out.append({
        "id": "chop", "location": "kitchen", "variant": "blue",
        "startFrame": chop_a, "endFrame": chop_b,
        "cameraShots": cover(chop_a, chop_b, [
            lambda x, y: shot(x, y, [0.9, 5.2, 10.5], [0.9, 5.0, 9.2], [0.9, 3.9, -0.6], [0.9, 3.9, -0.6], 46),
            lambda x, y: close_up(x, y, [-2.7, 0, 0.5], scale=1.35, dist=7.5, fov=42),
            lambda x, y: medium(x, y, [0.9, 0, -0.3], dist=13.5),
        ], target_sec=1.9),
        "characters": {
            "hero": hold(chop_a, chop_b, [-2.7, 0, 0.5], 0.35, "point", "shocked"),
            "dad": hold(chop_a, chop_b, DAD_P, -0.35, "point", "deadpan"),
        },
        "fx": [_fx("board-slab", "box", chop_a, chop_b, [0.9, 1.45, -0.6],
                   size=[5.6, 0.35, 3.2], color="#B45309")]
              + halves + knife
              + gas(mid, chop_b, 0.9, 4.4, 0.2, tag="burst", n=7, rise=3.4, spread=1.6)
              + tears(chop_a, chop_b, -2.7, 5.2, 1.05, tag="ctear"),
    })

    # CLASSROOM: board mechanism, dad explains, hero tears flood (b6).
    out.append({
        "id": "mechanism", "location": "classroom",
        "boardText": ["CHOP = BROKEN CELLS", "GAS FLOATS UP", "TEARS WASH IT AWAY"],
        "startFrame": S3, "endFrame": S4,
        "cameraShots": cover(S3, S4, [
            lambda x, y: close_up(x, y, HERO_P, scale=1.35, dist=8, fov=42),
            lambda x, y: medium(x, y, [0.6, 0, -0.5], dist=13.5),
            lambda x, y: shot(x, y, [0, 6.6, 20], [0, 6.4, 18.5], [0.6, 4.6, -1], [0.6, 4.6, -1], 56),
        ], target_sec=1.9),
        "characters": {
            "dad": hold(S3, S4, [-4.6, 0, -4.2], 0.5, "point", "deadpan", "pointer"),
            "hero": [kf(S3, HERO_P, 0, "idle", "shocked"),
                     kf(B["b6"], HERO_P, 0, "celebrate", "panic"),
                     kf(B["b7"], HERO_P, 0, "idle", "laugh"),
                     kf(S4, HERO_P, 0, "idle", "laugh")],
        },
        "fx": onion(S3, S4, 3.6, 2.6, -0.8, 1.5, tag="conion")
              + gas(S3, S4, 2.6, 3.8, 0.3, tag="cgas", n=5, rise=2.8)
              + tears(S3, S4, -0.4, 5.2, 1.05, tag="mtear"),
    })

    # TIPS: chilled onion (frost sparkles, slow small gas) then running
    # water + fx goggles on hero, calm. One scene, fx swap at b9 via
    # parking below floor in 1 frame.
    tip_mid = B["b9"] - 1
    frost = [_fx(f"frost{i}", "sphere", S4, tip_mid,
                 [1.7 + dx, 4.6 + dy, 0.9], radius=0.16, color="#BAE6FD",
                 emissive="#7DD3FC", emissiveIntensity=0.9)
             for i, (dx, dy) in enumerate([(-1.2, 0.6), (0.2, 1.1), (1.3, 0.4),
                                           (-0.6, -0.9), (1.0, -1.0), (0.0, 0.2)])]
    water = [_fx("faucet", "box", tip_mid, S5, [3.4, 7.6, -0.6],
                 size=[0.4, 0.4, 2.2], color="#9CA3AF"),
             _fx("stream", "box", tip_mid, S5, [3.4, 5.4, 0.35],
                 size=[0.55, 4.2, 0.55], color="#38BDF8", opacity=0.65,
                 emissive="#0EA5E9", emissiveIntensity=0.4),
             _fx("splash", "sphere", tip_mid, S5, [3.4, 3.2, 0.35],
                 radius=0.85, color="#BAE6FD", opacity=0.8)]
    goggles = [_fx("gog-l", "box", tip_mid, S5, [-0.95, 5.45, 1.35],
                   size=[0.85, 0.62, 0.18], color="#111827"),
               _fx("gog-r", "box", tip_mid, S5, [0.15, 5.45, 1.35],
                   size=[0.85, 0.62, 0.18], color="#111827"),
               _fx("gog-bridge", "box", tip_mid, S5, [-0.4, 5.55, 1.35],
                   size=[0.5, 0.2, 0.18], color="#F97316"),
               _fx("gog-strap", "box", tip_mid, S5, [-0.4, 5.85, 0.95],
                   size=[2.1, 0.22, 0.9], color="#F97316")]
    for _f in water + goggles:  # appear only from b9
        _f["keyframes"] = [{"frame": S4, "position": [0, -80, 0]},
                           {"frame": tip_mid - 1, "position": [0, -80, 0]}] + _f["keyframes"]
    slow = gas(S4, tip_mid, 0.9, 4.4, 0.5, tag="slowgas", n=3, rise=1.4)
    for _f in slow:
        _f["keyframes"] = _f["keyframes"] + [{"frame": tip_mid, "position": [0, -80, 0]},
                                             {"frame": S5, "position": [0, -80, 0]}]
    for _f in frost:  # chill sparkles only during b8
        _f["keyframes"] = _f["keyframes"] + [{"frame": tip_mid, "position": [0, -80, 0]},
                                             {"frame": S5, "position": [0, -80, 0]}]
    out.append({
        "id": "tips", "location": "kitchen", "variant": "blue",
        "startFrame": S4, "endFrame": S5,
        "cameraShots": cover(S4, S5, [
            lambda x, y: close_up(x, y, HERO_P, scale=1.35, dist=8, fov=42),
            lambda x, y: medium(x, y, [0.8, 0, 0], dist=13.5),
            lambda x, y: shot(x, y, [1.2, 5.4, 11], [1.2, 5.2, 9.8], [1.2, 4.0, -0.3], [1.2, 4.0, -0.3], 48),
        ], target_sec=1.9),
        "characters": {
            "hero": [kf(S4, HERO_P, 0.2, "point", "smile"),
                     kf(tip_mid, HERO_P, 0.2, "celebrate", "cool"),
                     kf(S5, HERO_P, 0.2, "celebrate", "cool")],
            "dad": hold(S4, S5, DAD_P, -0.3, "idle", "smile"),
        },
        "fx": onion(S4, S5, 1.7, 3.4, -0.3, 1.6, tag="tionion")
              + frost + water + goggles + slow,
    })

    # LOOP closer: hook framing/pose again (no bubble), ends on frame-1 pose.
    out.append(hook_scene(S5, END, "loop", bubble=False))
    return out
