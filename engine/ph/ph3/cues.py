MOOD = {"a": "sad", "b": "sad", "c": "sad", "d": "sad", "e": "sad", "f": "warm", "g": "warm", "h": "warm", "i": "warm", "j": "warm", "k": "warm"}
AMB = {"a": ("room", 0.8), "b": ("rain", 1.0), "c": ("room", 0.6), "d": ("room", 0.6), "e": ("fog", 0.5), "f": ("room", 0.8)}
CUT_WHOOSH = 0.08
CUES = [
    ("b", "left", "door_close", 0.5), ("b", "gone", "sting", 0.5),
    ("c", "dead", "hit", 0.5),
    ("d", "found", "door_open", 0.5), ("d", "sick", "swell", 0.3),
    ("f", "hand", "swell", 0.5),
    ("g", "rang", lambda: __import__("sfx2").norm(__import__("numpy").concatenate([__import__("sfx2").beep(880, 0.35, 0.6), __import__("sfx2").beep(660, 0.5, 0.6)]), 0.7), 1.0),
    ("i", "hand", "swell", 0.5),
    ("j", "piano", "swell", 0.6),
]
