MOOD = {"a": "warm", "b": "mystery", "c": "tense", "d": "sad", "e": "mystery", "f": "mystery", "g": "tense", "h": "tense", "i": "dark", "j": "dark", "k": "dark"}
AMB = {"b": ("room", 0.8), "c": ("room", 0.8), "e": ("fog", 0.6), "f": ("fog", 0.6), "g": ("fog", 0.6), "h": ("fog", 0.6), "i": ("fog", 0.6), "j": ("fog", 0.6)}
CUT_WHOOSH = 0.08
CUES = [
    ("a", "late", "door_close", 0.4),
    ("b", "found", "click", 0.6), ("b", "buzzed", "phone_dead", 1.0), ("b", "buzzed", "hit", 0.5),
    ("c", "same", "beep", 0.0) if False else ("c", "same", "click", 0.5), ("c", "please", "click", 0.5), ("c", "wife", "sting", 0.8),
    ("e", "followed", "swish", 0.3),
    ("f", "bench", "thud", 0.2),
    ("g", "waited", "clock_tick", 0.5),
    ("h", "woman", "steps", 0.5), ("h", "scarf", "swish", 0.2),
    ("i", "hugged", "hit", 0.7),
    ("j", "photo", "click", 0.9), ("j", "shaking", "heartbeat", 0.6),
    ("k", "lying", "sting", 0.8),
]
