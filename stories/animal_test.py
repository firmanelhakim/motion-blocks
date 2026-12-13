"""ANIMAL TEST (2026-12-13) — dev verification story for the new animal
assets. Casts BlockyCat / BlockyDog / BlockyBird as story actors
({"kit": "cat"} etc.) and exercises: idle, speech bubbles on animal head
anchors, walk (cat + dog), hop (bird walk anim), fly (bird fly anim).
NOT a publishable Short — pipeline proof only.
"""
import math

from shorts.scene import OFF, close_up, cover, face, hold, kf, medium, wide  # noqa: F401

TITLE = "ANIMAL TEST"

BEATS = [
    {"id": "b1", "text": "What if your pets could talk back? In this town, they can.", "pause": 0.08},
    {"id": "b2", "text": "The cat had one complaint, as always.", "pause": 0.08},
    {"id": "b3", "text": "The dog had one wish, as always.", "pause": 0.08},
    {"id": "b4", "text": "Then everybody went for a walk together.", "pause": 0.08},
    {"id": "b5", "text": "And the bird flew off to tell the whole town.", "pause": 0.08},
    {"id": "b6", "text": "Animals really do talk. We just have to listen.", "pause": 0.3},
]

MUSIC = {"file": "music/fallen-down.mp3", "under_voice": 0.022, "gaps": 0.05}
SFX = []

CAST = {
    "hero": {"extends": "teen_girl", "hair": {"style": "wavyLong", "color": "auburn"},
             "top": {"style": "hoodie", "color": "teal", "secondary": "white"},
             "bottom": {"style": "jeans", "color": "denim"},
             "shoes": {"color": "white", "sole": "white"},
             "accessories": ["bow"]},
    # Real animal assets (2026-12-13) — kit actors like the T. rex.
    "cat": {"kit": "cat"},
    "dog": {"kit": "dog"},
    "bird": {"kit": "bird"},
}

HERO_P = [-5.5, 0, 0]
CAT_P = [0, 0, 2.5]
DOG_P = [5.5, 0, 0]
BIRD_P = [0, 0, -3.5]


def scenes(T):
    B, END = T.B, T.END
    S2, S3, S4, S5 = B["b2"] - 1, B["b3"] - 1, B["b4"] - 1, B["b5"] - 1
    CAT_END = [-2, 0, 3.5]
    DOG_END = [5.5, 0, 4]
    BIRD_END = [3, 4.5, -1]
    return [
        {   # hook: everybody together
            "id": "hook", "location": "playground", "startFrame": 0, "endFrame": S2,
            "cameraShots": cover(0, S2, [lambda a, b: wide(a, b)]),
            "characters": {
                "hero": hold(0, S2, HERO_P, 0.3, "celebrate", "laugh"),
                "cat": hold(0, S2, CAT_P, 0, "idle", "smile"),
                "dog": hold(0, S2, DOG_P, -0.3, "idle", "smile"),
                "bird": hold(0, S2, BIRD_P, 0, "idle", "smile"),
            },
        },
        {   # cat close-up with bubble
            "id": "cat_talk", "location": "playground", "startFrame": S2, "endFrame": S3,
            "cameraShots": cover(S2, S3, [lambda a, b: close_up(a, b, CAT_P, scale=0.45, dist=4.5)]),
            "characters": {
                "hero": hold(S2, S3, HERO_P, 0.3, "idle", "smile"),
                "cat": [kf(S2, CAT_P, 0, "idle", "smile", bubble="My bowl is empty. Again."),
                        kf(S3, CAT_P, 0, "idle", "smile")],
                "dog": hold(S2, S3, DOG_P, -0.3, "idle", "smile"),
                "bird": hold(S2, S3, BIRD_P, 0, "idle", "smile"),
            },
        },
        {   # dog close-up with bubble
            "id": "dog_talk", "location": "playground", "startFrame": S3, "endFrame": S4,
            "cameraShots": cover(S3, S4, [lambda a, b: close_up(a, b, DOG_P, scale=0.55, dist=5.0)]),
            "characters": {
                "hero": hold(S3, S4, HERO_P, 0.3, "idle", "smile"),
                "cat": hold(S3, S4, CAT_P, 0, "idle", "smile"),
                "dog": [kf(S3, DOG_P, -0.3, "idle", "smile", bubble="Ball? Ball! Always ball!"),
                        kf(S4, DOG_P, -0.3, "idle", "smile")],
                "bird": hold(S3, S4, BIRD_P, 0, "idle", "smile"),
            },
        },
        {   # walk + hop
            "id": "walk", "location": "playground", "startFrame": S4, "endFrame": S5,
            "cameraShots": cover(S4, S5, [lambda a, b: wide(a, b)]),
            "characters": {
                "hero": hold(S4, S5, HERO_P, 0.3, "wave", "smile"),
                "cat": [kf(S4, CAT_P, face(CAT_P, CAT_END), "walk", "smile"),
                        kf(S5, CAT_END, face(CAT_P, CAT_END), "walk", "smile")],
                "dog": [kf(S4, DOG_P, face(DOG_P, DOG_END), "walk", "smile"),
                        kf(S5, DOG_END, face(DOG_P, DOG_END), "walk", "smile")],
                "bird": hold(S4, S5, BIRD_P, 0.4, "walk", "smile"),
            },
        },
        {   # bird flies off, bubble in flight
            "id": "fly", "location": "playground", "startFrame": S5, "endFrame": END,
            "cameraShots": cover(S5, END, [lambda a, b: medium(a, b, [1.5, 0, -1], dist=13, height=6.4)]),
            "characters": {
                "hero": hold(S5, END, HERO_P, 0.5, "wave", "laugh"),
                "cat": hold(S5, END, CAT_END, 0.4, "idle", "smile"),
                "dog": hold(S5, END, DOG_END, -0.4, "idle", "smile"),
                "bird": [kf(S5, BIRD_P, face(BIRD_P, BIRD_END), "fly", "smile", bubble="I know everything!"),
                         kf(END, BIRD_END, face(BIRD_P, BIRD_END), "fly", "smile")],
            },
        },
    ]
