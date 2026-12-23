VOICES = {"N": ("af_heart", 0.97, 1.0), "GMA": ("bf_emma", 0.88, 0.96), "GPA": ("bm_george", 0.9, 0.95), "THO": ("am_michael", 0.93, 0.93),
          "MOM": ("af_sarah", 0.95, 1.0), "KID": ("af_heart", 1.0, 1.03), "BOY": ("am_puck", 1.0, 1.1), "DRV": ("am_onyx", 0.92, 0.95), "MAN": ("am_michael", 0.97, 1.0), "TEA": ("af_nova", 0.95, 0.98)}
S = lambda i, *lines, tail=0.3: dict(id=i, lead=0.12, tail=tail, lines=[(l + (0.0,)) if len(l) == 2 else l for l in lines], sfx=[])
