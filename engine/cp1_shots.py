exec(open(f"{HERE}/x_common.py").read())
HEADER = ["THE EXTRA PLATE", "PART 1"]; END_T = LE("j", 0) + 0.3
HOOK = [("WHO IS THE", (1, 1, 1)), ("EXTRA PLATE FOR?", (1, 0.86, 0.15))]
FAM = lambda m1, m2, m3: MED([(GPA, 250, 860, 1.3, M(m1), None), (EMMA, 540, 960, 1.2, M(m2), None), (GMA, 830, 880, 1.28, M(m3), None)], "dinner", blur=2, fg=TBL())
SHOTS = {
    "a": SC("a", ["sets", "nobody"], [FAM("happy", "happy", "happy"), MED([(GMA, 540, 900, 1.5, M("sad", smile=.3), None, dict(lookY=.7))], "dinner", blur=4, fg=TBL()), INS(plate)]),
    "b": SC("b", ["candle", "nobody"], [INS(plate, z=(1.2, 1.35)), INS(plate, z=(1.7, 1.9), cy=600), ECU(EMMA, M("worried"), "dinner")]),
    "c": SC("c", ["nobody"], [ECU(EMMA, M("neutral"), "dinner", post=L("13 years", .2, 540, 500, 90, -.05, (1, .86, .15))), FAM("cold", "worried", "sad")]),
    "d": SC("d", ["grandma"], [ECU(EMMA, M("worried", lid=.2), "dinner"), ECU(EMMA, M("neutral"), "dinner", "KID")]),
    "e": SC("e", ["grandpa", "left"], [FAM("shock", "neutral", "shock"), ECU(GPA, M("cold"), "dinner"), MED([(GPA, 540, 860, 1.5, M("sad"), None, LEG)], "dinner", blur=3, pan=-220)]),
    "f": SC("f", ["just"], [ECU(GMA, M("sad", smile=.3), "dinner", "GMA"), ECU(GMA, M("sad", tear=.5), "dinner", "GMA")]),
    "g": SC("g", ["the"], [ECU(EMMA, M("worried"), "bedroom_night", dark=.25), INS(lambda c, lt, d: plate(c, lt, d, True))]),
    "h": SC("h", ["someone"], [INS(big_clock("12:00")), SET("porch_snow", z=(1.1, 1.3), post=BOTH(SNOW, lambda c, lt, d: pop_word(c, lt, .5, "knock knock", 540, 560, 110, col=(1, 1, 1), life=1.6)))]),
    "i": SC("i", ["he", "is"], [MED([(THOM, 540, 880, 1.5, M("sad"), None, LEG)], "porch_snow", blur=3, post=SNOW), ECU(EMMA, M("shock"), "dinner_late"), ECU(THOM, M("hopeful"), "porch_snow", "THO", post=SNOW)]),
    "j": SC("j", [("part", 1)], [ECU(THOM, M("hopeful", tear=.3), "porch_snow", post=SNOW), ENDC("PART 2", "Who is he?", ECU(THOM, M("hopeful"), "porch_snow", z=(1.12, 1.12)))]),
}
