exec(open("/home/claude/short/x_voices.py").read())
SCENES = [
    S("a", ("N", "At midnight on Christmas, a stranger asked for the empty plate.")),
    S("b", ("N", "Behind me, something broke. Grandma had dropped her cup.", 0.3), ("GMA", "Thomas?")),
    S("c", ("N", "Thomas. I had never heard that name in my life. He was my uncle.")),
    S("d", ("N", "Thirty years ago, he had a terrible fight with Grandpa. He walked out into the snow. And he never came back.")),
    S("e", ("N", "Then Grandpa came down the stairs. He looked at his son. For a long time.")),
    S("f", ("GPA", "You're thirty years late.")),
    S("g", ("N", "And he closed the door. Right in his face.")),
    S("h", ("N", "I ran to Grandpa's room to yell at him. But he was sitting on the floor, crying, with an old box.")),
    S("i", ("N", "Inside were thirty letters. All of them to Thomas. And on every one, the same red stamp.")),
    S("j", ("N", "Return to sender.", 0.5), ("N", "The final part is coming."), tail=2.2),
]
