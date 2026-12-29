"""12 s loop cut of whale.py: the last frame runs into the first."""
from lib import *
from animals import sperm,diver
from whale import sea,pod,bub,W,H
D=12
Y=('#ffffff','#ffe27a')
def pods(c,t,z):
    sea(c,t)
    with at(c,540-540*z,1130-1010*z,z): pod(c,t)
def fr(c,t):
    if t<4.4:
        pods(c,t,lerp(1.25,1.02,io(t/4.4)))
        say(c,t,-.6,2.1,['These whales','are [not dead].'],320,120,Y,'Anton')
        say(c,t,2.15,4.4,['They’re [asleep].'],360,150,Y,'Anton')
        if t>2.3:
            for i in range(3):
                q=((t-2.3)*.45+i/3)%1; text(c,'z',700+90*q+20*sin(q*8),760-220*q,60+50*q,'#ffffff','Poppins',a=sin(q*pi)*.9)
    elif t<7.1:
        u=t-4.4; sea(c,t)
        with at(c,600,1090,1.0+.05*u,pi/2+.03*sin(t*.5)): sperm(c,t*.4)
        with at(c,175+45*u,1150+10*sin(t),.62,0,.62): c.scale(-1,1); diver(c,t)
        say(c,u,.0,2.7,['They nap [upright],','near the surface'],310,92,Y)
        text(c,'diver, for scale',230,1290,42,'#dff6ff',a=ez((u-.3)/.4))
    elif t<9.7:
        u=t-7.1; sea(c,t,.25*io(u))
        with at(c,540,1130,.8,pi/2+.03*sin(t*.5)): sperm(c,t*.3)
        bub(c,540,700,t,10,.8)
        m=lerp(0,12.5,io((u-.1)/1.3)); x,y=540,1130
        c.new_path(); c.arc(x,y,470,0,2*pi); c.set_line_width(16); src(c,'#ffffff',.16); c.stroke()
        c.new_path(); c.arc(x,y,470,-pi/2,-pi/2+2*pi*m/60); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); src(c,'#ffe27a'); c.stroke()
        for i in range(12): q=i*pi/6; line(c,[(x+432*sin(q),y-432*cos(q)),(x+448*sin(q),y-448*cos(q))],'#ffffff',6,.5)
        say(c,u,.0,2.6,['Each nap lasts only','[10 to 15 minutes]'],310,86,Y)
    else:
        u=t-9.7; pods(c,t-D,lerp(1.32,1.25,io(u/2.3)))
        say(c,u,.0,2.3,['They sleep only about','[7%] of the day'],310,86,Y)
if __name__=='__main__': main('thu_whale_v2',fr,W,H,D,[0,1,2.3,3.5,4.7,6.8,7.5,9.2,10.2,11.97],lambda p:score(p,D,[(41,48,55,60),(38,45,53,57),(43,50,57,62),(36,48,52,55)],.375,arp=.07,bed=.14,hits=(0,2.15,7.1),swell=(4.4,9.7),amb=(60,.10)))
