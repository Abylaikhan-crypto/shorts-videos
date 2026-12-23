exec(open("/home/claude/short/x_voices.py").read())
SCENES = [
    S("a", ("N", "My grandpa wrote to his lost son every Christmas. For thirty years. And every letter came back.")),
    S("b", ("GPA", "I told him I was sorry. Thirty times. He never wanted to hear it.")),
    S("c", ("N", "But Uncle Thomas never got them. He moved away the week after the fight. He thought his dad had forgotten him.")),
    S("d", ("N", "I grabbed the box and ran outside. No shoes. In the snow.", 0.2), ("KID", "Uncle Thomas! Wait!")),
    S("e", ("N", "He opened the first letter under the street light. It had only one line.")),
    S("f", ("GPA", "Come home, son. I was wrong.")),
    S("g", ("N", "Then he took something from his pocket. The same envelope. One letter had finally found him. Last week.")),
    S("h", ("N", "When we turned around, Grandpa was standing in the door. Holding the plate.")),
    S("i", ("GPA", "Your dinner is getting cold.")),
    S("j", ("N", "This year, there was no empty chair. And Grandma finally blew out the candle.")),
    S("k", ("N", "Is there someone you should call tonight?", 0.4), ("N", "Follow for the next story."), tail=2.2),
]
