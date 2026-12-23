exec(open(f"{HERE}/x_common.py").read())
HEADER = ["MY TEACHER FAILED ME", "FULL STORY"]; END_T = LE("k", 1) + 0.6
HOOK = [("SHE GAVE ME AN F.", (1, 0.3, 0.3)), ("FIVE TIMES.", (1, 1, 1)), ("ON PURPOSE.", (1, 0.86, 0.15))]
SHOTS = {
    "a": SC("a", ["five"], [INS(essay), INS(lambda c, lt, d: essay(c, lt, d, n=5))]),
    "b": SC("b", ["i", ("and", None, 1)], [MED([(SAM, 300, 940, 1.3, M("joy"), None, UP), (KAREN, 760, 940, 1.3, M("joy"), None, UP)], "classroom", blur=3), ECU(OWEN, M("worried"), "classroom"), INS(essay, z=(1.1, 1.25))]),
    "c": SC("c", [1.3, "cried", ("hated")], [ECU(OWEN, M("angry"), "ruby_room_night", lookY=.8), INS(lambda c, lt, d: essay(c, lt, d, n=3)), ECU(OWEN, M("crying"), "school_hall", dark=.25), ECU(REED, M("cold"), "classroom", glasses=True)]),
    "d": SC("d", [], [ECU(OWEN, M("angry", tear=.4), "classroom", "BOY")]),
    "e": SC("e", ["this"], [ECU(REED, M("neutral"), "classroom", "TEA", glasses=True), ECU(REED, M("sad", smile=.2), "classroom", "TEA", glasses=True)]),
    "f": SC("f", ["thing", "we"], [ECU(OWEN, M("sad"), "car_night", lookY=.8), ECU(OWEN, M("crying"), "car_night", lookY=.4), INS(car_sleep)]),
    "g": SC("g", [("the", None, 0), "new"], [MED([(OWEN, 540, 900, 1.45, M("worried"), None, dict(legs=True, tilt=.12))], "classroom", blur=3), SET("classroom", z=(1.0, 1.15)), MED([(SUBT, 380, 880, 1.45, M("happy"), None), (OWEN, 760, 960, 1.3, M("shock"), None)], "classroom", blur=3)]),
    "h": SC("h", ["with"], [MED([(OWEN, 540, 900, 1.45, M("worried"), None, LEG)], "school_hall", blur=3), INS(lambda c, lt, d: (c.set_source_rgb(.28, .36, .5), c.paint(), c.save(), c.translate(540, 850), c.rotate(-.05), c.scale(1.35, 1.35), env_shape(c, name="Owen Miller") if False else (c.rectangle(-330, -200, 660, 400), fs(c, (.88, .74, .5), 6), hand(c, "Owen", 0, 25, 96)), c.restore()))]),
    "i": SC("i", ["ten", "but"], [ECU(OWEN, M("shock"), "school_hall"), INS(text_card([("1st PLACE", 120, (1, .86, .15)), ("$10,000", 170, (1, 1, 1))], (.12, .30, .24))), ECU(OWEN, M("worried"), "school_hall")]),
    "j": SC("j", [1.0, "on"], [ECU(REED, M("happy", smile=.3), "classroom", glasses=True), SET("street_night", z=(1.0, 1.25)), ECU(REED, M("hopeful", smile=.4), "car_night", glasses=True)]),
    "k": SC("k", ["with", "now"], [ECU(OWEN, M("hopeful", tear=.4), "school_hall", lookY=.7), INS(lambda c, lt, d: essay(c, lt, d, "A+", None)), INS(lambda c, lt, d: (essay(c, 9, d, "A+", None if lt < .1 else "Now you're ready.") if CUR["t"] < END_T - .1 else None, ENDC("THE END", "Who believed in YOU?", ECU(OWEN, M("happy", tear=.4, smile=.8), "classroom"))(c, lt, d) if CUR["t"] >= END_T - .1 else None))]),
}
