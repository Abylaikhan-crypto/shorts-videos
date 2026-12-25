exec(open("/home/claude/short/x_voices.py").read())
SCENES = [
    S("a", ("N", "My grandpa is the mayor of our town. But he hasn't been the mayor for twelve years.")),
    S("b", ("N", "He got sick, and he forgot. So every morning, the whole town pretends.")),
    S("c", ("N", "The baker salutes him. The police officer opens his door. Even the bus waits.")),
    S("d", ("N", "His office is a back room in the library. He signs papers all day. They're coloring pages.")),
    S("e", ("N", "Then a rich man bought the library.", 0.2), ("DRV", "The show is over. Tell him the truth.")),
    S("f", ("N", "My hands were shaking. But I told him.", 0.2), ("KID", "Grandpa... you're not the mayor.")),
    S("g", ("N", "He put down his pen. And he smiled.", 0.3), ("GPA", "Some days I forget. But most days, I know.")),
    S("h", ("KID", "Then why do you come here every day?")),
    S("i", ("GPA", "Because they come in to pretend. Then they sit down. And they tell me what really hurts.")),
    S("j", ("N", "The baker was losing his shop. The officer had just lost his wife. For twelve years, he had listened to all of them.")),
    S("k", ("N", "We weren't taking care of him. He was taking care of us.")),
    S("l", ("N", "The next morning, the rich man came back. He closed the door. And he sat down.", 0.3), ("DRV", "Mr. Mayor... do you have a minute?")),
    S("m", ("N", "Who listens to you?"), tail=2.3),
]
