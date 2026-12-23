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

# --- Fix round 1 staging (2026-12-23 review): goggles on b6b only, visible
# cleaver chops splitting the onion, meridian-stripe onion, board-reading
# shot with actors clear of the text, fridge + running-water visuals,
# loop lands planted into the exact frame-1 pose/framing with bubble.
# HOOK PUSH arm preserved (dist 8.5 -> 6.0 over 2.0s, fov 42).

HOOK_HERO = [-0.75, 0, 0.8]          # exact frame-1 / loop-end hero pose
HOOK_RY = 0.15
HOOK_ONION = [0.85, 3.55, 1.15]      # foreground right, whole in frame 1
HOOK_ONION_R = 0.95
# frame-1 camera: dist 8.5 to hero plane, fov 42 (HOOK PUSH start)
CAM1_POS = [0.05, 5.35, 9.3]
CAM1_TGT = [0.05, 4.75, 0.8]


def _fx(fid, shape, a, b, pos, pos2=None, **kw):
    d = {"id": fid, "shape": shape,
         "keyframes": [{"frame": a, "position": list(pos)},
                       {"frame": b, "position": list(pos2 or pos)}]}
    d.update(kw)
    return d


def _park(fx_list, show_a, show_b, scene_a, scene_b):
    """Show fx only inside [show_a, show_b]; park below floor outside it
    (1-frame swaps at the boundaries)."""
    for f in fx_list:
        p = f["keyframes"][0]["position"]
        kfs = []
        if show_a > scene_a:
            kfs += [{"frame": scene_a, "position": [0, -80, 0]},
                    {"frame": show_a - 1, "position": [0, -80, 0]}]
        kfs.append({"frame": show_a, "position": list(p)})
        # keep any authored motion inside the window
        for k in f["keyframes"][1:]:
            if show_a < k["frame"] < show_b:
                kfs.append(k)
        kfs.append({"frame": show_b, "position": list(f["keyframes"][-1]["position"])})
        if show_b < scene_b:
            kfs += [{"frame": show_b + 1, "position": [0, -80, 0]},
                    {"frame": scene_b, "position": [0, -80, 0]}]
        f["keyframes"] = kfs
    return fx_list


def onion(a, b, cx, cy, cz, r, tag="onion"):
    """Whole onion: lavender sphere, purple meridian skin stripes converging
    at the poles, pointed top, green sprout blades, splayed root hairs.
    (No horizontal rings -- those read as cake layers.)"""
    fx = [_fx(f"{tag}-body", "sphere", a, b, [cx, cy, cz],
              radius=r, color="#E9D5FF", roughness=0.4)]
    for i, ry in enumerate([0.0, 0.55, -0.55, 1.1, -1.1, 1.57]):
        fx.append(_fx(f"{tag}-stripe{i}", "ring", a, b, [cx, cy, cz],
                      radius=r * 0.995, tube=max(0.035, r * 0.055),
                      color="#9333EA", rotation=[0, ry, 0]))
    fx.append(_fx(f"{tag}-tip", "facet", a, b, [cx, cy + r * 0.98, cz],
                  radius=r * 0.34, detail=0, color="#A855F7",
                  rotation=[0, 0.4, 0]))
    for i, dx in enumerate([-0.32, -0.1, 0.14, 0.36]):
        fx.append(_fx(f"{tag}-sprout{i}", "box", a, b,
                      [cx + dx * r, cy + r * 1.38, cz],
                      size=[0.13, r * 0.85, 0.13], color="#22C55E",
                      rotation=[0, 0, -dx * 1.1]))
    for i, dx in enumerate([-0.4, -0.15, 0.12, 0.38]):
        fx.append(_fx(f"{tag}-root{i}", "box", a, b,
                      [cx + dx * r, cy - r * 1.08, cz],
                      size=[0.09, r * 0.42, 0.09], color="#D6A15C",
                      rotation=[0, 0, dx * 0.9]))
    return fx


def onion_half(a, b, cx, cy, cz, r, tag, moves):
    """Cut half facing camera: cream dome + concentric purple layer rings +
    purple skin rim. moves = [(frame, x, y), ...] split-apart keyframes."""
    def kfs(dz):
        return [{"frame": f, "position": [x, y, cz + dz]} for f, x, y in moves]
    fx = [{"id": f"{tag}-dome", "shape": "dome", "radius": r,
           "color": "#FFF7E0", "roughness": 0.45,
           "rotation": [math.pi / 2, 0, 0], "keyframes": kfs(0)}]
    for i, rr in enumerate([0.34, 0.62, 0.88]):
        dz = r * (math.sqrt(1 - rr * rr) + 0.04)  # sit on the dome surface
        fx.append({"id": f"{tag}-layer{i}", "shape": "ring",
                   "radius": r * rr, "tube": max(0.05, r * 0.07),
                   "color": "#C084FC" if i % 2 else "#9333EA",
                   "rotation": [0, 0, 0], "keyframes": kfs(dz)})
    fx.append({"id": f"{tag}-rim", "shape": "ring", "radius": r * 0.99,
               "tube": max(0.08, r * 0.11), "color": "#7E22CE",
               "rotation": [0, 0, 0], "keyframes": kfs(r * 0.42)})
    fx.append({"id": f"{tag}-core", "shape": "sphere", "radius": r * 0.14,
               "color": "#FDE68A", "keyframes": kfs(r * 0.98)})
    return fx


def cleaver(a, b, x, z, chops, tag="knife", top=6.3, bottom=3.75, w=2.0):
    """Big cleaver facing camera, plunging on each chop frame.
    Blade is broad in x so it reads front-on (v1 blade was edge-on)."""
    blade_y, handle_y = [], []
    seq = [(a, top)]
    for c in chops:
        seq += [(c - 10, top + 0.45), (c, bottom), (c + 7, bottom),
                (c + 20, top)]
    seq.append((b, top))
    parts = []
    for suffix, dy, size, color in [
            ("blade", 0.0, [w, 1.3, 0.16], "#CBD5E1"),
            ("edge", -0.72, [w, 0.2, 0.2], "#F1F5F9"),
            ("handle", 0.74, [1.05, 0.34, 0.34], "#374151")]:
        hx = x + (w * 0.16 if suffix == "handle" else 0)
        parts.append({"id": f"{tag}-{suffix}", "shape": "box", "size": size,
                      "color": color, "roughness": 0.3,
                      "rotation": [0, 0, -0.06],
                      "keyframes": [{"frame": f, "position": [hx, y + dy, z]}
                                    for f, y in seq]})
    return parts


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
            kfs.append({"frame": min(b, f + span),
                        "position": [x + dx * 1.6, y0 + rise, z]})
            f += span
            if f < b:
                kfs.append({"frame": min(b, f + 1), "position": [x + dx, y0, z]})
                f += 1
        if a > 0:
            kfs = [{"frame": max(0, a - 2), "position": [0, -80, 0]},
                   {"frame": a - 1, "position": [0, -80, 0]}] + kfs
        kfs = kfs + [{"frame": b + 1, "position": [0, -80, 0]},
                     {"frame": b + 2, "position": [0, -80, 0]}]
        fx.append({"id": f"{tag}{i}", "shape": "sphere",
                   "radius": 0.20 + 0.05 * (i % 3), "color": color,
                   "opacity": 0.42, "emissive": color, "emissiveIntensity": 0.35,
                   "keyframes": kfs})
    return fx


def burst(frame, x, y, z, tag, scene_b, n=6):
    """One-shot gas burst on a chop frame: spheres expand up/out, then park."""
    fx = []
    for i in range(n):
        dx = (i - (n - 1) / 2) * 0.55
        fx.append({"id": f"{tag}{i}", "shape": "sphere",
                   "radius": 0.22 + 0.05 * (i % 3), "color": "#A3E635",
                   "opacity": 0.45, "emissive": "#84CC16",
                   "emissiveIntensity": 0.4,
                   "keyframes": [
                       {"frame": frame - 1, "position": [0, -80, 0]},
                       {"frame": frame, "position": [x + dx * 0.3, y, z]},
                       {"frame": frame + 16,
                        "position": [x + dx * 1.7, y + 1.7, z]},
                       {"frame": frame + 17, "position": [0, -80, 0]},
                       {"frame": scene_b, "position": [0, -80, 0]}]})
    return fx


def tears(a, b, hx, hy, hz, tag="tear"):
    """Blue tear drops streaming down both cheeks (in FRONT of the face,
    hz = face front), visible from frame a."""
    fx = []
    span = 24
    for i, dx in enumerate([-0.24, 0.24, -0.36, 0.36]):
        kfs = []
        f = a - i * 6
        while f < b:
            kfs.append({"frame": max(a, f), "position": [hx + dx, hy, hz]})
            kfs.append({"frame": min(b, f + span),
                        "position": [hx + dx * 1.12, hy - 0.95, hz]})
            f += span
            if f < b:
                kfs.append({"frame": min(b, f + 1),
                            "position": [hx + dx, hy, hz]})
                f += 1
        if a > 0:
            kfs = [{"frame": max(0, a - 2), "position": [0, -80, 0]},
                   {"frame": a - 1, "position": [0, -80, 0]}] + kfs
        kfs = kfs + [{"frame": b + 1, "position": [0, -80, 0]},
                     {"frame": b + 2, "position": [0, -80, 0]}]
        fx.append({"id": f"{tag}{i}", "shape": "sphere", "radius": 0.11,
                   "color": "#38BDF8", "emissive": "#0EA5E9",
                   "emissiveIntensity": 0.55, "keyframes": kfs})
    return fx


def goggles(a, b, hp, tag="gog"):
    """Orange-framed goggles fitted over the hero's eyes at hp."""
    x, _, z = hp
    # single wide lens band (split lenses landed on the head sides)
    return [
        _fx(f"{tag}-frame", "box", a, b, [x - 0.1, 5.18, z + 1.04],
            size=[1.45, 0.58, 0.14], color="#F97316"),
        _fx(f"{tag}-lens", "box", a, b, [x - 0.1, 5.18, z + 1.16],
            size=[1.25, 0.4, 0.14], color="#111827"),
        _fx(f"{tag}-strap", "box", a, b, [x - 0.1, 5.46, z + 0.55],
            size=[1.9, 0.22, 0.85], color="#F97316"),
    ]


def hook_fx(a, b, tag="hook"):
    return (onion(a, b, *HOOK_ONION, HOOK_ONION_R, tag=f"{tag}onion")
            + gas(a, b, 0.25, 4.85, 1.55, tag=f"{tag}gas", n=5, rise=1.55,
                  spread=0.55)
            + tears(a, b, HOOK_HERO[0], 5.2, HOOK_HERO[2] + 0.85,
                    tag=f"{tag}tear"))


def scenes(T):
    B, E, END = T.B, T.E, T.END
    out = []

    # ---- HOOK (b1+b2): HOOK PUSH 8.5->6.0 fov42, face whole, onion whole,
    # tears + gas at frame 1, bubble clears at f38, recoil hop lands.
    a, b = 0, B["b3"] - 1
    out.append({
        "id": "hook", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 60, CAM1_POS, [-0.7, 5.45, 6.8],
                 CAM1_TGT, [-0.72, 5.15, 0.8], 42),
            shot(a + 60, b, [0.4, 5.2, 14.5], [0.4, 5.0, 13.2],
                 [0.2, 4.3, 0], [0.2, 4.3, 0], 50),
        ],
        "characters": {
            "hero": [kf(a, HOOK_HERO, HOOK_RY, "idle", "shocked",
                        bubble="CHEMICAL ATTACK!"),
                     kf(a + 38, HOOK_HERO, HOOK_RY, "celebrate", "panic"),
                     kf(a + 52, [-0.95, 0.85, 0.35], HOOK_RY, "jump",
                        "panic", rz=0.14),
                     kf(a + 66, [-1.2, 0, 0.1], HOOK_RY, "idle", "panic",
                        rz=0.04),
                     kf(a + 95, [-1.2, 0, 0.1], 0.35, "point", "shocked"),
                     kf(b, [-1.2, 0, 0.1], 0.35, "celebrate", "panic")],
            "dad": hold(a, b, OFF, 0, "idle", "shocked"),
        },
        "fx": hook_fx(a, b),
    })

    # ---- CHOP (b3+b4): cleaver plunges 3x, whole onion splits into layered
    # halves that separate further each chop, gas burst on every chop,
    # then gas floats up to the hero's face.
    a, b = B["b3"] - 1, B["b5"] - 1
    chops = [a + 16, a + 42, a + 68]
    whole = _park(onion(a, b, 0.6, 3.5, -0.3, 1.05, tag="whole"),
                  a, chops[0] - 1, a, b)
    moves_l = [(chops[0], 0.05, 3.5), (chops[1], -0.35, 3.62),
               (chops[2], -0.8, 3.55), (b, -0.95, 3.55)]
    moves_r = [(chops[0], 1.15, 3.5), (chops[1], 1.55, 3.62),
               (chops[2], 2.0, 3.55), (b, 2.15, 3.55)]
    halves = _park(onion_half(a, b, 0, 0, -0.3, 1.05, "halfL", moves_l)
                   + onion_half(a, b, 0, 0, -0.3, 1.05, "halfR", moves_r),
                   chops[0], b, a, b)
    fx = [_fx("board-slab", "box", a, b, [0.6, 2.25, -0.3],
              size=[5.8, 0.35, 3.2], color="#B45309"),
          _fx("board-front", "box", a, b, [0.6, 1.05, -0.3],
              size=[5.8, 2.1, 3.0], color="#92400E")]
    fx += whole + halves
    fx += cleaver(a, b, 0.6, 0.55, chops, top=6.35, bottom=3.8, w=2.1)
    for i, c in enumerate(chops):
        fx += burst(c, 0.6, 4.3, 0.7, f"burst{i}-", b)
    fx += gas(chops[2], b, 0.6, 4.2, 0.7, tag="risegas", n=7, rise=3.6,
              spread=1.5)
    fx += tears(a, b, -2.82, 5.2, 0.9, tag="ctear")
    out.append({
        "id": "chop", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 82, [0.6, 5.7, 11.8], [0.6, 5.4, 10.6],
                 [0.6, 4.35, -0.3], [0.6, 4.35, -0.3], 48),
            shot(a + 82, a + 128, [-0.4, 5.9, 5.4], [-0.1, 5.7, 4.6],
                 [-3.3, 5.05, 0.6], [-3.3, 5.05, 0.6], 42),
            shot(a + 128, b, [0.3, 6.0, 17.8], [0.3, 5.7, 16.5],
                 [0.3, 4.5, -0.3], [0.3, 4.5, -0.3], 52),
        ],
        "characters": {
            "hero": [kf(a, [-3.4, 0, 0.6], 1.15, "point", "shocked"),
                     kf(chops[0] + 4, [-3.4, 0, 0.6], 1.15, "celebrate",
                        "panic"),
                     kf(chops[1] + 4, [-3.55, 0.7, 0.6], 1.15, "jump",
                        "panic", rz=0.12),
                     kf(chops[1] + 18, [-3.7, 0, 0.6], 1.15, "idle", "panic"),
                     kf(chops[2] + 6, [-3.7, 0, 0.6], 1.15, "celebrate",
                        "panic"),
                     kf(b, [-3.7, 0, 0.6], 1.15, "point", "shocked")],
            "dad": [kf(a, [4.45, 0, -0.7], -0.5, "idle", "deadpan"),
                    kf(chops[1], [4.45, 0, -0.7], -0.5, "celebrate", "smile"),
                    kf(b, [4.45, 0, -0.7], -0.5, "point", "shocked")],
        },
        "fx": fx,
    })

    # ---- BOARD (b5): reading shot first -- board text fully clear, dad at
    # left edge pointing, hero in profile at right edge (wings swept back
    # along z so they never cross the text), onion low right. Then profile
    # close: gas reaches the eye, tears stream (weak acid beat).
    a, b = B["b5"] - 1, B["b6"] - 1
    hero_p = [6.7, 0, -2.6]
    out.append({
        "id": "board", "location": "classroom",
        "boardText": ["CHOP = BROKEN CELLS", "GAS FLOATS UP",
                      "TEARS WASH IT AWAY"],
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 57, [0, 6.7, 17.5], [0, 6.5, 16.4],
                 [0, 5.95, -8], [0, 5.95, -8], 55),
            shot(a + 57, b, [3.1, 5.8, 3.2], [3.5, 5.6, 2.4],
                 [6.5, 5.05, -2.6], [6.5, 5.05, -2.6], 42),
        ],
        "characters": {
            "dad": [kf(a, [-5.15, 0, -2.6], 0.55, "point", "deadpan",
                       "pointer"),
                    kf(a + 40, [-5.15, 0, -2.6], 0.55, "celebrate", "smile",
                       "pointer"),
                    kf(b, [-5.15, 0, -2.6], 0.55, "point", "deadpan",
                       "pointer")],
            "hero": [kf(a, hero_p, -1.3, "idle", "shocked"),
                     kf(a + 45, hero_p, -1.3, "celebrate", "panic"),
                     kf(b, hero_p, -1.3, "idle", "panic")],
        },
        "fx": onion(a, b, 4.9, 1.75, -3.4, 1.0, tag="bonion")
              + gas(a, b, 5.35, 2.9, -2.6, tag="bgas", n=5, rise=2.2,
                    spread=0.5)
              + tears(a, b, 6.05, 5.2, -2.35, tag="btear"),
    })

    # ---- PANIC (b6): tears flood, hero hops/celebrates in place, dad
    # clear of the wings at right, onion foreground low.
    a, b = B["b6"] - 1, B["b6b"] - 1
    out.append({
        "id": "panic", "location": "classroom",
        "boardText": ["CHOP = BROKEN CELLS", "GAS FLOATS UP",
                      "TEARS WASH IT AWAY"],
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [
            lambda x, y: close_up(x, y, [-1.4, 0, 0.6], scale=1.35,
                                  dist=8.2, fov=42),
            lambda x, y: medium(x, y, [0.9, 0, -0.4], dist=14.5),
            lambda x, y: shot(x, y, [-1.4, 5.6, 11], [-1.4, 5.3, 9.8],
                              [-0.6, 4.2, 0], [-0.6, 4.2, 0], 48),
        ], target_sec=1.9),
        "characters": {
            "hero": [kf(a, [-1.4, 0, 0.6], 0.15, "celebrate", "panic"),
                     kf(a + 28, [-1.55, 0.8, 0.6], 0.15, "jump", "panic",
                        rz=0.13),
                     kf(a + 42, [-1.7, 0, 0.6], 0.15, "idle", "panic"),
                     kf(a + 66, [-1.7, 0, 0.6], 0.3, "point", "panic"),
                     kf(b, [-1.7, 0, 0.6], 0.15, "celebrate", "panic")],
            "dad": [kf(a, [4.3, 0, -2.2], -0.5, "point", "shocked"),
                    kf(a + 48, [4.3, 0, -2.2], -0.5, "celebrate", "panic"),
                    kf(b, [4.3, 0, -2.2], -0.5, "point", "panic")],
        },
        "fx": onion(a, b, 1.1, 2.5, 1.7, 1.05, tag="ponion")
              + gas(a, b, 0.2, 3.6, 1.8, tag="pgas", n=6, rise=2.6,
                    spread=0.8)
              + tears(a, b, -1.45, 5.2, 1.45, tag="ptear")
              + tears(a, b, 4.3, 5.25, -1.35, tag="pdtear"),
    })

    # ---- GOGGLES (b6b): hero wears goggles for the WHOLE goggles line,
    # calm and smug; dad (no goggles) accepts the tears. Off after.
    a, b = B["b6b"] - 1, B["b7"] - 1
    hero_p = [-1.6, 0, 0.6]
    out.append({
        "id": "goggles", "location": "classroom",
        "boardText": ["CHOP = BROKEN CELLS", "GAS FLOATS UP",
                      "TEARS WASH IT AWAY"],
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 52, [-1.6, 5.9, 8.4], [-1.6, 5.7, 7.4],
                 [-1.6, 5.1, 0.6], [-1.6, 5.1, 0.6], 42),
            shot(a + 52, b, [0.8, 5.8, 14.5], [0.8, 5.5, 13.3],
                 [0.8, 4.4, -0.4], [0.8, 4.4, -0.4], 50),
        ],
        "characters": {
            "hero": [kf(a, hero_p, 0.1, "point", "cool"),
                     kf(a + 34, hero_p, 0.1, "celebrate", "cool"),
                     kf(a + 66, hero_p, 0.25, "point", "smile"),
                     kf(b, hero_p, 0.1, "celebrate", "cool")],
            "dad": [kf(a, [4.3, 0, -2.2], -0.5, "celebrate", "panic"),
                    kf(a + 44, [4.3, 0, -2.2], -0.5, "idle", "panic"),
                    kf(b, [4.3, 0, -2.2], -0.5, "point", "panic")],
        },
        "fx": goggles(a, b, hero_p)
              + onion(a, b, 1.0, 2.45, 1.8, 1.05, tag="gonion")
              + gas(a, b, 0.3, 3.5, 1.9, tag="ggas", n=6, rise=2.8,
                    spread=0.9)
              + tears(a, b, 4.3, 5.25, -1.35, tag="gdtear"),
    })

    # ---- CHEFS (b7): dad the chef, pan in hand, crying over dinner;
    # hero laughs. Kitchen, onion on slab, gas up.
    a, b = B["b7"] - 1, B["b7b"] - 1
    out.append({
        "id": "chefs", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 45, [0.3, 5.8, 16], [0.3, 5.5, 14.8],
                 [0.3, 4.4, -0.2], [0.3, 4.4, -0.2], 50),
            shot(a + 45, b, [3.5, 5.8, 10.2], [3.5, 5.5, 9.2],
                 [3.1, 4.5, 0.2], [3.1, 4.5, 0.2], 46),
        ],
        "characters": {
            "hero": [kf(a, [-2.8, 0, 0.6], 0.3, "celebrate", "laugh"),
                     kf(a + 30, [-2.8, 0, 0.6], 0.3, "dance", "laugh"),
                     kf(b, [-2.8, 0, 0.6], 0.3, "point", "laugh")],
            "dad": [kf(a, [3.55, 0, 0.7], -0.35, "point", "panic", "pan"),
                    kf(a + 40, [3.55, 0, 0.7], -0.35, "idle", "panic",
                       "pan"),
                    kf(b, [3.55, 0, 0.7], -0.35, "point", "panic", "pan")],
        },
        "fx": [_fx("chef-slab", "box", a, b, [0.6, 2.05, 0.4],
                   size=[4.6, 0.35, 2.8], color="#B45309"),
               _fx("chef-front", "box", a, b, [0.6, 0.95, 0.4],
                   size=[4.6, 1.9, 2.6], color="#92400E")]
              + onion(a, b, 0.6, 3.35, 0.4, 1.1, tag="cheonion")
              + gas(a, b, 0.9, 4.4, 1.0, tag="chgas", n=6, rise=2.6,
                    spread=0.9)
              + tears(a, b, 3.55, 5.25, 1.55, tag="chdtear"),
    })

    # ---- DEFENSE (b7b): onion centre stage, gas bursts outward, both
    # recoil-hop away and land planted.
    a, b = B["b7b"] - 1, B["b8"] - 1
    out.append({
        "id": "defense", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": cover(a, b, [
            lambda x, y: shot(x, y, [0.6, 5.6, 14.5], [0.6, 5.3, 13.3],
                              [0.6, 4.2, -0.4], [0.6, 4.2, -0.4], 48),
            lambda x, y: medium(x, y, [0.4, 0, -0.2], dist=16.5),
            lambda x, y: close_up(x, y, [-3.0, 0, 0.6], scale=1.35,
                                  dist=7.5, fov=42),
        ], target_sec=1.9),
        "characters": {
            "hero": [kf(a, [-2.6, 0, 0.6], 0.35, "point", "shocked"),
                     kf(a + 30, [-3.1, 0.85, 0.6], 0.35, "jump", "panic",
                        rz=0.15),
                     kf(a + 45, [-3.5, 0, 0.6], 0.35, "idle", "panic"),
                     kf(a + 75, [-3.5, 0, 0.6], 0.35, "celebrate", "panic"),
                     kf(b, [-3.5, 0, 0.6], 0.35, "point", "shocked")],
            "dad": [kf(a, [3.8, 0, 0.6], -0.4, "point", "shocked"),
                    kf(a + 34, [4.3, 0.7, 0.6], -0.4, "jump", "panic",
                       rz=-0.12),
                    kf(a + 49, [4.7, 0, 0.6], -0.4, "idle", "panic"),
                    kf(b, [4.7, 0, 0.6], -0.4, "celebrate", "panic")],
        },
        "fx": onion(a, b, 0.6, 3.6, -0.4, 1.35, tag="donion")
              + burst(a + 24, 0.6, 4.6, 0.6, "dburst-", b, n=7)
              + gas(a, b, 0.6, 4.6, 0.6, tag="dgas", n=7, rise=3.0,
                    spread=1.6)
              + tears(a, b, -3.2, 5.2, 1.45, tag="dtear"),
    })

    # ---- CHILL (b8): open fridge fx, onion on the shelf inside, frost
    # sparkles + cold mist sinking, hero shivering, gas barely rising.
    a, b = B["b8"] - 1, B["b9"] - 1
    fridge = [
        _fx("fridge-body", "box", a, b, [2.7, 3.9, -2.1],
            size=[3.6, 7.8, 2.2], color="#E0F2FE", roughness=0.35),
        _fx("fridge-inner", "box", a, b, [2.7, 3.9, -0.95],
            size=[3.0, 7.0, 0.18], color="#7DD3FC",
            emissive="#38BDF8", emissiveIntensity=0.35),
        _fx("fridge-door", "box", a, b, [5.15, 3.9, 0.15],
            size=[3.3, 7.6, 0.28], color="#F0F9FF", rotation=[0, -0.85, 0]),
        _fx("fridge-handle", "box", a, b, [4.15, 4.6, 1.15],
            size=[0.18, 2.2, 0.18], color="#94A3B8"),
    ]
    for i, y in enumerate([2.2, 4.9, 6.6]):
        fridge.append(_fx(f"shelf{i}", "box", a, b, [2.7, y, -0.55],
                          size=[3.0, 0.16, 1.1], color="#F8FAFC"))
    frost = []
    for i, (dx, dy) in enumerate([(-1.3, 1.5), (0.1, 1.9), (1.35, 1.2),
                                  (-1.5, -0.4), (1.5, -0.7), (-0.7, -1.7),
                                  (0.9, -1.9), (0.0, 0.4)]):
        frost.append(_fx(f"frost{i}", "sphere", a, b,
                         [2.7 + dx, 4.1 + dy, 0.75], radius=0.17,
                         color="#FFFFFF", emissive="#BAE6FD",
                         emissiveIntensity=1.0))
    mist = gas(a, b, 2.7, 5.6, 0.9, tag="mist", n=5, rise=-2.6, spread=1.6,
               color="#BAE6FD")
    out.append({
        "id": "chill", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 44, [2.2, 5.4, 11.5], [2.2, 5.1, 10.4],
                 [2.0, 4.2, -1.2], [2.0, 4.2, -1.2], 48),
            shot(a + 44, b, [0.55, 5.6, 15], [0.55, 5.3, 13.8],
                 [0.55, 4.3, -0.6], [0.55, 4.3, -0.6], 50),
        ],
        "characters": {
            "hero": [kf(a, [-2.65, 0, 0.6], 0.95, "point", "smile", rz=0.05),
                     kf(a + 14, [-2.65, 0, 0.6], 0.95, "idle", "shocked",
                        rz=-0.05),
                     kf(a + 28, [-2.65, 0, 0.6], 0.95, "point", "smile",
                        rz=0.05),
                     kf(a + 42, [-2.65, 0, 0.6], 0.95, "celebrate", "smile",
                        rz=-0.04),
                     kf(b, [-2.65, 0, 0.6], 0.95, "point", "cool")],
            "dad": [kf(a, [7.0, 0, 0.8], -0.5, "idle", "smile"),
                    kf(a + 40, [7.0, 0, 0.8], -0.5, "point", "smile"),
                    kf(b, [7.0, 0, 0.8], -0.5, "celebrate", "smile")],
        },
        "fx": fridge + frost + mist
              + onion(a, b, 2.7, 3.85, -0.15, 1.05, tag="fridgeonion")
              + gas(a, b, 2.7, 5.0, 0.7, tag="slowgas", n=3, rise=0.9,
                    spread=0.5),
    })

    # ---- WATER (b9): sink + tall faucet, thick animated stream with
    # falling droplets and splash, cleaver chopping the onion beside the
    # stream, hero calm, NO goggles, NO tears.
    a, b = B["b9"] - 1, B["b10"] - 1
    chops = [a + 18, a + 46]
    drops = []
    for i in range(6):
        kfs = []
        f = a - i * 4
        while f < b:
            kfs.append({"frame": max(a, f), "position": [3.55, 6.1, -0.5]})
            kfs.append({"frame": min(b, f + 13),
                        "position": [3.55, 2.75, -0.5]})
            f += 13
            if f < b:
                kfs.append({"frame": min(b, f + 1),
                            "position": [3.55, 6.1, -0.5]})
                f += 1
        drops.append({"id": f"drop{i}", "shape": "sphere", "radius": 0.17,
                      "color": "#7DD3FC", "emissive": "#0EA5E9",
                      "emissiveIntensity": 0.5, "keyframes": kfs})
    splash = []
    for i, dx in enumerate([-0.55, -0.2, 0.25, 0.6]):
        kfs = []
        f = a - i * 5
        while f < b:
            kfs.append({"frame": max(a, f),
                        "position": [3.55 + dx, 2.7, -0.4]})
            kfs.append({"frame": min(b, f + 11),
                        "position": [3.55 + dx * 1.5, 3.35, -0.3]})
            f += 11
            if f < b:
                kfs.append({"frame": min(b, f + 1),
                            "position": [3.55 + dx, 2.7, -0.4]})
                f += 1
        splash.append({"id": f"splash{i}", "shape": "sphere", "radius": 0.2,
                       "color": "#BAE6FD", "opacity": 0.85, "keyframes": kfs})
    sink = [
        _fx("counter", "box", a, b, [2.6, 2.05, -0.9],
            size=[6.2, 0.4, 3.4], color="#64748B"),
        _fx("counter-front", "box", a, b, [2.6, 0.95, -0.9],
            size=[6.2, 1.9, 3.2], color="#F1F5F9"),
        _fx("basin", "box", a, b, [3.55, 2.32, -0.5],
            size=[2.3, 0.3, 2.0], color="#334155"),
        _fx("faucet-up", "box", a, b, [4.55, 4.6, -1.5],
            size=[0.38, 4.6, 0.38], color="#9CA3AF", roughness=0.25),
        _fx("faucet-arm", "box", a, b, [4.05, 6.85, -1.0],
            size=[1.4, 0.36, 0.36], color="#9CA3AF", roughness=0.25,
            rotation=[0, 0.6, 0]),
        _fx("faucet-spout", "box", a, b, [3.55, 6.45, -0.5],
            size=[0.42, 0.8, 0.42], color="#6B7280", roughness=0.25),
        _fx("stream", "box", a, b, [3.55, 4.45, -0.5],
            size=[0.62, 3.4, 0.62], color="#38BDF8", opacity=0.6,
            emissive="#0EA5E9", emissiveIntensity=0.45),
        _fx("water-board", "box", a, b, [0.9, 2.42, -0.5],
            size=[3.0, 0.3, 2.4], color="#B45309"),
    ]
    halves = (onion_half(a, b, 0, 0, -0.5, 0.9, "whalfL",
                         [(a, 0.55, 3.45), (chops[0], 0.3, 3.5),
                          (chops[1], 0.05, 3.45), (b, -0.05, 3.45)])
              + onion_half(a, b, 0, 0, -0.5, 0.9, "whalfR",
                           [(a, 1.25, 3.45), (chops[0], 1.5, 3.5),
                            (chops[1], 1.75, 3.45), (b, 1.85, 3.45)]))
    out.append({
        "id": "water", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 48, [2.2, 5.6, 12], [2.2, 5.3, 10.9],
                 [2.0, 4.3, -0.7], [2.0, 4.3, -0.7], 48),
            shot(a + 48, b, [0.4, 5.6, 15], [0.4, 5.3, 13.8],
                 [0.4, 4.3, -0.5], [0.4, 4.3, -0.5], 50),
        ],
        "characters": {
            "hero": [kf(a, [-2.65, 0, 0.6], 0.95, "point", "smile"),
                     kf(a + 36, [-2.65, 0, 0.6], 0.95, "celebrate", "cool"),
                     kf(b, [-2.65, 0, 0.6], 0.95, "point", "smile")],
            "dad": [kf(a, [6.9, 0, 0.6], -0.5, "point", "smile"),
                    kf(a + 42, [6.9, 0, 0.6], -0.5, "celebrate", "smile"),
                    kf(b, [6.9, 0, 0.6], -0.5, "idle", "smile")],
        },
        "fx": sink + drops + splash + halves
              + cleaver(a, b, 0.9, 0.35, chops, tag="wknife", top=6.1,
                        bottom=3.95, w=1.8),
    })

    # ---- LOOP (b10+b11): recoil hop LANDS planted into the exact frame-1
    # pose; camera settles on the exact frame-1 framing; bubble returns.
    a, b = B["b10"] - 1, END
    land = b - 42
    out.append({
        "id": "loop", "location": "kitchen", "variant": "blue",
        "startFrame": a, "endFrame": b,
        "cameraShots": [
            shot(a, a + 62, [0.4, 5.2, 14.5], [0.3, 5.3, 12.5],
                 [0.2, 4.3, 0], [0.1, 4.6, 0.4], 50),
            shot(a + 62, land + 8, [0.3, 5.3, 12.5], CAM1_POS,
                 [0.1, 4.6, 0.4], CAM1_TGT, 42),
            shot(land + 8, b, CAM1_POS, CAM1_POS, CAM1_TGT, CAM1_TGT, 42),
        ],
        "characters": {
            "hero": [kf(a, [-2.45, 0, 0.4], 0.3, "point", "shocked"),
                     kf(a + 34, [-2.45, 0, 0.4], 0.3, "celebrate", "panic"),
                     kf(a + 62, [-2.25, 0.8, 0.55], 0.25, "jump", "panic",
                        rz=0.13),
                     kf(a + 78, [-2.0, 0, 0.65], 0.2, "idle", "panic"),
                     kf(land - 16, [-1.7, 0.85, 0.72], HOOK_RY, "jump",
                        "shocked", rz=-0.1),
                     kf(land, HOOK_HERO, HOOK_RY, "idle", "shocked",
                        bubble="CHEMICAL ATTACK!"),
                     kf(b, HOOK_HERO, HOOK_RY, "idle", "shocked",
                        bubble="CHEMICAL ATTACK!")],
            "dad": hold(a, b, OFF, 0, "idle", "shocked"),
        },
        "fx": onion(a, b, *HOOK_ONION, HOOK_ONION_R, tag="looponion")
              + gas(a, b, 0.25, 4.85, 1.55, tag="loopgas", n=5, rise=1.55,
                    spread=0.55)
              + tears(a, a + 78, -2.72, 5.2, 1.25, tag="looptear1")
              + tears(a + 78, land, -2.15, 5.2, 1.5, tag="looptear1b")
              + tears(land, b, HOOK_HERO[0], 5.2, HOOK_HERO[2] + 0.85,
                      tag="looptear2"),
    })
    return out
