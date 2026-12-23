exec(open("/home/claude/short/x_voices.py").read())
SCENES = [
    S("a", ("N", "Every Christmas, my grandma sets one extra plate. For nobody.")),
    S("b", ("N", "Fork. Knife. Candle. An empty chair. And nobody is allowed to touch it.")),
    S("c", ("N", "I'm thirteen. For thirteen years, nobody told me why.")),
    S("d", ("N", "So this Christmas, I asked.", 0.3), ("KID", "Grandma, who is the plate for?")),
    S("e", ("N", "Everyone stopped eating. Grandpa put down his fork, stood up, and left the room.")),
    S("f", ("GMA", "Someone who is late, honey. Just very, very late.")),
    S("g", ("N", "That night I couldn't sleep. The plate was still there. The candle was still burning.")),
    S("h", ("N", "And at midnight, someone knocked on the door.")),
    S("i", ("N", "There was a man in the snow. He had my grandpa's eyes.", 0.3), ("THO", "Is there still a plate for me?")),
    S("j", ("N", "Would you let him in?", 0.5), ("N", "Part two is coming."), tail=2.2),
]
