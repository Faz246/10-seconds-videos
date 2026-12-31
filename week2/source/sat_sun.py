"""Timely quiz: Earth is closest to the Sun in early January, so why is it winter in the north?"""
from lib import *
import random
W,H,D=1080,1920,14
T=10.0; IN='#140f33'; OR='#ffb03b'
R=random.Random(4); ST=[(x,y,s) for x,y,s in [(R.random()*W,R.random()*H,R.random()) for _ in range(190)] if not(190<y<560 or 1270<y<1690)]
def space(c,t):
    vgrad(c,W,H,[(0,'#0b0a26'),(.6,'#231650'),(1,'#4a1f57')])
    for x,y,s in ST: disc(c,x,y,1.4+2*s,'#ffffff',.25+.5*abs(sin(t*1.3+x)))
def sunb(c,x,y,r,t):
    glow(c,x,y,r*2.1,'#ff8a1f',.75); 
    for k in range(3):
        n=48; blob(c,[(x+(r*(1.09-.05*k)+r*.035*sin(i*2.3+t*(2+k)+k*2))*cos(i*2*pi/n),y+(r*(1.09-.05*k)+r*.035*sin(i*2.3+t*(2+k)+k*2))*sin(i*2*pi/n)) for i in range(n)],['#ff7a1a','#ff9a26','#ffc23f'][k],[.55,.8,1][k])
    g=cairo.RadialGradient(x-r*.2,y-r*.2,r*.1,x,y,r); g.add_color_stop_rgba(0,1,.97,.75,1); g.add_color_stop_rgba(.7,1,.83,.35,.7); g.add_color_stop_rgba(1,1,.6,.15,0); c.set_source(g); c.arc(x,y,r,0,7); c.fill()
    for i in range(9): a=i*2.4+t*.05; q=.25+.6*((i*.37)%1); disc(c,x+r*q*cos(a),y+r*q*sin(a),r*.035*(1+i%3*.4),'#f08a1c',.5)
LAND=[[(-.55,-.5),(-.2,-.72),(.05,-.55),(-.05,-.3),(-.25,-.12),(-.4,-.25)],[(-.22,-.02),(.05,.08),(.02,.4),(-.12,.68),(-.22,.35)],[(.25,-.62),(.6,-.5),(.78,-.2),(.5,-.12),(.42,.1),(.3,-.1)],[(.38,.3),(.62,.28),(.66,.46),(.44,.5)]]
def earth(c,x,y,r,t,tilt=-.41,snow=1,sunang=None):
    """sunang: direction of the Sun, used for the night side"""
    glow(c,x,y,r*1.35,'#6fc3ff',.35)
    c.save(); c.translate(x,y); c.new_path(); c.arc(0,0,r,0,7); c.clip(); src(c,'#2478c8'); c.paint()
    c.save(); c.rotate(tilt); o=(t*.22)%2
    for dx in(-2+o,o,-4+o):
        for L in LAND: blob(c,[((p+dx)*r,q*r) for p,q in L],'#4fae5b')
    if snow:
        blob(c,[(-1.2*r,-1.2*r),(1.2*r,-1.2*r),(1.2*r,-.60*r),(.5*r,-.52*r),(0,-.62*r),(-.5*r,-.5*r),(-1.2*r,-.62*r)],'#ffffff',.95)
    blob(c,[(-r,1.2*r),(-.7*r,.86*r),(0,.8*r),(.7*r,.86*r),(r,1.2*r)],'#ffffff',.95); c.restore()
    if sunang is not None:
        g=cairo.LinearGradient(cos(sunang)*r*.35,sin(sunang)*r*.35,-cos(sunang)*r*.55,-sin(sunang)*r*.55); g.add_color_stop_rgba(0,.02,.02,.1,0); g.add_color_stop_rgba(1,.02,.02,.1,.78); c.set_source(g); c.paint()
    c.restore()
def flake(c,x,y,r,rot,a):
    with at(c,x,y,1,rot):
        for i in range(3): q=i*pi/3; line(c,[(-r*cos(q),-r*sin(q)),(r*cos(q),r*sin(q))],'#ffffff',r*.22,a)
def snowf(c,t,a):
    for i in range(46): x=(i*197+40*sin(t+i))%W; y=(i*311+t*(170+i%5*40))%H; flake(c,x,y,9+i%4*4,t+i,a*(.5+.1*(i%5))*(.0 if 190<y<570 else 1))
OX,OY,A,B,F=540,1010,400,250,70
def orb(m): # m: 0 = January (nearest), 1 = July; the Sun sits left of centre
    q=pi+m*pi; return OX+A*cos(q),OY+B*sin(q)
def fr(c,t):
    space(c,t); Y=('#ffffff',OR)
    if t<3.0:
        k=io((t-2.4)/.6)
        sunb(c,lerp(960,OX-190,k),lerp(1500,OY,k),lerp(560,120,k),t)
        ex,ey=orb(0); bx=300+10*sin(t); by=900+lerp(-30,30,cl(t/2.4)); earth(c,lerp(bx,ex,k),lerp(by,ey,k),lerp(205,46,k),t,-.41 if k<.5 else -.41,sunang=lerp(.72,0,k))
        snowf(c,t,1-k)
        say(c,t,-.6,2.6,['Closest to the Sun.','[Why winter?]'],320,118,Y,'Anton')
    elif t<T:
        u=t-3.0; k=io(cl((u-1.4)/3.4)) if u<5.2 else 1-io((u-5.2)/1.8); 
        c.save(); c.translate(OX,OY); c.scale(A,B); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_line_width(5); src(c,'#ffffff',.3); c.set_dash([14,14],t*40); c.stroke(); c.set_dash([])
        sx=OX-190; sunb(c,sx,OY,120,t); ex,ey=orb(k)
        line(c,[(sx,OY),(ex,ey)],OR,6,.85); earth(c,ex,ey,46,t,-.41,sunang=math.atan2(OY-ey,sx-ex))
        d=147.1+5*(1-cos(k*pi))/2
        text(c,'January',OX-A+20,OY+170,42,'#ffffff',a=.9*(1-k)+.35); text(c,'July',OX+A-10,OY+110,42,'#ffffff',a=.35+.6*k)
        text(c,'orbit not to scale',OX+150,OY+175,34,'#ffffff',a=.55); text(c,f'{d:.1f} million km',OX,OY-300,72,OR,'Anton',sh=4)
        say(c,t,3.0,99,['We’re nearest in January.','So [why is the north cold?]'],300,72,Y)
        for i,s in enumerate(['A   Earth leans','B   The Sun gets weaker','C   Clouds block the heat']):
            q=ez((u-.5-.18*i)/.35)
            if q>0: rrect(c,120-60*(1-q),1310+i*98,790,82,41,'#ffffff',.13*q); text(c,s,165-60*(1-q),1368+i*98,50,'#ffffff',al='l',a=q)
    if t>=T:
        u=t-T; g=ez(u/.5); ex,ey,r=600,1010,300
        # parallel sunlight from the left
        for i in range(9):
            y=ey-r*.92+i*r*.23; dx=math.sqrt(max(0,r*r-(y-ey)**2)); x1=ex-dx-10; nrt=i<4
            for z in range(3):
                q=(u*.9+z/3+i*.07)%1; a=lerp(-60,x1-60,q); line(c,[(a,y),(a+46,y)],OR,13 if not nrt else 9,.95*g*(1 if not nrt else .55))
        sunb(c,-210,ey,300,t)
        earth(c,ex,ey,r,t,.41,sunang=pi)   # axis leans so that the north end points away from the Sun
        with at(c,ex,ey,1,.41): line(c,[(0,-r-70),(0,-r-4)],'#ffffff',10,g); line(c,[(0,r+4),(0,r+70)],'#ffffff',10,g); line(c,[(-r,0),(r,0)],'#ffffff',4,.5*g)
        say(c,t,T+.05,D-.3,['A! Earth [leans].'],330,150,Y,'Anton')
        say(c,t,T+.8,D-.3,['The [north tips away],','so its sunlight is weak'],1460,72,Y)
        text(c,'winter',900,668,60,'#ffffff',a=ez((u-.7)/.3)*cl((D-.3-t)/.2),sh=3); text(c,'summer',250,1345,60,OR,a=ez((u-1.6)/.3)*cl((D-.3-t)/.2),sh=3)
        b=io((t-(D-.3))/.3)
        if b>0: snowf(c,t-D,b)
    # ten small suns go out, one a second
    if t<T:
        n=10-t; rrect(c,115,1595,850,90,45,'#0b0a26',.6)
        for i in range(10):
            on=cl((n-i)*4); x=165+i*83; y=1640
            disc(c,x,y,23,'#ffffff',.14); 
            if on>0: glow(c,x,y,52*on,'#ff9a26',.6); disc(c,x,y,23*on,OR if n>3 else '#ff5a3c')
if __name__=='__main__': main('sat_sun',fr,W,H,D,[0,1.5,2.7,3.6,5.5,7.8,9.8,10.2,11.5,13.4],lambda p:score(p,D,[(45,52,57,60),(41,48,53,57),(48,55,60,64),(43,50,55,59)],.28,arp=.08,bed=.12,hits=(0,3.0,10.05),swell=(3.0,10),ticks=[(i,i>=7) for i in range(10)]))
