exec(open("/home/claude/short/x_voices.py").read())
SCENES = [
    S("a", ("N", "Our bus driver stops at an empty corner every morning. And waits. For one whole minute.")),
    S("b", ("N", "Nobody lives there. Nobody gets on. Rain, snow, it doesn't matter. He opens the door, and he waits.")),
    S("c", ("N", "Kids yell at him. We're late because of it. He never says a word.")),
    S("d", ("N", "One day I sat behind him and asked.", 0.2), ("KID", "Mr. Joe, who are we waiting for?")),
    S("e", ("DRV", "Fifteen years ago, a boy lived here. He was late every day. So I drove off without him. Every day.")),
    S("f", ("N", "Then Mr. Joe found out why. The boy's mom was sick. He was making breakfast for three little sisters.")),
    S("g", ("DRV", "After that, I gave him one minute. Every morning. Until the day they moved away.")),
    S("h", ("N", "The boy never got to say goodbye. So Mr. Joe kept waiting.")),
    S("i", ("N", "Last Friday was his last day before retirement. He stopped at the corner. He opened the door. One minute.")),
    S("j", ("N", "And someone got on. A tall man in a driver's uniform.", 0.3), ("MAN", "Sorry I'm late, Mr. Joe.")),
    S("k", ("N", "He was the new driver. And on Monday, he stopped at the empty corner.", 0.4), ("N", "And he waited."), tail=2.2),
]
