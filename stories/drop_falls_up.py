"""WHY THIS TOWN'S SPACE PROGRAM COSTS $0
One Strange Rule batch A, script 5. Lead: R6 teen_girl engineer (teal/auburn).
Fix round 2: wrench restaged at open crossroads (held, released, rockets up);
space sky pure black + own starfield (no floor/horizon), occupant seated
centre-pod, moon clear of head; loop reassembles to exact f0; big red
T-handle gripped in hand with tether + visible let-go; one big readable
key (ring/shaft/teeth) on a thick red wrist strap."""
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
    """Pod: white body, glass canopy BEHIND the occupant (open cockpit, so
    torso/head sit clear above the rim and legs stay hidden inside the
    body), orange stripe, offset porthole, fins.
    y0/y1 = base height at start/end (whole pod rises y0 -> y1).
    Occupant feet belong at base+0.95, z = pod z (centre), so legs are
    fully inside the 3.4-deep body and never clip the front face."""
    def K(dy, dx=0, dz=0):
        return [{"frame": a, "position": [x + dx, y0 + dy, z + dz]},
                {"frame": b, "position": [x + dx, y1 + dy, z + dz]}]
    return [
        box("pod-body", a, b, [x, y0 + 1.6, z], [3.4, 3.2, 3.4], "#E5E7EB",
            kfs=K(1.6)),
        {"id": "pod-dome", "shape": "dome", "radius": 1.85, "color": "#38BDF8",
         "opacity": 0.4, "keyframes": K(3.45, dz=-1.15)},
        box("pod-stripe", a, b, [x, y0 + 0.45, z], [3.65, 0.8, 3.65], "#F97316",
            kfs=K(0.45)),
        box("pod-rim", a, b, [x, y0 + 3.25, z], [3.6, 0.28, 3.6], "#F97316",
            kfs=K(3.25)),
        {"id": "pod-window", "shape": "sphere", "radius": 0.46, "color": "#7DD3FC",
         "emissive": "#38BDF8", "emissiveIntensity": 0.5,
         "keyframes": K(1.85, dx=-0.9, dz=1.68)},
        box("pod-fin-l", a, b, [x - 2.05, y0 + 0.85, z], [0.35, 1.9, 1.6], "#F97316",
            rotation=[0, 0, 0.45], kfs=K(0.85, dx=-2.05)),
        box("pod-fin-r", a, b, [x + 2.05, y0 + 0.85, z], [0.35, 1.9, 1.6], "#F97316",
            rotation=[0, 0, -0.45], kfs=K(0.85, dx=2.05)),
    ]


def hook_scene(sid, start, end, loop=False):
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
    if loop:
        # Loop seam cure: start shattered (continuation), then shards fly
        # back together into the intact mug in her hand and both poses
        # return to the exact f0 pose; camera static at the hook's f0
        # position, so the final frame mirrors frame 0.
        hold_f = end - 34
        fx = [box("mug", start, end, mug[2], [1.35, 1.45, 1.35], "#EF4444",
                  kfs=[{"frame": start, "position": mug[2]},
                       {"frame": hold_f, "position": mug[2]},
                       {"frame": end, "position": mug[0]}]),
              box("mug-handle", start, end, [-1.1, 8.65, 0.8], [0.35, 0.85, 0.35],
                  "#B91C1C",
                  kfs=[{"frame": start, "position": [-1.1, 8.65, 0.8]},
                       {"frame": hold_f, "position": [-1.1, 8.65, 0.8]},
                       {"frame": end, "position": [-1.1, 3.9, 0.8]}]),
              box("coffee", start, end, [-1.95, 9.43, 0.8], [1.15, 0.14, 1.15],
                  "#92400E",
                  kfs=[{"frame": start, "position": [-1.95, 9.43, 0.8]},
                       {"frame": hold_f, "position": [-1.95, 9.43, 0.8]},
                       {"frame": end, "position": [-1.95, 4.68, 0.8]}])]
        for i, (size, color, spread, rot) in enumerate(shards):
            fx.append(box(f"shard{i}", start, end, spread, size, color,
                          rotation=rot,
                          kfs=[{"frame": start, "position": spread},
                               {"frame": hold_f, "position": spread},
                               {"frame": end, "position": mug[0]}]))
        return {
            "id": sid, "location": "kitchen", "variant": "blue",
            "startFrame": start, "endFrame": end,
            "cameraShots": [shot(start, end, [-0.3, 6.6, 23], [-0.3, 6.6, 23],
                                 [-0.3, 4.3, 0], [-0.3, 4.3, 0], 54)],
            "characters": {
                "barista": [kf(start, [-3.4, 0, 0.7], 0.4, "jump", "panic"),
                            kf(hold_f, [-3.4, 0, 0.7], 0.4, "jump", "panic"),
                            kf(hold_f + 1, [-3.4, 0, 0.7], 0.4, "point", "shocked"),
                            kf(end, [-3.4, 0, 0.7], 0.4, "point", "shocked")],
                "engineer": hold(start, end, [2.9, 0, 0.7], -0.4, "point", "shocked"),
            },
            "fx": fx,
        }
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
        {   # keys strapped to wrist: ONE big key (ring + shaft + teeth)
            # hanging in front from the kid's steady outstretched wrist,
            # thick red strap + wrist band connecting wrist to ring
            "id": "keys", "location": "street", "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, -0.6, 12, 3.6)]),
            "characters": {
                "kid": [kf(S4, [-2.3, 0, 0.7], 0.3, "point", "smile", bubble="Strapped!"),
                        kf(S5, [-2.3, 0, 0.7], 0.3, "point", "smile", bubble="Strapped!")],
                "barista": hold(S4, S5, [2.9, 0, 0.7], -0.4, "point", "smile"),
            },
            "fx": [box("wrist-band", S4, S5, [-4.28, 3.45, 1.45], [1.15, 0.72, 0.9],
                       "#DC2626", emissive="#991B1B"),
                   box("strap", S4, S5, [-4.72, 3.0, 1.9], [0.5, 1.25, 0.3],
                       "#DC2626", emissive="#991B1B", rotation=[0, 0, 0.12]),
                   {"id": "key-ring", "shape": "ring", "radius": 0.52, "tube": 0.14,
                    "color": "#FACC15", "emissive": "#CA8A04", "emissiveIntensity": 0.7,
                    "keyframes": [{"frame": S4, "position": [-4.42, 2.42, 1.8]},
                                  {"frame": S5, "position": [-4.42, 2.42, 1.8]}]},
                   box("key-shaft-back", S4, S5, [-4.42, 1.42, 1.68], [0.56, 1.75, 0.12],
                       "#78350F"),
                   box("key-shaft", S4, S5, [-4.42, 1.42, 1.82], [0.36, 1.75, 0.2],
                       "#F59E0B", emissive="#B45309"),
                   box("key-tooth1", S4, S5, [-3.99, 0.85, 1.82], [0.55, 0.3, 0.2],
                       "#F59E0B", emissive="#B45309"),
                   box("key-tooth2", S4, S5, [-4.06, 1.35, 1.82], [0.42, 0.28, 0.2],
                       "#D97706", emissive="#B45309")],
        },
        {   # wrench missile: open crossroads, wrench held in mechanic's
            # hand, released (dip), then rockets upward whole beat
            "id": "wrench", "location": "crossroads", "startFrame": S5, "endFrame": S6,
            "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, -0.9, 15, 4.9)]),
            "characters": {
                "mechanic": [kf(S5, [-3.6, 0, 0.7], 0.4, "point", "panic"),
                             kf(S5 + 22, [-3.6, 0, 0.7], 0.4, "point", "panic"),
                             kf(S5 + 23, [-3.6, 0, 0.7], 0.4, "jump", "panic"),
                             kf(S6, [-3.6, 0, 0.7], 0.4, "jump", "panic")],
                "kid": hold(S5, S6, [3.2, 0, 0.7], -0.4, "jump", "shocked"),
            },
            "fx": [box("wrench", S5, S6, [-1.55, 3.55, 1.5], [0.42, 2.1, 0.42], "#9CA3AF",
                       rotation=[0, 0, 0.35],
                       kfs=[{"frame": S5, "position": [-1.55, 3.55, 1.5]},
                            {"frame": S5 + 16, "position": [-1.55, 3.55, 1.5]},
                            {"frame": S5 + 23, "position": [-1.45, 3.05, 1.5]},
                            {"frame": S5 + 34, "position": [-1.15, 5.6, 1.2]},
                            {"frame": S5 + 46, "position": [-0.8, 8.6, 0.8]},
                            {"frame": S6, "position": [-0.45, 11.6, 0.4]}]),
                   {"id": "wrench-head", "shape": "ring", "radius": 0.58, "tube": 0.2,
                    "color": "#6B7280", "rotation": [0, 0, 0.35],
                    "keyframes": [{"frame": S5, "position": [-1.92, 4.55, 1.5]},
                                  {"frame": S5 + 16, "position": [-1.92, 4.55, 1.5]},
                                  {"frame": S5 + 23, "position": [-1.82, 4.05, 1.5]},
                                  {"frame": S5 + 34, "position": [-1.52, 6.6, 1.2]},
                                  {"frame": S5 + 46, "position": [-1.17, 9.6, 0.8]},
                                  {"frame": S6, "position": [-0.82, 12.6, 0.4]}]},
                   box("wrench-streak1", S5, S6, [-1.3, 2.2, 1.3], [0.18, 1.6, 0.18],
                       "#E5E7EB", opacity=0.55,
                       kfs=[{"frame": S5, "position": [-1.3, -6, 1.3]},
                            {"frame": S5 + 23, "position": [-1.3, -6, 1.3]},
                            {"frame": S5 + 34, "position": [-1.0, 3.9, 1.1]},
                            {"frame": S6, "position": [-0.35, 9.7, 0.4]}]),
                   box("wrench-streak2", S5, S6, [-1.75, 2.2, 1.3], [0.14, 1.2, 0.14],
                       "#E5E7EB", opacity=0.4,
                       kfs=[{"frame": S5, "position": [-1.75, -6, 1.3]},
                            {"frame": S5 + 23, "position": [-1.75, -6, 1.3]},
                            {"frame": S5 + 34, "position": [-1.45, 4.2, 1.1]},
                            {"frame": S6, "position": [-0.8, 10.1, 0.4]}])],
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
        {   # climbs inside / holding handle: engineer seated in pod,
            # BIG red T-handle gripped in her outstretched right hand,
            # tether cable down to a ground anchor; pod strains upward;
            # at the end she lets go and handle+cable rocket up
            "id": "inside", "location": "house", "variant": "green",
            "startFrame": S8, "endFrame": S9,
            "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, 0.4, 15, 4.9)]),
            "characters": {
                "engineer": [kf(S8, [0, 0.95, -1.5], 0, "celebrate", "cool", bubble="Ready..."),
                             kf(S9 - 13, [0, 1.35, -1.5], 0, "celebrate", "cool"),
                             kf(S9 - 12, [0, 1.45, -1.5], 0, "point", "laugh"),
                             kf(S9, [0, 1.75, -1.5], 0, "point", "laugh")],
                "kid": hold(S8, S9, [5.7, 0, 0.2], -0.5, "wave", "smile"),
                "cat": hold(S8, S9, [-5.0, 0, 1.6], 0.5, "idle", "smile"),
            },
            "fx": capsule(S8, S9, 0, 0, 0.8) + [
                box("anchor", S8, S9, [4.0, 0.35, 1.5], [1.1, 0.7, 1.1], "#374151"),
                box("anchor-stripe", S8, S9, [4.0, 0.78, 1.5], [1.2, 0.22, 1.2], "#F97316"),
                box("tether", S8, S9, [3.0, 2.65, 1.0], [0.22, 4.5, 0.22], "#111827",
                    rotation=[0, 0, -0.47],
                    kfs=[{"frame": S8, "position": [3.0, 2.65, 1.0]},
                         {"frame": S9 - 13, "position": [3.0, 2.95, 1.0]},
                         {"frame": S9, "position": [4.5, 6.9, 1.0]}]),
                box("handle-grip", S8, S9, [1.95, 5.65, 0.3], [0.46, 2.1, 0.46],
                    "#DC2626", emissive="#991B1B",
                    kfs=[{"frame": S8, "position": [1.95, 5.65, 0.3]},
                         {"frame": S9 - 13, "position": [1.95, 6.05, 0.3]},
                         {"frame": S9, "position": [3.5, 9.8, 0.3]}]),
                box("handle-bar", S8, S9, [1.95, 6.8, 0.3], [1.75, 0.44, 0.44],
                    "#EF4444", emissive="#991B1B",
                    kfs=[{"frame": S8, "position": [1.95, 6.8, 0.3]},
                         {"frame": S9 - 13, "position": [1.95, 7.2, 0.3]},
                         {"frame": S9, "position": [3.5, 10.95, 0.3]}]),
                {"id": "handle-knob-l", "shape": "sphere", "radius": 0.35,
                 "color": "#FACC15", "emissive": "#CA8A04", "emissiveIntensity": 0.5,
                 "keyframes": [{"frame": S8, "position": [1.08, 6.8, 0.3]},
                               {"frame": S9 - 13, "position": [1.08, 7.2, 0.3]},
                               {"frame": S9, "position": [2.63, 10.95, 0.3]}]},
                {"id": "handle-knob-r", "shape": "sphere", "radius": 0.35,
                 "color": "#FACC15", "emissive": "#CA8A04", "emissiveIntensity": 0.5,
                 "keyframes": [{"frame": S8, "position": [2.82, 6.8, 0.3]},
                               {"frame": S9 - 13, "position": [2.82, 7.2, 0.3]},
                               {"frame": S9, "position": [4.37, 10.95, 0.3]}]}],
        },
        {   # PAYOFF: capsule high in space. skyColor pure black so the
            # space floor vanishes into the sky (no horizon/floor read);
            # own starfield fills the frame to every edge incl. below;
            # Earth whole below-right, moon clear upper-right, occupant
            # seated centre-pod with legs inside the body
            "id": "orbit", "location": "space", "skyColor": "#000000",
            "startFrame": S9, "endFrame": S10,
            "cameraShots": cover(S9, S10, [lambda a, b: shot(
                a, b, [0.2, 2.0, 20.5], [0.2, 3.0, 19.5],
                [0.2, 13.0, -1], [0.2, 14.0, -1], 54)]),
            "characters": {
                "engineer": [kf(S9, [-1.8, 8.45, -1.5], 0, "point", "cool",
                                bubble="Dropping... up!"),
                             kf(S9 + 55, [-1.8, 9.9, -1.5], 0, "celebrate", "laugh"),
                             kf(S10, [-1.8, 10.55, -1.5], 0, "celebrate", "laugh")],
            },
            "fx": capsule(S9, S10, -1.8, 7.5, 9.6) + [
                {"id": "earth", "shape": "sphere", "radius": 1.85, "color": "#2563EB",
                 "emissive": "#1D4ED8", "emissiveIntensity": 0.4,
                 "keyframes": [{"frame": S9, "position": [4.7, 8.6, -4.5]},
                               {"frame": S10, "position": [4.7, 7.9, -4.5]}]},
                {"id": "earth-land1", "shape": "sphere", "radius": 0.72, "color": "#22C55E",
                 "keyframes": [{"frame": S9, "position": [4.1, 9.15, -3.0]},
                               {"frame": S10, "position": [4.1, 8.45, -3.0]}]},
                {"id": "earth-land2", "shape": "sphere", "radius": 0.52, "color": "#16A34A",
                 "keyframes": [{"frame": S9, "position": [5.45, 8.1, -3.1]},
                               {"frame": S10, "position": [5.45, 7.4, -3.1]}]},
                {"id": "moon", "shape": "sphere", "radius": 0.85, "color": "#E5E7EB",
                 "emissive": "#9CA3AF", "emissiveIntensity": 0.35,
                 "keyframes": [{"frame": S9, "position": [5.7, 16.8, -7]},
                               {"frame": S10, "position": [5.7, 16.2, -7]}]},
                {"id": "star0", "shape": "sphere", "radius": 0.08, "color": "#FDE68A", "emissive": "#FDE68A", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-2.99, 4.76, -9.75]},
                               {"frame": S10, "position": [-2.99, 4.06, -9.75]}]},
                {"id": "star1", "shape": "sphere", "radius": 0.12, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [0.61, 7.99, -12.71]},
                               {"frame": S10, "position": [0.61, 7.29, -12.71]}]},
                {"id": "star2", "shape": "sphere", "radius": 0.08, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-7.86, 9.0, -12.65]},
                               {"frame": S10, "position": [-7.86, 8.3, -12.65]}]},
                {"id": "star3", "shape": "sphere", "radius": 0.09, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-1.28, 14.9, -12.38]},
                               {"frame": S10, "position": [-1.28, 14.200000000000001, -12.38]}]},
                {"id": "star4", "shape": "sphere", "radius": 0.11, "color": "#FDE68A", "emissive": "#FDE68A", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [2.17, 16.72, -10.11]},
                               {"frame": S10, "position": [2.17, 16.02, -10.11]}]},
                {"id": "star5", "shape": "sphere", "radius": 0.1, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [8.1, 3.2, -8.71]},
                               {"frame": S10, "position": [8.1, 2.5, -8.71]}]},
                {"id": "star6", "shape": "sphere", "radius": 0.14, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-6.05, 4.27, -11.46]},
                               {"frame": S10, "position": [-6.05, 3.5699999999999994, -11.46]}]},
                {"id": "star7", "shape": "sphere", "radius": 0.1, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-5.43, 11.22, -9.81]},
                               {"frame": S10, "position": [-5.43, 10.520000000000001, -9.81]}]},
                {"id": "star8", "shape": "sphere", "radius": 0.09, "color": "#FDE68A", "emissive": "#FDE68A", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [0.81, 3.44, -12.7]},
                               {"frame": S10, "position": [0.81, 2.74, -12.7]}]},
                {"id": "star9", "shape": "sphere", "radius": 0.12, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [3.07, 8.91, -11.43]},
                               {"frame": S10, "position": [3.07, 8.21, -11.43]}]},
                {"id": "star10", "shape": "sphere", "radius": 0.13, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-0.8, 7.0, -9.03]},
                               {"frame": S10, "position": [-0.8, 6.3, -9.03]}]},
                {"id": "star11", "shape": "sphere", "radius": 0.15, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-4.35, 11.12, -10.37]},
                               {"frame": S10, "position": [-4.35, 10.42, -10.37]}]},
                {"id": "star12", "shape": "sphere", "radius": 0.08, "color": "#FDE68A", "emissive": "#FDE68A", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [3.9, 6.82, -8.1]},
                               {"frame": S10, "position": [3.9, 6.12, -8.1]}]},
                {"id": "star13", "shape": "sphere", "radius": 0.11, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-1.39, 13.86, -12.24]},
                               {"frame": S10, "position": [-1.39, 13.16, -12.24]}]},
                {"id": "star14", "shape": "sphere", "radius": 0.12, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-7.83, 12.52, -9.18]},
                               {"frame": S10, "position": [-7.83, 11.82, -9.18]}]},
                {"id": "star15", "shape": "sphere", "radius": 0.12, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [6.38, 7.21, -9.52]},
                               {"frame": S10, "position": [6.38, 6.51, -9.52]}]},
                {"id": "star16", "shape": "sphere", "radius": 0.16, "color": "#FDE68A", "emissive": "#FDE68A", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [1.36, 9.34, -8.8]},
                               {"frame": S10, "position": [1.36, 8.64, -8.8]}]},
                {"id": "star17", "shape": "sphere", "radius": 0.13, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-0.44, 12.46, -12.7]},
                               {"frame": S10, "position": [-0.44, 11.760000000000002, -12.7]}]},
                {"id": "star18", "shape": "sphere", "radius": 0.1, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [2.5, 17.4, -8.89]},
                               {"frame": S10, "position": [2.5, 16.7, -8.89]}]},
                {"id": "star19", "shape": "sphere", "radius": 0.11, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-1.94, 12.53, -12.89]},
                               {"frame": S10, "position": [-1.94, 11.83, -12.89]}]},
                {"id": "star20", "shape": "sphere", "radius": 0.14, "color": "#FDE68A", "emissive": "#FDE68A", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-5.64, 4.26, -12.71]},
                               {"frame": S10, "position": [-5.64, 3.5599999999999996, -12.71]}]},
                {"id": "star21", "shape": "sphere", "radius": 0.15, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-6.3, 6.21, -11.05]},
                               {"frame": S10, "position": [-6.3, 5.51, -11.05]}]},
                {"id": "star22", "shape": "sphere", "radius": 0.15, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-7.13, 9.24, -10.25]},
                               {"frame": S10, "position": [-7.13, 8.540000000000001, -10.25]}]},
                {"id": "star23", "shape": "sphere", "radius": 0.11, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [5.43, 15.46, -11.61]},
                               {"frame": S10, "position": [5.43, 14.760000000000002, -11.61]}]},
                {"id": "star24", "shape": "sphere", "radius": 0.08, "color": "#FDE68A", "emissive": "#FDE68A", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-2.4, 15.76, -8.21]},
                               {"frame": S10, "position": [-2.4, 15.06, -8.21]}]},
                {"id": "star25", "shape": "sphere", "radius": 0.11, "color": "#F8FAFC", "emissive": "#F8FAFC", "emissiveIntensity": 0.9,
                 "keyframes": [{"frame": S9, "position": [-5.5, 5.98, -11.83]},
                               {"frame": S10, "position": [-5.5, 5.28, -11.83]}]},
            ],
        },
        hook_scene("loop", S10, END, loop=True),
    ]
