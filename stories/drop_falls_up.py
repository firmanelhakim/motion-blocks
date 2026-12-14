"""WHY THIS TOWN'S SPACE PROGRAM COSTS $0
One Strange Rule batch A, script 5. Lead: R6 teen_girl engineer (teal/auburn).
Fix round 1: mug rockets + shatters into shards inside ~15 frames, catch-net
is a tilted grid with big caught items, strapped keys clear of the shop sign,
rocket has nose/fins/windows with kid laughing clear, capsule high in space
with whole Earth below and no ground-contact read. Loop mirrors hook."""
from shorts.scene import HALF, OFF, cover as _cover, face, hold, kf, shot  # noqa: F401

def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=2.0)


TITLE = "WHY THIS TOWN'S SPACE PROGRAM COSTS $0"

BEATS = [
    {"id": "b1", "text": "She dropped a coffee mug, and it shattered into the ceiling.", "pause": 0.08},
    {"id": "b2", "text": "In this world, anything you let go falls upward into the sky.", "pause": 0.08},
    {"id": "b3", "text": "And one broke engineer promised orbit with zero funding.", "pause": 0.08},
    {"id": "b4", "text": "Streets need overhead catch-nets for dropped phones.", "pause": 0.08},
    {"id": "b5", "text": "People strap their keys to their wrists.", "pause": 0.08},
    {"id": "b6", "text": "A dropped wrench becomes an upward missile.", "pause": 0.08},
    {"id": "b7", "text": "When the town tried building a rocket, everyone laughed.", "pause": 0.08},
    {"id": "b8", "text": "They could not afford a single drop of fuel.", "pause": 0.10},
    {"id": "b9", "text": "So she threw away the engines and built a tiny capsule.", "pause": 0.08},
    {"id": "b10", "text": "She climbed inside, holding one release handle.", "pause": 0.08},
    {"id": "b11", "text": "Then she simply let go, dropping herself into orbit.", "pause": 0.08},
    {"id": "b12", "text": "Free launch. Zero fuel. Straight into space.", "pause": 0.12},
    {"id": "b13", "text": "Because where dropped things fall up, one slip means...", "pause": 0.30},
]

MUSIC = {"file": "music/solar-drift.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b11", "b12.end")]}
SFX = [("b1+0.6", "pop", {"f": 800}), ("b4", "pop", {"f": 550}), ("b6", "whoosh"),
       ("b7+0.8", "laugh"), ("b11", "riser", {"dur": 1.8}), ("b12", "reveal"),
       ("b13+0.5", "twist")]

CAST = {
    "engineer": {"extends": "teen_girl", "hair": {"style": "ponytail", "color": "auburn"},
                 "top": {"style": "jacket", "color": "teal", "secondary": "yellow"},
                 "bottom": {"style": "jeans", "color": "darkDenim"},
                 "accessories": ["glasses"]},
    "barista": {"extends": "real_mom", "hair": {"style": "bun", "color": "black"},
                "top": {"style": "blouse", "color": "cream", "secondary": "teal"}},
    "mechanic": {"extends": "builderman", "hair": {"style": "buzz", "color": "darkBrown"},
                 "top": {"style": "plaid", "color": "orange", "secondary": "charcoal"}},
    "kid": {"extends": "kid_boy", "hair": {"style": "messyFringe", "color": "ginger"},
            "top": {"style": "hoodie", "color": "green", "secondary": "white"}, "scale": 0.85},
    "cat": {"kit": "cat"},
}


def box(fid, a, b, pos, size, color, pos2=None, opacity=None, emissive=None,
        kfs=None, rotation=None):
    d = {"id": fid, "shape": "box", "size": size, "color": color,
         "keyframes": kfs or [{"frame": a, "position": pos},
                              {"frame": b, "position": pos2 or pos}]}
    if opacity is not None:
        d["opacity"] = opacity
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.8
    if rotation:
        d["rotation"] = rotation
    return d


def cam(a, b, cx=0, dist=16, ty=3.8):
    return shot(a, b, [cx, 6.6, dist + 9], [cx, 6.3, dist + 7.5], [cx, ty, 0], [cx, ty, 0], 54)


def capsule(a, b, x, y0, y1, z=-1.5):
    """Pod: white body, glass dome, orange stripe, porthole, fins, legs.
    y0/y1 = base height at start/end (whole pod rises y0 -> y1)."""
    def K(dy):
        return [{"frame": a, "position": [x, y0 + dy, z]},
                {"frame": b, "position": [x, y1 + dy, z]}]
    return [
        box("pod-body", a, b, [x, y0 + 1.7, z], [3.0, 3.0, 3.0], "#E5E7EB",
            kfs=K(1.7)),
        {"id": "pod-dome", "shape": "dome", "radius": 1.65, "color": "#38BDF8",
         "opacity": 0.95, "keyframes": K(3.2)},
        box("pod-stripe", a, b, [x, y0 + 0.55, z], [3.25, 0.8, 3.25], "#F97316",
            kfs=K(0.55)),
        {"id": "pod-window", "shape": "sphere", "radius": 0.58, "color": "#7DD3FC",
         "emissive": "#38BDF8", "emissiveIntensity": 0.5,
         "keyframes": [{"frame": a, "position": [x, y0 + 2.35, z + 1.45]},
                       {"frame": b, "position": [x, y1 + 2.35, z + 1.45]}]},
        box("pod-fin-l", a, b, [x - 1.85, y0 + 0.85, z], [0.35, 1.9, 1.6], "#F97316",
            rotation=[0, 0, 0.45],
            kfs=[{"frame": a, "position": [x - 1.85, y0 + 0.85, z]},
                 {"frame": b, "position": [x - 1.85, y1 + 0.85, z]}]),
        box("pod-fin-r", a, b, [x + 1.85, y0 + 0.85, z], [0.35, 1.9, 1.6], "#F97316",
            rotation=[0, 0, -0.45],
            kfs=[{"frame": a, "position": [x + 1.85, y0 + 0.85, z]},
                 {"frame": b, "position": [x + 1.85, y1 + 0.85, z]}]),
    ]


def hook_scene(sid, start, end):
    """Mug leaves her hand, rockets to the ceiling in ~15 frames and
    shatters into shards that spread across the ceiling. Reused for loop."""
    mug = [[-1.95, 3.9, 0.8], [-1.95, 3.45, 0.8], [-1.95, 8.65, 0.8],
           [-9.5, 11.2, 0.8]]
    mug_f = [start, start + 5, start + 15, start + 19]
    shards = [  # (size, color, spread pos, rotation)
        ([0.85, 0.5, 0.7], "#EF4444", [-3.7, 8.9, 0.8], [0.4, 0.2, 0.7]),
        ([0.7, 0.45, 0.6], "#FCA5A5", [-2.9, 9.35, 0.7], [-0.5, 0.4, -0.6]),
        ([0.75, 0.5, 0.65], "#EF4444", [-1.95, 9.15, 0.9], [0.2, -0.3, 0.9]),
        ([0.65, 0.4, 0.55], "#F8FAFC", [-1.1, 9.4, 0.7], [0.6, 0.5, -0.4]),
        ([0.8, 0.5, 0.7], "#FCA5A5", [-0.25, 8.85, 0.8], [-0.3, 0.1, 0.5]),
        ([0.55, 0.38, 0.5], "#92400E", [-2.45, 8.45, 1.0], [0.5, -0.4, 0.3]),
        ([0.5, 0.35, 0.45], "#92400E", [-1.45, 8.5, 1.0], [-0.4, 0.3, -0.7]),
    ]
    fx = [box("mug", start, end, mug[0], [1.35, 1.45, 1.35], "#EF4444",
              kfs=[{"frame": f, "position": p} for f, p in zip(mug_f, mug)]
                  + [{"frame": end, "position": mug[-1]}]),
          box("mug-handle", start, end, [-1.1, 3.9, 0.8], [0.35, 0.85, 0.35],
              "#B91C1C",
              kfs=[{"frame": f, "position": [p[0] + 0.85, p[1], p[2]]}
                   for f, p in zip(mug_f, mug)]
                  + [{"frame": end, "position": [-8.65, 11.2, 0.8]}]),
          box("coffee", start, end, [-1.95, 4.68, 0.8], [1.15, 0.14, 1.15],
              "#92400E",
              kfs=[{"frame": start, "position": [-1.95, 4.68, 0.8]},
                   {"frame": start + 5, "position": [-1.95, 4.23, 0.8]},
                   {"frame": start + 15, "position": [-1.95, 9.43, 0.8]},
                   {"frame": end, "position": [-9.5, 11.2, 0.8]}])]
    for i, (size, color, spread, rot) in enumerate(shards):
        fx.append(box(f"shard{i}", start, end, mug[0], size, color, rotation=rot,
                      kfs=[{"frame": start, "position": mug[0]},
                           {"frame": start + 5, "position": mug[1]},
                           {"frame": start + 15, "position": mug[2]},
                           {"frame": start + 38, "position": spread},
                           {"frame": end,
                            "position": [spread[0], spread[1] + 0.35, spread[2]]}]))
    return {
        "id": sid, "location": "kitchen", "variant": "blue",
        "startFrame": start, "endFrame": end,
        "cameraShots": cover(start, end, [lambda a, b: cam(a, b, -0.3, 14, 4.3)]),
        "characters": {
            "barista": [kf(start, [-3.4, 0, 0.7], 0.4, "point", "shocked"),
                        kf(start + 20, [-3.4, 0, 0.7], 0.3, "jump", "panic"),
                        kf(end, [-3.4, 0, 0.7], 0.3, "jump", "panic")],
            "engineer": hold(start, end, [2.9, 0, 0.7], -0.4, "point", "shocked"),
        },
        "fx": fx,
    }


def scenes(T):
    B, END = T.B, T.END
    S2, S3, S4 = B["b3"] - 1, B["b4"] - 1, B["b5"] - 1
    S5, S6, S7 = B["b6"] - 1, B["b7"] - 1, B["b9"] - 1
    S8, S9, S10 = B["b10"] - 1, B["b11"] - 1, B["b13"] - 1
    return [
        hook_scene("hook", 0, S2),
        {   # engineer promise, bubble $0, phone rises past the cat
            "id": "promise", "location": "crossroads", "startFrame": S2, "endFrame": S3,
            "cameraShots": cover(S2, S3, [lambda a, b: cam(a, b, 0, 17, 4.0)]),
            "characters": {
                "engineer": [kf(S2, [-3.2, 0, 0.7], 0.4, "point", "cool", bubble="Orbit. $0."),
                             kf(S3, [-3.2, 0, 0.7], 0.4, "celebrate", "cool")],
                "kid": hold(S2, S3, [2.6, 0, 0.7], -0.4, "jump", "shocked"),
                "cat": hold(S2, S3, [5.7, 0, -2.6], -0.5, "idle", "smile"),
            },
            "fx": [box("phone", S2, S3, [1.5, 3.6, 0.7], [0.85, 1.55, 0.28], "#111827",
                       pos2=[1.5, 9.2, 0.7]),
                   box("phone-screen", S2, S3, [1.5, 3.6, 0.87], [0.68, 1.32, 0.06],
                       "#A5F3FC", emissive="#22D3EE", pos2=[1.5, 9.2, 0.87])],
        },
        {   # catch-net: tilted grid overhead, big phone + keys caught in it
            "id": "nets", "location": "crossroads", "startFrame": S3, "endFrame": S4,
            "cameraShots": cover(S3, S4, [lambda a, b: cam(a, b, 0.8, 17, 5.0)]),
            "characters": {
                "engineer": hold(S3, S4, [-3.9, 0, 0.7], 0.4, "point", "smile"),
                "kid": hold(S3, S4, [3.7, 0, 0.7], -0.3, "jump", "shocked"),
            },
            "fx": (
                # bars along X, stepping down toward camera (tilted net)
                [box(f"net-x{i}", S3, S4, [0, 8.9 - i * 0.45, -3.2 + i * 1.2],
                     [13.2, 0.16, 0.16], "#F59E0B", emissive="#D97706")
                 for i in range(5)]
                # bars along Z, tilted to match
                + [box(f"net-z{i}", S3, S4, [-6 + i * 1.5, 8.0, -0.8],
                       [0.16, 0.16, 5.9], "#F59E0B", emissive="#D97706",
                       rotation=[0.36, 0, 0])
                   for i in range(9)]
                + [box("pole-l", S3, S4, [-6.6, 4.2, -0.8], [0.42, 8.4, 0.42], "#374151"),
                   box("pole-r", S3, S4, [6.6, 4.2, -0.8], [0.42, 8.4, 0.42], "#374151"),
                   # caught phone, big, lying in the net tilt
                   box("caught-phone", S3, S4, [2.7, 7.15, 0.7], [1.05, 1.95, 0.3],
                       "#111827", rotation=[0.36, 0, 0.15]),
                   box("caught-screen", S3, S4, [2.7, 7.32, 0.88], [0.85, 1.7, 0.08],
                       "#A5F3FC", emissive="#22D3EE", rotation=[0.36, 0, 0.15]),
                   # caught keys + ring
                   box("caught-keys", S3, S4, [-2.5, 7.5, -0.1], [0.95, 0.95, 0.28],
                       "#EAB308", emissive="#CA8A04", rotation=[0.36, 0, -0.2]),
                   {"id": "caught-ring", "shape": "ring", "radius": 0.48, "tube": 0.1,
                    "color": "#FACC15", "emissive": "#CA8A04", "emissiveIntensity": 0.6,
                    "rotation": [0.36, 0, 0],
                    "keyframes": [{"frame": S3, "position": [-2.5, 8.25, -0.35]},
                                  {"frame": S4, "position": [-2.5, 8.25, -0.35]}]},
                   box("caught-mug", S3, S4, [-4.7, 7.9, -1.7], [1.0, 1.05, 1.0],
                       "#EF4444", rotation=[0.36, 0, 0.3]),
                   box("caught-wrench", S3, S4, [4.9, 7.7, -1.4], [0.4, 1.7, 0.4],
                       "#9CA3AF", rotation=[0.36, 0, 0.8])]
            ),
        },
        {   # keys strapped to wrist, on the street (no shop sign behind)
            "id": "keys", "location": "street", "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, 0.2, 14, 3.8)]),
            "characters": {
                "kid": [kf(S4, [-2.3, 0, 0.7], 0.3, "wave", "smile", bubble="Strapped!"),
                        kf(S5, [-2.3, 0, 0.7], 0.3, "wave", "smile", bubble="Strapped!")],
                "barista": hold(S4, S5, [2.9, 0, 0.7], -0.4, "point", "smile"),
            },
            "fx": [box("wrist-band", S4, S5, [-3.92, 3.55, 0.7], [0.8, 0.38, 0.8],
                       "#DC2626", emissive="#991B1B"),
                   box("strap", S4, S5, [-4.0, 3.92, 0.7], [0.18, 0.65, 0.18],
                       "#DC2626", rotation=[0, 0, 0.25]),
                   box("keys", S4, S5, [-4.1, 4.48, 0.7], [0.9, 0.9, 0.3], "#EAB308",
                       emissive="#CA8A04", rotation=[0, 0, 0.2]),
                   {"id": "key-ring", "shape": "ring", "radius": 0.42, "tube": 0.09,
                    "color": "#FACC15", "emissive": "#CA8A04", "emissiveIntensity": 0.6,
                    "keyframes": [{"frame": S4, "position": [-4.04, 4.05, 0.7]},
                                  {"frame": S5, "position": [-4.04, 4.05, 0.7]}]}],
        },
        {   # wrench missile
            "id": "wrench", "location": "shop", "startFrame": S5, "endFrame": S6,
            "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, 0, 15, 4.4)]),
            "characters": {
                "mechanic": [kf(S5, [-3.6, 0, 0.7], 0.4, "point", "panic"),
                             kf(S6, [-3.6, 0, 0.7], 0.4, "jump", "panic")],
                "kid": hold(S5, S6, [3.2, 0, 0.7], -0.4, "jump", "shocked"),
            },
            "fx": [box("wrench", S5, S6, [-2.3, 3.6, 0.7], [0.5, 2.0, 0.5], "#9CA3AF",
                       rotation=[0, 0, 0.5],
                       kfs=[{"frame": S5, "position": [-2.3, 3.6, 0.7]},
                            {"frame": S5 + 14, "position": [-2.0, 3.2, 0.7]},
                            {"frame": S6, "position": [-0.4, 10.8, -0.6]}]),
                   box("wrench-head", S5, S6, [-2.75, 4.5, 0.7], [0.85, 0.7, 0.55],
                       "#6B7280", rotation=[0, 0, 0.5],
                       kfs=[{"frame": S5, "position": [-2.75, 4.5, 0.7]},
                            {"frame": S5 + 14, "position": [-2.45, 4.1, 0.7]},
                            {"frame": S6, "position": [-0.85, 11.7, -0.6]}])],
        },
        {   # rocket laugh: proper rocket centre, kid laughing clear at right
            "id": "rocket", "location": "playground", "startFrame": S6, "endFrame": S7,
            "cameraShots": cover(S6, S7, [lambda a, b: cam(a, b, 0, 17, 4.2)]),
            "characters": {
                "engineer": [kf(S6, [-4.8, 0, 0.7], 0.5, "point", "deadpan", bubble="Fuel: $0"),
                             kf(S7, [-4.8, 0, 0.7], 0.5, "idle", "deadpan")],
                "kid": hold(S6, S7, [4.9, 0, 0.7], -0.4, "dance", "laugh"),
            },
            "fx": [box("rocket-body", S6, S7, [0.2, 3.6, -1.2], [2.6, 5.8, 2.6], "#E5E7EB"),
                   {"id": "rocket-nose", "shape": "dome", "radius": 1.42, "color": "#EF4444",
                    "keyframes": [{"frame": S6, "position": [0.2, 6.5, -1.2]},
                                  {"frame": S7, "position": [0.2, 6.5, -1.2]}]},
                   box("rocket-stripe", S6, S7, [0.2, 1.5, -1.2], [2.85, 0.85, 2.85], "#2563EB"),
                   {"id": "rocket-window", "shape": "sphere", "radius": 0.62,
                    "color": "#7DD3FC", "emissive": "#38BDF8", "emissiveIntensity": 0.5,
                    "keyframes": [{"frame": S6, "position": [0.2, 5.1, 0.15]},
                                  {"frame": S7, "position": [0.2, 5.1, 0.15]}]},
                   {"id": "rocket-window2", "shape": "sphere", "radius": 0.45,
                    "color": "#7DD3FC", "emissive": "#38BDF8", "emissiveIntensity": 0.5,
                    "keyframes": [{"frame": S6, "position": [0.2, 3.7, 0.15]},
                                  {"frame": S7, "position": [0.2, 3.7, 0.15]}]},
                   box("rocket-fin-l", S6, S7, [-1.55, 1.15, -1.2], [0.4, 2.6, 1.9],
                       "#EF4444", rotation=[0, 0, 0.42]),
                   box("rocket-fin-r", S6, S7, [1.95, 1.15, -1.2], [0.4, 2.6, 1.9],
                       "#EF4444", rotation=[0, 0, -0.42]),
                   box("rocket-leg-l", S6, S7, [-0.9, 0.35, -1.2], [0.45, 0.7, 0.45], "#374151"),
                   box("rocket-leg-r", S6, S7, [1.3, 0.35, -1.2], [0.45, 0.7, 0.45], "#374151")],
        },
        {   # capsule built, no engines
            "id": "capsule", "location": "house", "variant": "green",
            "startFrame": S7, "endFrame": S8,
            "cameraShots": cover(S7, S8, [lambda a, b: cam(a, b, 0, 17, 4.0)]),
            "characters": {
                "engineer": [kf(S7, [-4.6, 0, 0.7], 0.5, "point", "cool", bubble="No engines."),
                             kf(S8, [-4.6, 0, 0.7], 0.5, "celebrate", "cool")],
                "kid": hold(S7, S8, [4.6, 0, 0.7], -0.5, "jump", "shocked"),
            },
            "fx": capsule(S7, S8, 0, 0, 0),
        },
        {   # climbs inside / holding handle: engineer in pod, tether box
            "id": "inside", "location": "house", "variant": "green",
            "startFrame": S8, "endFrame": S9,
            "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, 0, 17, 4.2)]),
            "characters": {
                "engineer": [kf(S8, [0, 0.9, -0.6], 0, "idle", "cool", bubble="Ready..."),
                             kf(S9, [0, 0.9, -0.6], 0, "point", "cool")],
                "kid": hold(S8, S9, [5.0, 0, 0.7], -0.5, "wave", "smile"),
                "cat": hold(S8, S9, [-4.9, 0, 1.6], 0.5, "idle", "smile"),
            },
            "fx": capsule(S8, S9, 0, 0, 0) + [
                box("tether", S8, S9, [2.3, 1.2, -0.6], [2.7, 0.22, 0.22], "#111827"),
                box("handle", S8, S9, [1.05, 2.6, -0.4], [0.28, 1.1, 0.28], "#DC2626",
                    rotation=[0, 0, -0.4])],
        },
        {   # PAYOFF: capsule high in space, whole Earth below-right,
            # moon whole upper-left, no ground contact
            "id": "orbit", "location": "space", "skyColor": "#020617",
            "startFrame": S9, "endFrame": S10,
            "cameraShots": cover(S9, S10, [lambda a, b: shot(
                a, b, [0.2, 10.0, 19.5], [0.2, 10.6, 18.5],
                [0.2, 11.0, -1], [0.2, 11.6, -1], 54)]),
            "characters": {
                "engineer": [kf(S9, [-1.6, 5.6, -0.6], 0, "idle", "cool",
                                bubble="Dropping... up!"),
                             kf(S9 + 55, [-1.6, 7.5, -0.6], 0, "celebrate", "laugh"),
                             kf(S10, [-1.6, 8.5, -0.6], 0, "celebrate", "laugh")],
            },
            "fx": capsule(S9, S10, -1.6, 4.7, 7.6) + [
                {"id": "earth", "shape": "sphere", "radius": 1.95, "color": "#2563EB",
                 "emissive": "#1D4ED8", "emissiveIntensity": 0.4,
                 "keyframes": [{"frame": S9, "position": [4.6, 6.2, -4.5]},
                               {"frame": S10, "position": [4.6, 5.3, -4.5]}]},
                {"id": "earth-land1", "shape": "sphere", "radius": 0.75, "color": "#22C55E",
                 "keyframes": [{"frame": S9, "position": [4.0, 6.75, -2.95]},
                               {"frame": S10, "position": [4.0, 5.85, -2.95]}]},
                {"id": "earth-land2", "shape": "sphere", "radius": 0.55, "color": "#16A34A",
                 "keyframes": [{"frame": S9, "position": [5.35, 5.7, -3.05]},
                               {"frame": S10, "position": [5.35, 4.8, -3.05]}]},
                {"id": "moon", "shape": "sphere", "radius": 0.9, "color": "#E5E7EB",
                 "emissive": "#9CA3AF", "emissiveIntensity": 0.35,
                 "keyframes": [{"frame": S9, "position": [-4.3, 14.4, -6]},
                               {"frame": S10, "position": [-4.3, 14.0, -6]}]},
            ],
        },
        hook_scene("loop", S10, END),
    ]
