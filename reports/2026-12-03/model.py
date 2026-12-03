# ZEUS 2026-12-03: conditional model, not hardware data
from math import pi, isclose
def budget(p,h,m=0,mh=0):
    gross=p*h+m*mh
    stored=p*h*.72+m*mh*.9-0.0002088
    usb=max(0,stored)*.765
    return gross,stored,usb,usb/15*100,(p*.72+m*.9)*.765/5
def motion(f,x):
    return .5*.02*(2*pi*f*x)**2*.45
cases=[("sun",1.76,1,0,0),("shade",.176,3,0,0),("indoor",.000752,8,0,0),("hand",.000188,8,motion(2,.005),2),("pocket",0,0,motion(2,.005),2),("desk",.000752,8,motion(10,.0001),8),("dark",0,0,0,0),("foldable",5.28,1,0,0)]
if __name__=="__main__":
    assert budget(0,0)[2]==0
    assert isclose(budget(1.76,1)[2],.969248268)
    assert isclose(motion(4,.005),.00007106115168784338)
    assert all(budget(*c[1:])[2]<=budget(*c[1:])[0] for c in cases)
    for c in cases: print(c[0],*budget(*c[1:]))
