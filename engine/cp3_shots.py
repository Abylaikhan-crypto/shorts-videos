exec(open(f"{HERE}/x_common.py").read())
HEADER = ["THE EXTRA PLATE", "FINAL PART"]; END_T = LE("k", 0) + 0.3
HOOK = [("30 LETTERS.", (1, 1, 1)), ("ZERO ANSWERS.", (1, 0.3, 0.3))]
SHOTS = {
    "a": SC("a", ["for", "and"], [MED([(GPA, 540, 900, 1.5, M("sad"), None, dict(lookY=.8))], "dinner_late", blur=4, fg=TBL()), INS(letters), INS(one_letter)]),
    "b": SC("b", ["he"], [ECU(GPA, M("sad", tear=.4), "bedroom_night", "GPA"), ECU(GPA, M("crying"), "bedroom_night", "GPA")]),
    "c": SC("c", ["he", ("he", None, 1)], [ECU(EMMA, M("shock"), "bedroom_night"), SET("street_night", z=(1.0, 1.15)), ECU(THOM, M("crying"), "snow_street", post=SNOW)]),
    "d": SC("d", ["no", "uncle"], [MED([(EMMA, 540, 880, 1.45, M("worried"), None, dict(legs=True, tilt=.12))], "porch_snow", blur=3, post=SNOW), MED([(EMMA, 540, 900, 1.45, M("scared"), None, LEG)], "snow_street", blur=3, post=SNOW), ECU(EMMA, M("crying"), "snow_street", "KID", post=SNOW)]),
    "e": SC("e", ["it"], [MED([(THOM, 400, 880, 1.45, M("shock"), None, dict(lookY=.8)), (EMMA, 740, 960, 1.25, M("worried"), None)], "snow_street", blur=2, post=SNOW), ECU(THOM, M("sad"), "snow_street", post=SNOW, lookY=.8)]),
    "f": SC("f", [], [INS(big_note(("Come home, son.", "I was wrong."), y0=850))]),
    "g": SC("g", ["the", "one"], [ECU(THOM, M("sad", smile=.3), "snow_street", post=SNOW), INS(lambda c, lt, d: one_letter(c, lt, d, False)), ECU(THOM, M("hopeful", tear=.5), "snow_street", post=SNOW)]),
    "h": SC("h", ["grandpa", "holding"], [MED([(THOM, 400, 880, 1.45, M("shock"), None), (EMMA, 740, 960, 1.25, M("shock"), None)], "snow_street", blur=3, post=SNOW), MED([(GPA, 540, 880, 1.5, M("sad"), None, LEG)], "porch_snow", blur=2, post=SNOW), INS(plate)]),
    "i": SC("i", [], [ECU(GPA, M("hopeful", tear=.6, smile=.4), "porch_snow", "GPA", post=SNOW)]),
    "j": SC("j", ["and"], [MED([(GPA, 190, 870, 1.1, M("joy"), None), (THOM, 430, 870, 1.15, M("joy"), None), (EMMA, 660, 950, 1.05, M("joy"), None), (GMA, 890, 890, 1.1, M("happy", tear=.4, smile=.8), None)], "dinner", blur=2, fg=TBL()), ECU(GMA, M("happy", tear=.4, smile=.7), "dinner")]),
    "k": SC("k", [("follow", 1)], [ECU(EMMA, M("happy", smile=.6), "dinner"), ENDC("THE END", "Who would YOU call?", MED([(GPA, 300, 870, 1.35, M("joy"), None), (THOM, 740, 870, 1.35, M("joy"), None)], "dinner", blur=6, z=(1.1, 1.1)))]),
}
