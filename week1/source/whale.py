from lib import *
from animals import sperm,diver
W,H,D=1080,1920,23.5
PODS=[(230,1010,.62,.2),(860,960,.66,1.3),(560,1080,.98,0),(120,1250,.36,2),(985,1330,.38,2.6),(395,860,.3,.8),(705,830,.28,1.9)]
def sea(c,t,dark=0):
    vgrad(c,W,H,[(0,mix(hx('#5fc3dc'),hx('#143a58'),dark)),(.35,mix(hx('#1d7fae'),hx('#0c2944'),dark)),(1,mix(hx('#062a4e'),hx('#030d1f'),dark))])
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for i in range(9):
        x=i*150-60+40*sin(t*.4+i); w=36+22*sin(i*2+t*.5); g=cairo.LinearGradient(0,0,0,1300); g.add_color_stop_rgba(0,.7,.95,1,.20*(1-dark)); g.add_color_stop_rgba(1,.7,.95,1,0)
        c.move_to(x,0);c.line_to(x+w,0);c.line_to(x+w*3-190,1300);c.line_to(x-190,1300);c.close_path();c.set_source(g);c.fill()
    c.restore()
    for i in range(46): X=(i*173+20*sin(t*.5+i))%W; Y=(i*277-t*16)%H; disc(c,X,Y,2.2+(i%3),'#dff6ff',.28)
def pod(c,t,k=1,only=None):
    for j,(x,y,s,p) in enumerate(sorted(PODS,key=lambda q:q[2])):
        if only is not None and s<only: continue
        f=cl((s-.25)/.7); body=mix(hx('#2c7096'),hx('#50697b'),f); 
        with at(c,x+12*sin(t*.5+p*3),y+22*sin(t*.55+p*2),s*k,pi/2+.05*sin(t*.4+p)): sperm(c,t*.4+p,'#%02x%02x%02x'%tuple(int(v*255) for v in body[:3]),wrk=s>.5)
def bub(c,x,y,t,n=12,s=1):
    for i in range(n):
        q=(t*.3+i/n)%1; r=(4+9*q)*s; X=x+sin(i*3+q*9)*22*s; Y=y-q*430; c.new_path(); c.arc(X,Y,r,0,7); c.set_line_width(3); src(c,'#e4fbff',.8*(1-q)); c.stroke()
def fr(c,t):
    if t<7.2:
        sea(c,t); z=lerp(1.25,1,io(t/6))
        with at(c,540-540*z,1130-1010*z,z): pod(c,t)
        say(c,t,-.4,3,['These whales','are [not dead].'],320,120,('#ffffff','#ffe27a'),'Anton')
        say(c,t,3.2,7.1,['They’re [asleep].'],360,150,('#ffffff','#ffe27a'),'Anton')
        if t>3.4:
            for i in range(3):
                q=((t-3.4)*.45+i/3)%1; text(c,'z',700+90*q+20*sin(q*8),760-220*q,60+50*q,'#ffffff','Poppins',a=sin(q*pi)*.9)
    elif t<12.4:
        u=t-7.2; sea(c,t)
        with at(c,600,1090,1.02+.02*u,pi/2+.03*sin(t*.5)): sperm(c,t*.4)
        with at(c,215+26*u,1150+10*sin(t),.62,0,.62): c.scale(-1,1); diver(c,t)
        say(c,u,.1,5.1,['Sperm whales nap [upright],','drifting near the surface'],310,76,('#ffffff','#ffe27a'))
        if u>1.2: text(c,'diver, for scale',215,1290,36,'#dff6ff',a=ez((u-1.2)/.5))
    elif t<18.2:
        u=t-12.4; sea(c,t,.25*io(u))
        with at(c,540,1130,.8,pi/2+.03*sin(t*.5)): sperm(c,t*.3)
        bub(c,540,700,t,10,.8)
        m=lerp(0,12.5,io((u-.3)/2)); x,y=540,1130
        a=.95; c.new_path(); c.arc(x,y,470,-pi/2,-pi/2+2*pi); c.set_line_width(16); src(c,'#ffffff',.16); c.stroke()
        c.new_path(); c.arc(x,y,470,-pi/2,-pi/2+2*pi*m/60); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); src(c,'#ffe27a'); c.stroke()
        for i in range(12): q=i*pi/6; line(c,[(x+432*sin(q),y-432*cos(q)),(x+448*sin(q),y-448*cos(q))],'#ffffff',6,.5)
        say(c,u,.1,2.9,['Each nap lasts only','[10 to 15 minutes]'],310,86,('#ffffff','#ffe27a'))
        say(c,u,3,5.7,['That’s about [7%]','of their whole day'],310,90,('#ffffff','#ffe27a'))
    else:
        u=t-18.2; sea(c,t,.25*(1-io(u))); pod(c,t)
        say(c,u,.1,99,['They may sleep less than','[any other wild mammal]'],300,78,('#ffffff','#ffe27a')); say(c,u,1.9,99,['How long do you sleep?'],530,64)
if __name__=='__main__': main('thu_whale',fr,W,H,D,[0,2,5,8,11,13.5,14.6,16.8,19.5,22.5],lambda p:score(p,D,[(41,48,55,60),(38,45,53,57),(43,50,57,62),(36,48,52,55)],.42,arp=.07,bed=.14,hits=(3.2,12.4,15.4),swell=(7.2,18.2),amb=(60,.10)))
