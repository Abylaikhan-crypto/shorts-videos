import numpy as np
from PIL import Image
def border(path):
    a=np.asarray(Image.open(path).convert('L')).astype(float); h,w=a.shape
    def scan(lines):
        n=0
        for l in lines:
            if l.std()<12 and l.mean()>200: n+=1
            else: break
        return n
    return scan(a[i] for i in range(h//4)), scan(a[h-1-i] for i in range(h//4)), scan(a[:,i] for i in range(w//4)), scan(a[:,w-1-i] for i in range(w//4))
def fix(path):
    t,b,l,r=border(path)
    if max(t,b,l,r)<4: return False
    im=Image.open(path); w,h=im.size; m=8
    box=(l+m if l else 0, t+m if t else 0, w-(r+m if r else 0), h-(b+m if b else 0))
    # keep 9:16 by cropping the larger side further
    bw,bh=box[2]-box[0],box[3]-box[1]
    if bw/bh>9/16: d=int(bw-bh*9/16); box=(box[0]+d//2,box[1],box[2]-d+d//2,box[3])
    else: d=int(bh-bw*16/9); box=(box[0],box[1]+d//2,box[2],box[3]-d+d//2)
    im.crop(box).resize((w,h),Image.LANCZOS).save(path); return (t,b,l,r)
if __name__=="__main__":
    import sys,glob
    for f in sys.argv[1:]:
        r=fix(f)
        if r: print("cropped",f,r)
