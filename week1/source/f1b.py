"""12.4 s loop cut of f1.py: starts and ends upside down at full speed."""
from lib import *
from f1 import f1,tunnel,gau,W,H,Y0
D=12.4
def vel(t):
    if t<1.8: return 214
    if t<2.6: return lerp(214,100,io((t-1.8)/.8))
    if t<7.3: return lerp(100,212,io((t-2.6)/4.5))
    return 214
DI=[0]
for i in range(int(D*FPS)+2): DI.append(DI[-1]+vel(i/FPS)/FPS/26)
def fr(c,t):
    v=vel(t); d=DI[min(int(round(t*FPS)),len(DI)-1)]
    rot=pi*(1-io((t-1.8)/.7)) if t<7.3 else pi*io((t-7.3)/.8)
    with at(c,540,910,1,rot):
        c.translate(-540,-910); tunnel(c,t,v,d)
        with at(c,540,Y0+3*sin(t*40)*(v/250),.92): f1(c,t,v)
    dn=(v/211)**2
    if 4.4<=t<7.3:
        A=ez((t-4.4)/.35)*cl((7.3-t)/.15)
        arrow(c,300,820,950,'#ffffff',20,A); text(c,'weight',300,790,52,'#ffffff',a=A,sh=3)
        arrow(c,720,960-140*dn,960,'#1fd1bf',26,A); text(c,'downforce',720,930-140*dn,52,'#1fd1bf',a=A,sh=3)
    if 8.1<=t<10.4:
        A=ez((t-8.1)/.3)*cl((10.4-t)/.2)
        arrow(c,300,900,1030,'#ffffff',20,A); text(c,'weight',300,1090,52,'#ffffff',a=A,sh=3)
        arrow(c,720,1040,1040-140*dn,'#1fd1bf',26,A); text(c,'downforce',720,1100,52,'#1fd1bf',a=A,sh=3)
    if 2.6<t<10.4: gau(c,v)
    b=('#ffffff','#1fd1bf')
    say(c,t,-.6,1.85,['Could an F1 car','[drive upside down?]'],290,104,b,'Anton')
    say(c,t,2.4,4.3,['Fast air [sucks it]','onto the track'],290,88,b)
    say(c,t,4.35,7.3,['More speed,','much more [downforce]'],290,84,b)
    say(c,t,7.95,10.4,['At about [210 km/h],','it can beat gravity'],290,86,b)
    say(c,t,10.4,D,['So on paper…','[yes, it could!]'],300,104,b,'Anton')
if __name__=='__main__': main('fri_f1_v2',fr,W,H,D,[0,1.5,2.1,3.3,5,7,7.7,9,11,12.36],lambda p:score(p,D,[(40,47,52,55),(40,47,52,55),(43,50,55,59),(38,45,50,54)],.19,beat=4,arp=.10,bed=.09,hits=(0,2.5,8.1,10.4),swell=(1.8,7.7),amb=(12,.12)))
