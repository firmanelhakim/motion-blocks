"""EARTH STOPS FOR 5 SECONDS — "What If Earth Stopped Spinning for Just Five Seconds?"

Evening batch, video 1 of 3. Lead: Leo, an R6
kid_boy (ginger hair, teal hoodie — fresh cast; NOT Max/Mia/Wingo/Noob).
Solo story; no supporting cast.

The one science idea: Earth spins at the equator at ~1,040 mph, and we
never feel it because everything — us, the juice, the air — spins with it.
Stop the ground for five seconds and inertia keeps everything loose
flying east at that speed; the atmosphere keeps moving too, so the wind
slams in like a hurricane and rips trees out. At second five the spin
returns and everything crashes back down.

HOW THIS DIFFERS FROM earth_stopped ("What if the Earth stopped
spinning?", 20 Nov): that video is FOREVER — eternal day/night, a day
lasting a year. THIS video is five seconds only: the juice flying out of
the glass, Leo sliding sideways, the tree uprooting, the crash at second
five. No day/night beats, no classroom number board — the numbers live in
the narration (1,040 mph) and a bubble.

Filmable-limits notes (honest):
- The juice flying is NOT liquid simulation: three orange ScienceFx
  spheres (#F97316) keyframed horizontally out of the cup, per the Phase 0
  cup-juice still (verified). Keep blobs within ~±3.5 of Leo.
- The tree uprooting is the Phase 0 'falling-tree' fx (RoundTree tipping
  0→~78° across its keyframe span, root ball lifting). Wide shot (dist 22+)
  or scale 0.75 so the full canopy stays in frame.
- Leo sliding/flying sideways is the friction_5_seconds proven pattern:
  'walk' anim + 'panic' face + rz=0.4 lean while the keyframe position
  slides east; the crash is the rx=-pi/2 lie-flat pattern (R6 'knocked'
  does NOT lie a character down).
- Backyard = the 'house' location (front yard reads as a yard; no
  separate backyard location exists). The twist widens to 'street' so the
  whole town + falling tree read in one wide shot.

Build (run serially — do NOT run make_short.py alongside other stories;
one build at a time):
    python scripts/make_short.py stories/earth_stops_5s.py --stills
"""
import math

from shorts.scene import HALF, OFF, close_up, cover, face, hold, kf, medium, shot, split_shots, wide  # noqa: F401

TITLE = "EARTH STOPPED SPINNING FOR JUST FIVE SECONDS"

# 1. SCRIPT ------------------------------------------------------------------
BEATS = [
    {"id": "b0", "text": "What if Earth stopped spinning for just five seconds?", "pause": 0.10},
    {"id": "b1", "text": "In this town, Earth suddenly stops spinning for just five seconds.", "pause": 0.08},
    {"id": "b2", "text": "Leo is standing in his backyard, holding a glass of juice.", "pause": 0.08},
    {"id": "b3", "text": "The ground freezes.", "pause": 0.10},
    {"id": "b4", "text": "But Leo, the juice, and everything not bolted down keep moving east at over a thousand miles an hour.", "pause": 0.08},
    {"id": "b5", "text": "His juice flies straight out of the glass, sideways, in slow motion.", "pause": 0.08},
    {"id": "b6", "text": "Even worse, the air doesn't stop either.", "pause": 0.08},
    {"id": "b7", "text": "While Leo goes flying sideways, super-fast winds slam into the town.", "pause": 0.08},
    {"id": "b8", "text": "They rip trees right out of the ground.", "pause": 0.10},
    {"id": "b9", "text": "Because Earth's atmosphere spins right along with the planet.", "pause": 0.08},
    {"id": "b10", "text": "Then, at second five, Earth starts spinning again.", "pause": 0.10},
    {"id": "b11", "text": "Everything crashes back down.", "pause": 0.08},
    {"id": "b12", "text": "And the wind slowly calms.", "pause": 0.10},
    {"id": "b13", "text": "We never feel Earth spinning because everything moves together.", "pause": 0.10},
    {"id": "b14", "text": "So hold onto your juice — and tell me what happens if Earth spun twice as fast!", "pause": 0.30},
]

# 2. MUSIC + SFX ---------------------------------------------------------------
MUSIC = {"file": "music/earth-stopped.wav", "under_voice": 0.022, "gaps": 0.05,
         "dropouts": [("b10", "b12.end")]}
SFX = [
    ("b0", "whoosh"),
    ("b1", "whoosh"),
    ("b1+0.8", "bell_low"),
    ("b3+0.2", "pop", {"f": 600}),
    ("b4+0.5", "pop", {"f": 700}),
    ("b5+0.3", "swish"),
    ("b6+0.3", "whoosh"),
    ("b7+0.3", "whoosh"),
    ("b8+0.2", "riser", {"dur": 1.6}),
    ("b9+0.5", "pop", {"f": 600}),
    ("b10+0.3", "riser", {"dur": 1.2}),
    ("b11+0.3", "thud"),
    ("b12+0.5", "sparkle"),
    ("b13+0.5", "reveal"),
    ("b14+1.0", "twist"),
]

# 3. CAST ----------------------------------------------------------------------
CAST = {
    # Leo leads: fresh face (ginger hair, teal hoodie) — never led before.
    "hero": {"extends": "kid_boy", "hair": {"style": "messyFringe", "color": "ginger"},
             "top": {"style": "hoodie", "color": "teal", "secondary": "white"},
             "bottom": {"style": "jeans", "color": "denim"},
             "shoes": {"color": "white", "sole": "white"}},
}


# 4. SCENES --------------------------------------------------------------------
def scenes(T):
    B, E, END = T.B, T.E, T.END
    S_SETUP = B["b2"] - 1    # yard: Leo standing with the juice
    S_TWIST = B["b6"] - 1    # street: wind + falling tree
    S_CRASH = B["b10"] - 1   # street: spin returns, Leo crashes down
    S_OUT = B["b13"] - 1     # yard: takeaway + CTA

    # Leo's slide lane in the yard: x from -2 to +2 at z=1.5.
    def _hx(f):
        if f <= S_SETUP:
            return -2.0
        if f >= S_TWIST:
            return 2.0
        return -2.0 + 4.0 * (f - S_SETUP) / (S_TWIST - S_SETUP)

    # Leo's slide lane on the street: x from -1 to +3.5 at z=0.5.
    def _sx(f):
        if f <= S_TWIST:
            return -1.0
        if f >= S_CRASH:
            return 3.5
        return -1.0 + 4.5 * (f - S_TWIST) / (S_CRASH - S_TWIST)

    # The crash: his feet stop dead 0.5 s into b11 (FALL_F) and the rest
    # of him does not — he tips flat (rx=-pi/2, friction snap pattern).
    # Lying flat, his feet stay at [3.5, 0, -7.0] and his head lands
    # ~5.9 studs north (z ~ -12.9), so cameras target the body midpoint
    # [3.5, 0.8, -10.0].
    #
    # V3 FIX (2026-12-04, the maintainer: "Fix the earth crash shots first"):
    # v2 landed him at [3.5, 0, 0.5] — right on the intersection furniture.
    # Street prop map (stage space; street anchor [-12, 0.2, -7]):
    # the traffic-light pole stands at (4.4, -0.6) and the green trash can
    # at (5, -5). In v2 the pole ran through his torso (f960, both the
    # south tip-over shot and the east lying shot) and the can covered his
    # head (f1000). In the east-side camera screen-x is set by z, so
    # shifting him west would NOT help; the 5.9-stud body cannot fit
    # between pole (z -0.6) and can (z -5) either. So the whole landing
    # moves 7.5 studs NORTH onto the grass strip: feet z -7.0, head
    # z -12.9. Clearances in the east view: can's north edge (z -5.8) to
    # his feet (z ~-6.5) = 0.7 studs; pole 6.4 studs south of his feet.
    # Nearest other props: RoundTree trunk at (-2, -11), 5.5 studs behind
    # him (background, Leo occludes its base — it does NOT cross him);
    # street lamp at (3.6, -17), 4.1 north of his head, out of frame.
    # The twist scene is UNTOUCHED, so the cut at S_CRASH jumps him 7.5
    # studs north — a scene cut, and the crash opens on the new spot.
    FALL_F = B["b11"] + 15

    # Juice flying out of the cup: three orange blobs keyframed
    # horizontally east from the cup. Each blob is PARKED underground
    # (y=-80) until one frame before its flight starts — fxPositionAt
    # clamps to the first keyframe, so without the parking keyframe the
    # blobs hover mid-air, detached from the cup, for the whole scene
    # before the flight (seen in v1 stills f0/f320: orange cluster
    # floating by the bush). The cup hangs at Leo's right hand = screen
    # left (x ≈ Leo.x - 0.9) when he faces the camera, so the flight
    # starts THERE, not at +x — v1 started at +0.8/+1.6, on the wrong
    # side of his body, and the blobs never touched the glass.
    def juice_fx(a, b, x0):
        def blob(s0, y, r, dx):
            return {"id": f"juice{r}", "shape": "sphere", "color": "#F97316", "radius": r,
                    "keyframes": [{"frame": s0 - 1, "position": [x0, -80, 2.0]},
                                  {"frame": s0, "position": [x0, y, 2.0]},
                                  {"frame": b, "position": [x0 + dx, y, 2.0]}]}
        return [blob(a, 2.2, 0.35, 2.7),
                blob(a + 6, 2.5, 0.28, 2.4),
                blob(a + 12, 1.9, 0.22, 2.1)]

    # The tree ripping out (twist): RoundTree tipping 0→~78° across the
    # span, at [-5, 0, -2] in the street — behind Leo's slide lane (z 0.5),
    # falling east (+x) with the wind. Scale 0.75 so the canopy stays in
    # frame on the wide shot.
    def tree_fx(a, b):
        return [{"id": "tree", "shape": "falling-tree", "color": "#15803D", "scale": 0.75,
                 "keyframes": [{"frame": a, "position": [-5, 0, -2]},
                               {"frame": b, "position": [-5, 0, -2]}]}]

    return [
        {   # Hook: the big question over Leo's face, then the freeze.
            # OPEN ON THE BOLD VISUAL: juice flying horizontally out of
            # the glass in slow motion while Leo's feet stay planted.
            "id": "hook", "location": "house", "variant": "green",
            "startFrame": 0, "endFrame": S_SETUP,
            "cameraShots": [medium(0, B["b1"], [0, 0, 1.5])] + split_shots(B["b1"], S_SETUP, [
                # Medium FIRST: the juice flight (b1) must be visible — a
                # face close-up crops the cup and the flying juice out
                # entirely (v1 f120 showed only his face). Close-up second,
                # for the shocked reaction once the juice is gone.
                lambda a, b: medium(a, b, [0.5, 0, 1.5]),
                lambda a, b: close_up(a, b, [0, 0, 1.5]),
            ]),
            "fx": juice_fx(B["b1"], S_SETUP, x0=-0.9),
            "characters": {
                "hero": hold(0, S_SETUP, [0, 0, 1.5], 0, "idle", "shocked", "juice_cup"),
            },
        },
        {   # Setup: the ground froze, Leo keeps moving east. He leans
            # back (rz=0.4) with a 'panic' face and 'walk' anim while his
            # keyframe position slides — the legs walk but the body glides.
            # The juice flies again on b5, from where his cup now is.
            "id": "slide", "location": "house", "variant": "green",
            "startFrame": S_SETUP, "endFrame": S_TWIST,
            "cameraShots": cover(S_SETUP, S_TWIST, [
                lambda a, b: shot(a, b, [_hx(a), 5.6, 12.5], [_hx(b), 5.6, 12],
                                  [_hx(a), 4.3, 1.5], [_hx(b), 4.3, 1.5], 50),
                lambda a, b: wide(a, b, [0, 0, 1.5], dist=20),
                lambda a, b: medium(a, b, [_hx((a + b) // 2), 0, 1.5]),
            ]),
            # The juice flies again on b5, from where his cup now is:
            # Leo is at x≈0.9 then, cup ≈0.0 (his right hand, screen left).
            "fx": juice_fx(B["b5"], S_TWIST, x0=0.0),
            "characters": {
                "hero": [kf(S_SETUP, [-2, 0, 1.5], 0, "walk", "panic", "juice_cup", rz=0.4),
                         kf(S_TWIST, [2, 0, 1.5], 0, "walk", "panic", "juice_cup", rz=0.4)],
            },
        },
        {   # Twist: the air doesn't stop either. Super-fast winds slam
            # into the town and rip a tree out of the ground while Leo
            # goes flying sideways. The number rides a bubble.
            "id": "twist", "location": "street",
            "startFrame": S_TWIST, "endFrame": S_CRASH,
            "cameraShots": cover(S_TWIST, S_CRASH, [
                lambda a, b: wide(a, b, [0, 0, 0], dist=24),
                lambda a, b: shot(a, b, [_sx(a), 5.6, 12.5], [_sx(b), 5.6, 12],
                                  [_sx(a), 4.3, 0.5], [_sx(b), 4.3, 0.5], 50),
                lambda a, b: medium(a, b, [_sx((a + b) // 2), 0, 0.5]),
            ]),
            "fx": tree_fx(B["b7"], S_CRASH),
            "characters": {
                "hero": [kf(S_TWIST, [-1, 0, 0.5], 0, "walk", "panic", "juice_cup", rz=0.4),
                         kf(B["b7"], [0.5, 0, 0.5], 0, "walk", "panic", "juice_cup", rz=0.4,
                            bubble="1,040 mph!"),
                         kf(S_CRASH, [3.5, 0, 0.5], 0, "walk", "panic", "juice_cup", rz=0.4)],
            },
        },
        {   # Crash: at second five Earth starts spinning again. Leo's
            # feet stop dead at FALL_F and the rest of him does not — he
            # tips flat in two steps (45° at FALL_F-5, flat at FALL_F) so
            # the fall itself is visible, then lies flat through b12
            # while the wind calms. Shot from the EAST SIDE: the whole
            # body lies across the frame (feet left, head right), face in
            # profile — the south shot foreshortens him into a pile.
            # V3: landing moved north to [3.5, 0, -7.0] (see FALL_F note);
            # shot 1's camera moves west + closer so the traffic-light
            # pole (4.4, -0.6) falls ~21° off-axis — out of frame — and
            # the can sits right-of-centre in the background, clear of him.
            "id": "crash", "location": "street",
            "startFrame": S_CRASH, "endFrame": S_OUT,
            "cameraShots": [
                # Target y 2.5 (mid-body), not 4.3 (standing head height):
                # v1 f960 aimed at head height, so the tipping body dropped
                # to the bottom edge and the fall itself was cropped out.
                # V3 shot the camera LOW (y 5.0/4.8, target 2.2/2.0) and
                # the white shoe soles loomed centre-frame and hid the face
                # at the flat moment (f960 fix1). V4 raises it back to v2's
                # height (y 5.6, target 2.5) — v2's f960 showed the face —
                # keeping the westward x/z shift that keeps the pole out.
                shot(S_CRASH, FALL_F,
                     [0.5, 5.6, 4.5], [1.5, 5.6, 3.5],
                     [3.5, 2.5, -7.0], [3.5, 2.5, -7.0], 50),
                shot(FALL_F, S_OUT,
                     [16, 3, -10.0], [15.5, 2.9, -10.0],
                     [3.5, 0.8, -10.0], [3.5, 0.8, -10.0], 55, shake=0.06),
            ],
            "characters": {
                "hero": [kf(S_CRASH, [3.5, 0, -7.0], 0, "walk", "panic", "juice_cup", rz=0.4),
                         kf(FALL_F - 11, [3.5, 0, -7.0], 0, "walk", "panic", "juice_cup", rz=0.4),
                         kf(FALL_F - 5, [3.5, 0, -7.0], 0, "walk", "panic", "juice_cup",
                            rx=-math.pi / 4, rz=0.2),
                         kf(FALL_F, [3.5, 0, -7.0], 0, "idle", "shocked", "juice_cup",
                            rx=-math.pi / 2),
                         kf(S_OUT, [3.5, 0, -7.0], 0, "idle", "shocked", "juice_cup",
                            rx=-math.pi / 2)],
            },
        },
        {   # Outro: back in the yard, Leo is up again, cup in hand, and
            # gives the takeaway + CTA straight to camera.
            "id": "outro", "location": "house", "variant": "green",
            "startFrame": S_OUT, "endFrame": END,
            "cameraShots": cover(S_OUT, END, [
                lambda a, b: wide(a, b, [0, 0, 1.5], dist=18),
                lambda a, b: medium(a, b, [0, 0, 1.5], dist=14),
                lambda a, b: close_up(a, b, [0, 0, 1.5]),
            ]),
            "characters": {
                "hero": [kf(S_OUT, [0, 0, 1.5], 0, "idle", "laugh", "juice_cup"),
                         kf(B["b14"], [0, 0, 1.5], 0, "wave", "laugh", "juice_cup"),
                         kf(END, [0, 0, 1.5], 0, "wave", "laugh", "juice_cup")],
            },
        },
    ]
