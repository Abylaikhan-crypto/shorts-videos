exec(open(f"{HERE}/x_common.py").read())
HEADER = ["THE EXTRA PLATE", "PART 2"]; END_T = LE("j", 0) + 0.3
HOOK = [("A STRANGER CAME", (1, 1, 1)), ("AT MIDNIGHT", (1, 0.86, 0.15))]
SHOTS = {
    "a": SC("a", ["asked"], [MED([(THOM, 540, 880, 1.5, M("sad"), None, LEG)], "porch_snow", blur=3, post=SNOW), INS(lambda c, lt, d: plate(c, lt, d, True))]),
    "b": SC("b", ["grandma", "thomas"], [ECU(EMMA, M("shock"), "porch_snow", post=lambda c, lt, d: pop_word(c, lt, .6, "CRASH!", 540, 520, 140, col=(1, 1, 1), life=1.2)), MED([(GMA, 540, 880, 1.5, M("shock"), None, LEG)], "dinner_late", blur=3), ECU(GMA, M("crying"), "dinner_late", "GMA")]),
    "c": SC("c", ["i", "he"], [ECU(THOM, M("sad", smile=.2), "porch_snow", post=SNOW), ECU(EMMA, M("worried"), "dinner_late"), MED([(THOM, 380, 880, 1.4, M("sad"), None), (EMMA, 740, 960, 1.25, M("shock"), None)], "porch_snow", blur=3, post=BOTH(SNOW, L("my uncle", .1, 540, 500, 90, -.05, (1, .86, .15))))]),
    "d": SC("d", ["he", "never"], [MED([(GPAY, 350, 860, 1.45, M("angry"), None), (THOY, 740, 900, 1.4, M("angry"), None)], "dinner", blur=4, amp=3, post=L("30 years ago", .2, 540, 500, 80)), MED([(THOY, 540, 880, 1.45, M("crying"), None, LEG)], "snow_street", blur=2, post=SNOW), SET("snow_street", z=(1.0, 1.12), post=SNOW)]),
    "e": SC("e", ["he", "for"], [MED([(GPA, 540, 860, 1.5, M("cold"), None, LEG)], "dinner_late", blur=3), ECU(THOM, M("hopeful"), "porch_snow", post=SNOW), ECU(GPA, M("cold"), "dinner_late")]),
    "f": SC("f", [], [ECU(GPA, M("angry"), "dinner_late", "GPA")]),
    "g": SC("g", ["right"], [SET("porch_snow", z=(1.0, 1.05), amp=7, post=BOTH(SNOW, SLAM)), ECU(THOM, M("crying"), "porch_snow", post=SNOW)]),
    "h": SC("h", ["but", "with"], [MED([(EMMA, 540, 880, 1.5, M("angry"), None, dict(legs=True, tilt=.1))], "hall", blur=3), MED([(GPA, 540, 1080, 1.35, M("crying"), None)], "bedroom_night", blur=3), ECU(GPA, M("crying"), "bedroom_night", lookY=.8)]),
    "i": SC("i", ["all", "and"], [INS(letters), INS(one_letter, z=(1.0, 1.08)) if False else INS(lambda c, lt, d: one_letter(c, lt, d, False)), INS(one_letter)]),
    "j": SC("j", [("the", 1)], [ECU(EMMA, M("crying"), "bedroom_night"), ENDC("FINAL PART", "Will he come back?", SET("snow_street", z=(1.1, 1.1), post=SNOW))]),
}
