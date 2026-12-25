VOICES = {"GMA": ("bf_emma", 0.86, 0.93), "BOY": ("am_puck", 0.93, 1.06), "DAD": ("am_onyx", 0.9, 0.95)}
S = lambda i, *lines, tail=0.35, lead=0.15: dict(id=i, lead=lead, tail=tail, lines=[(l + (0.0,)) if len(l) == 2 else l for l in lines], sfx=[])
SCENES = [
    S("a", ("GMA", "I have been hacked."), lead=0.5, tail=0.6),
    S("b", ("BOY", "Grandma. That's your alarm clock.")),
    S("c", ("GMA", "Then how does it know when I wake up?"), lead=0.9),
    S("d", ("BOY", "Because you told it.", 0.45), ("GMA", "I told it in secret."), tail=0.5),
    S("e", ("DAD", "Who is calling at six in the morning?", 0.5), ("GMA", "The government."), tail=0.5),
    S("f", ("BOY", "Just press stop.", 0.4), ("GMA", "That is exactly what they want.")),
    S("g", ("BOY", "It's still ringing.", 0.5), ("GMA", "Good. Let it catch a cold."), lead=2.0, tail=0.5),
    S("h", ("GMA", "They got to the toaster."), lead=2.3, tail=1.6),
]
