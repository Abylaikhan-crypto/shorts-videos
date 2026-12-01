exec(open("/home/claude/short/ph_voices.py").read())
SCENES = [
    S("a", [("N", "I didn't sleep that night. I kept staring at the photo of my dad and that woman.", 0.0)]),
    S("b", [("N", "So I showed it to my little brother, Jake. He went pale.", 0.3), ("JAKE", "Emma, she was at my school play last month. She sat in the back row.", 0.0)]),
    S("c", [("N", "She'd been watching us. For months.", 0.0)]),
    S("d", [("N", "The next day, we both followed Dad to the park. We hid behind a tree, close enough to hear.", 0.0)]),
    S("e", [("GMA", "Does Emma still play the piano?", 0.4), ("N", "She knew my name. She knew I play the piano.", 0.0)]),
    S("f", [("DAD", "Every day. She's really good.", 0.4), ("N", "Then my dad started crying. I had never seen my dad cry.", 0.0)]),
    S("g", [("N", "That evening, Jake couldn't keep it in. At dinner, he put my phone on the table. With the photo on the screen.", 0.0)]),
    S("h", [("N", "Mom dropped her fork. Nobody said a word.", 0.4), ("MOM", "Who is she, David?", 0.0)]),
    S("i", [("DAD", "It's not what you think.", 0.4), ("N", "He looked at Mom. Then at us.", 0.0)]),
    S("j", [("DAD", "She's my mother.", 0.0)]),
    S("k", [("N", "But my dad's mother died before I was born. That's what he told us. Our whole lives.", 0.4), ("N", "The final part is coming.", 0.0)], tail=2.2),
]
