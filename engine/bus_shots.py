exec(open(f"{HERE}/x_common.py").read())
HEADER = ["THE EMPTY BUS STOP", "FULL STORY"]; END_T = LE("k", 1) + 0.3
HOOK = [("HE WAITS HERE", (1, 1, 1)), ("EVERY MORNING.", (1, 1, 1)), ("FOR NOBODY.", (1, 0.3, 0.3))]
SHOTS = {
    "a": SC("a", ["and", "for"], [INS(bus_out(-900, 0)), SET("bus_door", z=(1.0, 1.1)), INS(clock_min)]),
    "b": SC("b", ["rain", "snow", "he"], [SET("corner", z=(1.1, 1.3)), INS(bus_out(0, 0, "rain")), INS(bus_out(0, 0, "snow")), ECU(JOE, M("neutral"), "bus_int", blur=6)]),
    "c": SC("c", ["he"], [MED([(LEO, 260, 960, 1.2, M("angry"), None), (KAREN, 560, 940, 1.2, M("angry"), None, UP), (SAM, 840, 960, 1.2, M("angry"), None)], "bus_int", blur=3, amp=3), ECU(JOE, M("sad", lid=.4), "bus_int", blur=6)]),
    "d": SC("d", ["mr"], [MED([(JOE, 370, 880, 1.45, M("neutral"), None), (LEO, 760, 980, 1.25, M("worried"), None)], "bus_int", blur=3), ECU(LEO, M("worried"), "bus_int", "KID", blur=6)]),
    "e": SC("e", ["he", "so"], [ECU(JOE, M("sad"), "bus_int", "DRV", blur=6), MED([(BOYL, 540, 920, 1.4, M("scared"), None, dict(legs=True, tilt=.12, **UP))], "corner", blur=3, post=L("15 years ago", .2, 540, 500, 80)), INS(bus_out(0, 1300))]),
    "f": SC("f", ["the", "he"], [ECU(JOE, M("shock"), "corner"), ECU(BOYL, M("sad"), "kitchen"), MED([(BOYL, 250, 860, 1.3, M("happy"), None, dict(lookY=.6))] + [(SIS(i), 500 + i * 200, 1020, .85, M("happy"), None) for i in range(3)], "kitchen", blur=3, fg=TBL(1230, (.62, .42, .26)))]),
    "g": SC("g", ["every", "until"], [ECU(JOE, M("happy", smile=.4), "bus_int", "DRV", blur=6), MED([(BOYL, 540, 900, 1.4, M("joy"), None, LEG)], "bus_door", blur=2), ECU(JOE, M("sad"), "bus_int", "DRV", blur=6)]),
    "h": SC("h", ["so"], [SET("corner", z=(1.0, 1.15)), ECU(JOE, M("sad", tear=.4), "bus_door")]),
    "i": SC("i", ["he", ("he", None, 1), "one"], [ECU(JOE, M("sad", smile=.3), "bus_int", blur=6), INS(bus_out(-500, 0)), SET("bus_door", z=(1.0, 1.12)), INS(clock_min)]),
    "j": SC("j", ["a", "sorry"], [ECU(JOE, M("shock"), "bus_int", blur=6), MED([(NEWD, 540, 860, 1.5, M("happy", smile=.4), None, LEG)], "bus_door", blur=2), ECU(NEWD, M("happy", tear=.4, smile=.6), "bus_door", "MAN")]),
    "k": SC("k", ["and", ("and", 1)], [MED([(JOE, 370, 880, 1.45, M("crying", smile=.3), None), (NEWD, 730, 870, 1.45, M("joy"), None)], "bus_door", blur=4), INS(bus_out(-700, 0)),
        ENDC("THE END", "Would YOU wait?", SET("bus_door", z=(1.0, 1.1)))]),
}
