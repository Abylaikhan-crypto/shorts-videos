MOOD = {"a":"tense","b":"tense","c":"mystery","d":"sad","e":"tense","f":"tense","g":"sad","h":"sad","i":"sad","j":"sad"}
AMB = {**{k: ("fog", .6) for k in "abcdefg"}, "h": ("room", .5), "i": ("room", .5), "j": ("room", .5)}
CUES = [("a","midnight","clock_tick",.4),("b","broke","crash",.5),("b","thomas","swell",.4),("c","uncle","hit",.5),("d","fight","thud",.5),("d","walked","steps",.4),("e","stairs","steps",.5),("f","late","hit",.5),
("g","closed","door_slam",.9),("h","ran","steps",.5),("i","letters","paper",.7),("i","stamp","thud",.8),("j","return","hit",.45),("j","final","hit",.6)]