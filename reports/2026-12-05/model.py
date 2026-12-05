"""Conditional ZEUS model, 2026-12-05. Not measured hardware."""
from math import pi, isclose
def budget(pv_w=0,pv_h=0,motion_w=0,motion_h=0,teg_w=0,teg_h=0,idle_uw=8.7):
    stored=pv_w*pv_h*.72+motion_w*motion_h*.9+teg_w*teg_h*.54-idle_uw*24e-6
    return stored,max(0,stored)*.765,max(0,stored)*.9
def motion(a,f,m=.01,c=.02,eta=.45):
    v=2*pi*f*a
    return .5*c*v*v*eta,.5*m*v*v,m*(2*pi*f)**2*a
def area_required(density,idle=8.7,load=20,h=8):
    return (load*24/.9+idle*24)/(density*h*.72)
if __name__=='__main__':
    w=motion(.005,2)[0]
    for name,args in [('sun',(1.76,1)),('shade',(.176,3)),('desk',(.000752,8)),('hand',(.000188,8,w,2)),('pocket',(0,0,w,2)),('dark',()),('foldable',(5.28,4)),('thermal',(0,0,0,0,22.9e-6,8))]:
        print(name,budget(*args))
    for idle in (8.7,5.5056,3):
        print('area',idle,area_required(9.4,idle))
    assert budget()[1]==0
    assert isclose(budget(1.76,1)[1],.969248268)
    assert isclose(motion(.005,4)[0],71.06115168784338e-6)
    assert area_required(9.4,3)<area_required(9.4,8.7)
