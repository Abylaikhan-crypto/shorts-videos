import sys, glob; from PIL import Image
for p in sys.argv[1:]:
    fs = sorted(glob.glob(f"{p}/preview/*.png")); c = 9; r = -(-len(fs) // c); s = Image.new("RGB", (c * 210, r * 373), "white")
    for i, f in enumerate(fs): s.paste(Image.open(f).convert("RGB").resize((208, 370)), (i % c * 210, i // c * 373))
    s.save(f"{p}/_sheet.png")
