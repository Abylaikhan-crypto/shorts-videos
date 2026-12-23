exec(open("/home/claude/short/x_voices.py").read())
SCENES = [
    S("a", ("N", "My teacher gave me an F. Five times. For the same essay.")),
    S("b", ("N", "Everyone else wrote one page and got an A. I wrote ten. And she wrote two words in red. Do better.")),
    S("c", ("N", "So I wrote it again. F. And again. F. I cried in the bathroom. I hated her.")),
    S("d", ("BOY", "Why do you hate me, Mrs. Reed?")),
    S("e", ("TEA", "I don't. Write it again. This time, tell the truth.")),
    S("f", ("N", "So that night, I wrote about the thing I never told anyone. That we were sleeping in our car.")),
    S("g", ("N", "I put it on her desk and ran. The next day, she was gone. A new teacher was in her chair.")),
    S("h", ("N", "Two weeks later, a big envelope came to the school. With my name on it.")),
    S("i", ("N", "I had won the state writing contest. Ten thousand dollars. But I never entered any contest.")),
    S("j", ("N", "She did. She drove four hours to hand it in herself, on the very last day.")),
    S("k", ("N", "Inside was my essay. With one new grade in red.", 0.5), ("N", "Now you're ready."), tail=2.4),
]
