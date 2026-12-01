exec(open("/home/claude/short/ph_common.py").read())
HEADER = ("DAD'S SECRET PHONE", "PART 1")
HOOK = [("MY DAD HAD", (1, 1, 1)), ("A SECRET PHONE", (1, 0.86, 0.15))]
END_LINES = [("Who is she?", 92, (1, 1, 1)), ("Part 2 is coming", 80, (1, 0.86, 0.15)), ("Follow Paper & Plot", 52, (1, 1, 1)), ("This story is fiction.", 36, (0.8, 0.8, 0.8))]
SHOTS = [
 ("a0","a",0.0,D,"Early morning in a cozy suburban hallway, the father in a navy suit adjusts his tie in a mirror, holding a coffee mug, warm sunrise light.","in",["warm","dust"]),
 ("a1","a","Suit",D,"Close-up of the father's hands tightening a dark red tie over a white shirt and navy suit, morning light.","hold",["warm"]),
 ("a2","a","In",D,"The father walks out of the front door of a suburban house with a briefcase and coffee, wall clock by the door shows half past seven, bright morning.","out",["warm"]),
 ("b0","b",0.0,E,"Inside a parked car, the teenage girl leans over the passenger seat and opens the glove box, finding a cheap black phone hidden under papers.","in",[]),
 ("b1","b",("I",0,1),E,"Close-up of the girl's hand holding a cheap black phone from the glove box, she looks at it curiously.","hold",[]),
 ("b2","b","Until",E,"Close-up: the black phone suddenly lights up and buzzes in the girl's hand inside the dim car, her eyes widen.","in_fast",["shake"]),
 ("c0","c",0.0,E,"Dim car interior at dusk, blurred, the girl's shocked face lit by a phone screen in the background.","in",[("msg",("M",[(4.1,"Same place tomorrow?"),(6.1,"Please don't tell your wife.")]))]),
 ("d0","d",0.0,MO,"A bright cozy kitchen, the mother sits at the table writing a party plan, balloons and a banner box next to her, she smiles happily.","in",["warm"]),
 ("d1","d","She",MO,"Close-up of the mother smiling lovingly at a framed wedding photo of herself and her husband, warm kitchen light.","hold",["warm"]),
 ("d2","d","I",E,"The teenage girl stands in the kitchen doorway, holding the black phone behind her back, guilty and worried.","in",[]),
 ("e0","e",0.0,E,"The teenage girl rides her bicycle down a suburban street in the morning, following a gray sedan at a distance, autumn trees.","left",["leaves"]),
 ("f0","f",0.0,D,"A gray sedan drives past a tall glass office building without stopping, the father visible at the wheel, morning city street.","right",[]),
 ("f1","f",("he",0,1),D,"In a quiet park parking lot across town, the father sits in his car and pulls off his red tie, looking tired.","in",["leaves"]),
 ("f2","f","and",D,"Wide shot: the father in his suit sits alone on a wooden park bench under golden autumn trees, an empty path ahead.","out",["leaves"]),
 ("g0","g",0.0,E,"The teenage girl hides behind a thick tree with her bike, peeking at a distant park bench, autumn leaves.","hold",["leaves"]),
 ("g1","g","Two",D,"The father still sits on the park bench, later in the day, long shadows, pigeons around his feet.","in",["leaves"]),
 ("g2","g","He",D,"Close-up of the father on the bench looking at his wristwatch nervously, waiting.","in",[]),
 ("h0","h",0.0,GM,"An old woman in a long beige coat and bright blue scarf walks slowly along a park path toward a bench, autumn leaves.","left",["leaves"]),
 ("h1","h","Gray",GM,"Close-up of the old woman's kind wrinkled face in an autumn park, golden trees behind her, gray hair in a bun, nervous hopeful eyes, blue scarf.","in",[]),
 ("h2","h","A",GM,"Close-up of a bright blue knitted scarf and the old woman's trembling hands holding a small handbag.","hold",["dust"]),
 ("i0","i",0.0,["dad","gma"],"In the park, the father stands up from the bench as the old woman in the blue scarf reaches him.","in",["leaves"]),
 ("i1","i","and",["dad","gma"],"The father hugs the old woman in the blue scarf tightly, both with eyes closed, emotional, golden park light.","in_fast",["warm","leaves"]),
 ("i2","i","Like",E,"The teenage girl behind a tree covers her mouth in shock, wide eyes.","in",["leaves"]),
 ("j0","j",0.0,E,"Over-the-shoulder from behind the auburn-haired girl in the green cardigan: her hands hold up a phone; on its screen and in the distance, the bearded father in the navy suit hugs the old woman in the blue scarf by a park bench.","hold",["shake","leaves"]),
 ("k0","k",0.0,["dad","gma"],"A hand holds a phone in a dark park at dusk, the phone screen shows a photo of the bearded father in a navy suit hugging the old woman in a blue scarf.","in",["dark"]),
]
