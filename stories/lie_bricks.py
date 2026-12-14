"""THE MANSION THAT COLLAPSED BECAUSE OF ONE HONEST SENTENCE
One Strange Rule batch A, script 3. Lead: BoltBoy liar/mayor.
Houses/towers = stacked red fx bricks that grow, sway and collapse."""
from shorts.scene import HALF, OFF, cover as _cover, face, hold, kf, shot  # noqa: F401

def cover(a, b, makers):
    return _cover(a, b, makers, target_sec=2.0)


TITLE = "THE MANSION THAT COLLAPSED BECAUSE OF ONE HONEST SENTENCE"

BEATS = [
    {"id": "b1", "text": "This tiny cottage just grew ten stories in two seconds.", "pause": 0.08},
    {"id": "b2", "text": "In this town, every lie spawns a real brick on your house.", "pause": 0.08},
    {"id": "b3", "text": "And the mayor lives in the tallest tower ever built.", "pause": 0.08},
    {"id": "b4", "text": "Honest people sleep in tents, with no roof at all.", "pause": 0.08},
    {"id": "b5", "text": "Agents hire professional liars to build mansions for free.", "pause": 0.08},
    {"id": "b6", "text": "Politicians sway inside wobbly brick skyscrapers.", "pause": 0.08},
    {"id": "b7", "text": "Everyone expected one lie too many to topple him.", "pause": 0.10},
    {"id": "b8", "text": "Instead, live on camera, he accidentally told the truth.", "pause": 0.08},
    {"id": "b9", "text": "I actually hate this job.", "pause": 0.12},
    {"id": "b10", "text": "That popped out his very first brick, the foundation brick.", "pause": 0.08},
    {"id": "b11", "text": "His whole tower collapsed in three seconds flat.", "pause": 0.12},
    {"id": "b12", "text": "Because where lies build houses, one tiny I'm fine means...", "pause": 0.30},
]

MUSIC = {"file": "music/comet-hits.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b9", "b10.end")]}
SFX = [("b1", "riser", {"dur": 1.4}), ("b1+1.2", "pop", {"f": 500}), ("b4", "sad"),
       ("b6", "swish"), ("b9", "bell_low"), ("b10", "pop_down"), ("b11", "thud"),
       ("b12+0.5", "twist")]

CAST = {
    "mayor": {"kit": "boltboy"},
    "honest": {"extends": "real_mom", "hair": {"style": "bun", "color": "darkBrown"},
               "top": {"style": "blouse", "color": "cream", "secondary": "rose"}},
    "kid": {"extends": "little_brother", "hair": {"style": "buzz", "color": "black"},
            "top": {"style": "tshirt", "color": "lime", "secondary": "white"}, "scale": 0.75},
    "agent": {"extends": "teacher_woman", "hair": {"style": "bob", "color": "platinum"},
              "top": {"style": "suit", "color": "purple", "secondary": "white"},
              "accessories": ["glasses"]},
    "liar": {"extends": "cool_kid", "hair": {"style": "spikyAnime", "color": "blue"},
             "top": {"style": "jacket", "color": "orange", "secondary": "black"},
             "accessories": ["sunglasses"]},
    "reporter": {"extends": "teen_girl", "hair": {"style": "wavyLong", "color": "black"},
                 "top": {"style": "hoodie", "color": "red", "secondary": "white"}},
}

BRICK = "#B91C1C"
BRICK2 = "#991B1B"


def brick(fid, a, b, pos, size=(3.2, 1.1, 2.2), color=BRICK, pos2=None, kfs=None,
          rotation=None, emissive=None):
    d = {"id": fid, "shape": "box", "size": list(size), "color": color,
         "keyframes": kfs or [{"frame": a, "position": pos},
                              {"frame": b, "position": pos2 or pos}]}
    if rotation:
        d["rotation"] = rotation
    if emissive:
        d["emissive"] = emissive
        d["emissiveIntensity"] = 0.9
    return d


def tent(a, b, x, z, color, tag):
    """Big readable A-frame tent: two leaning canvas slabs, front gable
    triangles (rotated slabs), dark doorway with a lighter flap, ridge
    pole, ground mat, sleeping bag and lantern at the entrance."""
    ang = 0.78
    return [
        brick(f"{tag}-l", a, b, [x - 1.72, 1.95, z], size=(5.3, 0.26, 5.6),
              color=color, rotation=[0, 0, ang]),
        brick(f"{tag}-r", a, b, [x + 1.72, 1.95, z], size=(5.3, 0.26, 5.6),
              color=color, rotation=[0, 0, -ang]),
        # front gable infill either side of the doorway
        brick(f"{tag}-gable-l", a, b, [x - 1.9, 1.35, z + 2.78], size=(3.3, 0.2, 0.2),
              color=color, rotation=[0, 0, ang]),
        brick(f"{tag}-gable-r", a, b, [x + 1.9, 1.35, z + 2.78], size=(3.3, 0.2, 0.2),
              color=color, rotation=[0, 0, -ang]),
        brick(f"{tag}-back", a, b, [x, 1.6, z - 2.75], size=(4.4, 3.2, 0.2),
              color=color),
        # dark doorway + rolled flap
        brick(f"{tag}-door", a, b, [x, 1.32, z + 2.82], size=(2.0, 2.65, 0.2),
              color="#111827"),
        brick(f"{tag}-flap", a, b, [x + 1.25, 1.45, z + 2.95], size=(0.7, 2.45, 0.14),
              color="#F8FAFC", rotation=[0, -0.35, 0.08]),
        brick(f"{tag}-ridge", a, b, [x, 3.98, z], size=(0.32, 0.32, 6.2),
              color="#78350F"),
        brick(f"{tag}-mat", a, b, [x, 0.23, z + 3.7], size=(4.3, 0.14, 2.0),
              color="#065F46"),
        # sleeping bag rolled out at the entrance + lantern
        brick(f"{tag}-bag", a, b, [x - 1.5, 0.44, z + 3.85], size=(1.25, 0.42, 2.9),
              color="#7C3AED"),
        brick(f"{tag}-lantern", a, b, [x + 2.0, 0.58, z + 3.9], size=(0.5, 0.72, 0.5),
              color="#FEF9C3", emissive="#FDE047"),
        # guy ropes to pegs
        brick(f"{tag}-rope-l", a, b, [x - 3.7, 0.95, z + 2.0], size=(2.8, 0.1, 0.1),
              color="#F8FAFC", rotation=[0, 0.5, 0.62]),
        brick(f"{tag}-rope-r", a, b, [x + 3.7, 0.95, z + 2.0], size=(2.8, 0.1, 0.1),
              color="#F8FAFC", rotation=[0, -0.5, -0.62]),
    ]


def tower(a, b, x=3.2, z=-3.0, levels=9, grow=False, sway=False, collapse=False):
    out = []
    for i in range(levels):
        y = 0.55 + i * 1.12
        col = BRICK if i % 2 == 0 else BRICK2
        if collapse:
            mid = a + (b - a) // 4
            out.append(brick(f"t{i}", a, b, [x, y, z], color=col, kfs=[
                {"frame": a, "position": [x, y, z]},
                {"frame": mid, "position": [x, y, z]},
                {"frame": b, "position": [x + (i % 3 - 1) * 2.4, 0.55 + (i // 3) * 0.7, z + 1.5]}]))
        elif grow:
            # bricks shoot up inside the first ~1.3s: hold below ground, rise fast
            start_y = -6 if i > 0 else y
            rise0 = a + 4 + i * 3
            rise1 = min(a + 16 + i * 3, b)
            out.append(brick(f"t{i}", a, b, [x, start_y, z], color=col, kfs=[
                {"frame": a, "position": [x, start_y, z]},
                {"frame": rise0, "position": [x, start_y, z]},
                {"frame": rise1, "position": [x, y, z]},
                {"frame": b, "position": [x, y, z]}]))
        elif sway:
            amp = 0.12 * i
            mid = (a + b) // 2
            out.append(brick(f"t{i}", a, b, [x - amp, y, z], color=col, kfs=[
                {"frame": a, "position": [x - amp, y, z]},
                {"frame": mid, "position": [x + amp, y, z]},
                {"frame": b, "position": [x - amp, y, z]}]))
        else:
            out.append(brick(f"t{i}", a, b, [x, y, z], color=col))
    return out


def cam(a, b, cx=0, dist=20, ty=4.2, static=False, hi=6.8):
    if static:
        return shot(a, b, [cx, hi, dist + 8], [cx, hi, dist + 8], [cx, ty, 0], [cx, ty, 0], 56)
    return shot(a, b, [cx, hi + 0.2, dist + 9], [cx, hi - 0.2, dist + 7.5],
                [cx, ty, 0], [cx, ty, 0], 56)


def scenes(T):
    B, END = T.B, T.END
    S2, S3, S4 = B["b3"] - 1, B["b4"] - 1, B["b5"] - 1
    S5, S6, S7 = B["b6"] - 1, B["b8"] - 1, B["b10"] - 1
    S8, S9 = B["b11"] - 1, B["b12"] - 1
    return [
        {   # HOOK cottage + brick stack shoots up
            "id": "hook", "location": "house", "variant": "yellow", "startFrame": 0, "endFrame": S2,
            "cameraShots": cover(0, S2, [lambda a, b: cam(a, b, 0, 18, 3.4, static=True, hi=11.5)]),
            "characters": {
                "mayor": [kf(0, [-3.8, 0, 2.2], 0.3, "idle", "grin", bubble="I'm fine!"),
                          kf(S2, [-3.8, 0, 2.2], 0.3, "celebrate", "laugh")],
                "kid": hold(0, S2, [5.2, 0, 2.2], -0.5, "point", "shocked"),
            },
            "fx": tower(0, S2, x=1.4, z=0.8, levels=9, grow=True),
        },
        {   # mayor tower tallest
            "id": "tower", "location": "crossroads", "startFrame": S2, "endFrame": S3,
            "cameraShots": cover(S2, S3, [lambda a, b: cam(a, b, 0, 21, 5.0)]),
            "characters": {
                "mayor": [kf(S2, [-0.9, 0, 0.6], 0.3, "celebrate", "cool", bubble="Tallest!"),
                          kf(S3, [-0.9, 0, 0.6], 0.3, "celebrate", "cool")],
                "reporter": hold(S2, S3, [-5.2, 0, 2.6], 0.5, "point", "shocked"),
            },
            "fx": tower(S2, S3, x=3.9, z=0.2, levels=11),
        },
        {   # honest tents: NO house/roof behind them -- two big A-frame
            # tents on a grass field that fills the frame bottom, honest
            # mum + kid sitting whole-body at the entrances
            "id": "tents", "location": "crossroads",
            "startFrame": S3, "endFrame": S4,
            "cameraShots": cover(S3, S4, [lambda a, b: cam(a, b, 0, 15, 2.7, hi=5.4)]),
            "characters": {
                "honest": [kf(S3, [-2.3, 0.28, 3.4], 0.25, "sit", "deadpan",
                              bubble="No lies. No roof."),
                           kf(S4, [-2.3, 0.28, 3.4], 0.25, "sit", "deadpan")],
                "kid": hold(S3, S4, [2.3, 0.28, 3.4], -0.25, "sit", "shocked"),
            },
            "fx": [brick("grass", S3, S4, [0, 0.06, -1.0], size=(26, 0.2, 18),
                         color="#22C55E"),
                   brick("dirt-path", S3, S4, [0, 0.18, 3.4], size=(2.4, 0.06, 9),
                         color="#D6A05A")]
                  + tent(S3, S4, -4.3, -2.2, "#F97316", "tent1")
                  + tent(S3, S4, 4.3, -2.2, "#0EA5E9", "tent2"),
        },
        {   # agent hires liar, mansion bricks grow whole in frame
            "id": "agent", "location": "crossroads", "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: cam(a, b, 0, 19, 4.6)]),
            "characters": {
                "agent": [kf(S4, [-3.35, 0, 3.8], 0.5, "point", "smile", bubble="Lie faster!"),
                          kf(S5, [-3.35, 0, 3.8], 0.5, "celebrate", "laugh")],
                "liar": [kf(S4, [0.9, 0, 1.4], 0, "dance", "cool"),
                         kf(S5, [0.9, 0, 1.4], 0, "dance", "cool")],
            },
            "fx": tower(S4, S5, x=4.6, z=0.4, levels=8, grow=True),
        },
        {   # swaying skyscraper + expected topple
            "id": "sway", "location": "crossroads", "startFrame": S5, "endFrame": S6,
            "cameraShots": cover(S5, S6, [lambda a, b: cam(a, b, 0, 21, 5.0)]),
            "characters": {
                "mayor": hold(S5, S6, [-0.9, 0, 0.6], 0.3, "idle", "cool"),
                "reporter": [kf(S5, [-5.2, 0, 2.6], 0.5, "point", "panic", bubble="It'll fall!"),
                             kf(S6, [-5.2, 0, 2.6], 0.5, "point", "panic")],
            },
            "fx": tower(S5, S6, x=3.9, z=0.2, levels=11, sway=True),
        },
        {   # live interview truth: street, tower behind, reporter filming on phone
            "id": "truth", "location": "crossroads", "startFrame": S6, "endFrame": S7,
            "cameraShots": cover(S6, S7, [lambda a, b: cam(a, b, 0, 19, 4.4)]),
            "characters": {
                "mayor": [kf(S6, [-3.4, 0, 1.2], 0.4, "wave", "grin"),
                          kf(B["b9"], [-3.4, 0, 1.2], 0.4, "idle", "deadpan",
                             bubble="I hate this job."),
                          kf(S7, [-3.4, 0, 1.2], 0.4, "idle", "shocked")],
                "reporter": hold(S6, S7, [1.6, 0, 1.2], -0.4, "point", "shocked"),
            },
            "fx": tower(S6, S7, x=5.0, z=-1.2, levels=9) + [
                brick("phone", S6, S7, [0.55, 3.35, 1.9], size=(0.55, 0.95, 0.16),
                      color="#111827", rotation=[0, 0.5, 0]),
                brick("phone-screen", S6, S7, [0.48, 3.35, 2.0], size=(0.42, 0.8, 0.06),
                      color="#BAE6FD", rotation=[0, 0.5, 0], emissive="#38BDF8"),
                {"id": "rec-dot", "shape": "sphere", "radius": 0.14, "color": "#EF4444",
                 "emissive": "#DC2626", "emissiveIntensity": 1.4,
                 "keyframes": [{"frame": S6, "position": [0.35, 3.95, 2.05]},
                               {"frame": S7, "position": [0.35, 3.95, 2.05]}]},
            ],
        },
        {   # foundation brick pops out (glowing brick slides a short way, in frame)
            "id": "foundation", "location": "crossroads", "startFrame": S7, "endFrame": S8,
            "cameraShots": cover(S7, S8, [lambda a, b: cam(a, b, 0, 20, 4.6)]),
            "characters": {
                "mayor": hold(S7, S8, [-0.9, 0, 0.6], 0.3, "idle", "panic"),
                "reporter": hold(S7, S8, [-5.2, 0, 2.6], 0.5, "point", "shocked"),
            },
            "fx": [
                {"id": "first-brick", "shape": "box", "size": [3.2, 1.1, 2.2],
                 "color": "#FACC15", "emissive": "#EAB308", "emissiveIntensity": 0.8,
                 "keyframes": [{"frame": S7, "position": [3.9, 0.55, 0.2]},
                               {"frame": S7 + 18, "position": [3.9, 0.55, 0.2]},
                               {"frame": S8, "position": [5.6, 0.55, 2.6]}]},
            ] + tower(S7, S8, x=3.9, z=0.2, levels=10)[1:],
        },
        {   # PAYOFF collapse
            "id": "collapse", "location": "crossroads", "startFrame": S8, "endFrame": S9,
            "cameraShots": cover(S8, S9, [lambda a, b: cam(a, b, 0, 20, 3.8)]),
            "characters": {
                "mayor": [kf(S8, [-0.9, 0, 0.6], 0.3, "jump", "panic", bubble="Oh no."),
                          kf(S9, [-0.9, 0, 0.6], 0.3, "idle", "shocked")],
                "reporter": hold(S8, S9, [-5.2, 0, 2.6], 0.5, "jump", "shocked"),
            },
            "fx": tower(S8, S9, x=3.9, z=0.2, levels=10, collapse=True),
        },
        {   # LOOP mirrors frame 0 exactly: single foundation brick,
            # mayor idle (2.8s cycle divides 33.6s, so f1007 phase = f0;
            # wave is a one-shot ending arm-up and snapped at the seam)
            # with "I'm fine!", kid pointing, same static
            # camera -- growth then replays from the hook, no seam pop
            "id": "loop", "location": "house", "variant": "yellow", "startFrame": S9, "endFrame": END,
            "cameraShots": cover(S9, END, [lambda a, b: cam(a, b, 0, 18, 3.4, static=True, hi=11.5)]),
            "characters": {
                "mayor": [kf(S9, [-3.8, 0, 2.2], 0.3, "idle", "grin", bubble="I'm fine!"),
                          kf(END, [-3.8, 0, 2.2], 0.3, "idle", "grin")],
                "kid": hold(S9, END, [5.2, 0, 2.2], -0.5, "point", "shocked"),
            },
            "fx": tower(S9, END, x=1.4, z=0.8, levels=1),
        },
    ]
