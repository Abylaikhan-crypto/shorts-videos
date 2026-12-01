VOICES = {"N": ("gemini:Aoede", 1, 1, "Read as a sixteen-year-old girl telling a true story about her family to a friend: natural, quiet, a little emotional, not dramatic, not theatrical"),
          "DAD": ("gemini:Iapetus", 1, 1, "Read as a tired, emotional father in his forties, speaking softly, holding back tears"),
          "MOM": ("gemini:Sulafat", 1, 1, "Read as a warm mother in her forties, shocked but calm and quiet"),
          "JAKE": ("gemini:Puck", 1, 1, "Read as a scared eleven-year-old boy whispering"),
          "GMA": ("gemini:Vindemiatrix", 1, 1, "Read as a frail, gentle old woman in her seventies, soft and emotional")}
RADIO = []
S = lambda i, lines, tail=0.3: dict(id=i, lead=0.15, tail=tail, lines=lines, sfx=[])
