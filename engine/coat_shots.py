exec(open(f"{HERE}/x_common.py").read())
HEADER = ["MY MOM'S OLD COAT", "FULL STORY"]; END_T = LE("k", 1) + 0.3
HOOK = [("I WAS ASHAMED", (1, 1, 1)), ("OF MY MOM.", (1, 0.3, 0.3))]
def TAPE(c, lt, d, *a):
    c.save(); c.translate(800, 1330); c.rotate(.25); c.rectangle(-60, -34, 120, 68); fs(c, (.75, .76, .80), 5)
    for x in (-30, 0, 30): c.move_to(x, -34); c.line_to(x, 34); st(c, (.62, .63, .67), 3)
    c.restore()
SHOTS = {
    "a": SC("a", ["because"], [MED([(TESS, 360, 960, 1.3, M("sad"), None), (MCOAT, 740, 880, 1.45, M("happy"), None)], "school_snow", blur=2, post=SNOW), ECU(MCOAT, M("happy", smile=.6), "school_snow", fx=TAPE, post=SNOW)]),
    "b": SC("b", ["there", "my", "so"], [MED([(MCOAT, 540, 880, 1.5, M("happy", smile=.4), None, LEG)], "school_snow", blur=2, post=BOTH(SNOW, L("10 years old", .2, 540, 500, 84))), ECU(MCOAT, M("happy", smile=.2), "school_snow", s=3.2, fx=TAPE, post=SNOW), MED([(KAREN, 340, 920, 1.35, M("joy"), None), (SAM, 740, 930, 1.35, M("joy"), None)], "school_hall", blur=3), ECU(TESS, M("sad", smile=.3), "school_hall")]),
    "c": SC("c", [], [ECU(TESS, M("cold"), "school_snow", "KID", post=SNOW)]),
    "d": SC("d", ["no"], [ECU(MCOAT, M("shock"), "school_snow", "MOM", post=SNOW), ECU(MCOAT, M("happy", smile=.5), "school_snow", "MOM", post=SNOW)]),
    "e": SC("e", ["and", "in"], [ECU(MCOAT, M("sad", smile=.3), "school_snow", post=SNOW), MED([(MCOAT, 720, 920, 1.3, M("sad"), None, LEG)], "brick_corner", blur=1, post=SNOW), ECU(MCOAT, M("sad", lid=.4), "brick_corner", post=BOTH(SNOW, SNOW), tilt=.01)]),
    "f": SC("f", ["so"], [ECU(TESS, M("neutral"), "hall"), INS(pocket_env, z=(1.0, 1.06))]),
    "g": SC("g", ["but", "only"], [INS(pocket_env, z=(1.1, 1.2)), ECU(TESS, M("worried"), "hall", lookY=.8), ECU(TESS, M("shock"), "hall", lookY=.8)]),
    "h": SC("h", ["every", ("every", None, 1)], [INS(receipts, z=(1.0, 1.05)), ECU(MCOAT, M("sad", smile=.3), "living_dark"), MED([(MCOAT, 380, 880, 1.45, M("happy", smile=.6), None), (TESS, 740, 960, 1.3, M("joy"), None)], "living", blur=3, fg=lambda c, lt, d: gift_box(c, 560, 1270, .9))]),
    "i": SC("i", [], [ECU(TESS, M("crying"), "hall", dark=.2)]),
    "j": SC("j", ["and"], [ECU(TESS, M("hopeful"), "street_night"), MED([(TESS, 330, 960, 1.3, M("worried", smile=.3), None, LEG), (MCOAT, 780, 900, 1.35, M("shock"), None, LEG)], "brick_corner", blur=1, fg=lambda c, lt, d: gift_box(c, 400, 1290, 1.0), post=SNOW)]),
    "k": SC("k", ["and", "right", ("what", 1)], [ECU(MNEW, M("crying", smile=.4), "brick_corner", post=SNOW), MED([(TESS, 360, 960, 1.3, M("happy", smile=.6), None, LEG), (MNEW, 700, 880, 1.45, M("happy", tear=.4, smile=.8), None, LEG)], "school_snow", blur=2, post=SNOW),
        MED([(KAREN, 150, 940, 1.0, M("shock"), None), (TESS, 440, 960, 1.25, M("joy"), None), (MNEW, 740, 880, 1.4, M("joy"), None), (SAM, 980, 950, 1.0, M("shock"), None)], "school_snow", blur=3, post=SNOW), ENDC("THE END", "Tag her. Thank her.", MED([(TESS, 360, 960, 1.3, M("joy"), None), (MNEW, 700, 880, 1.45, M("joy"), None)], "school_snow", blur=4))]),
}
