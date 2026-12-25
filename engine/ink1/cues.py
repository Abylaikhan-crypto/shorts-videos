
import numpy as np
from scipy import signal as _s
def _alarm(n, lp=None, g=1.):
    t=np.arange(int(48000*n))/48000; x=np.sign(np.sin(2*np.pi*988*t))*.5+np.sin(2*np.pi*1976*t)*.4
    x=x*(((t%.8)<.09)|(((t%.8)>.14)&((t%.8)<.23))); x=_s.sosfilt(_s.butter(2,lp or 5200,output="sos",fs=48000),x)
    return x*g*np.minimum(1,(n-t)/.05)
def _ding():
    t=np.arange(48000*2)/48000; return sum(np.sin(2*np.pi*f*t)*np.exp(-t*q)*a for f,q,a in ((2093,3,1),(4186,5,.4),(5610,8,.25)))*np.minimum(1,t/.001)
MOOD={k:"comic" for k in "abcdefg"}; MOOD["h"]="none"; MUSIC_GAIN=1.0; CUT_WHOOSH=.05
AMB={k:("room",.6) for k in "abcdefgh"}
CUES=[("a",0.,lambda:_alarm(.5),.55),("a",1.95,lambda:_alarm(.5),.3),("b",.0,lambda:_alarm(.12),.2),("c",0.,lambda:_alarm(.9),.7),("d",3.0,"swish",.3),("e",0.,"door_open",.5),("e",2.5,"hit",.3),
("f",0.,lambda:_alarm(.25),.3),("f",1.3,"sting",.25),("g",.0,"steps",.5),("g",.5,"door_slam",.9),("g",1.05,lambda:_alarm(.9,650),1.5),("g",2.95,lambda:_alarm(.4,500),1.1),("h",1.33,"click",.8),("h",1.35,_ding,1.0),("h",2.1,"hit",.35),("h",4.2,"sting",.35)]
