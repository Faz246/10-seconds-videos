"""Why lava shoots up like a fountain: rewind underground and ride the magma up for ten seconds."""
from lib import *
import random
W,H,D=1080,1920,13.8
A0,A1=1.7,11.7; YL=('#ffffff','#ffc23a')
R=random.Random(7); P=[(R.random(),R.gauss(0,1),R.random(),R.random()) for _ in range(1000)]
B=[(R.random(),R.random(),R.random()) for _ in range(90)]; RK=[(R.random(),R.random(),R.random(),R.random()) for _ in range(120)]
GY=1420
def ground(c,t):
    vgrad(c,W,H,[(0,'#1a0f2b'),(.45,'#5a1d3a'),(.74,'#c2452a')],0,GY+40)
    for i in range(40): disc(c,(i*271)%W,(i*163)%700,2.2,'#ffffff',.3+.3*sin(t*2+i))
    poly(c,[(0,1330),(180,1290),(420,1350),(700,1300),(900,1340),(W,1300),(W,H),(0,H)],'#3a1526')
def fountain(c,t,p):
    """p: strength 0..1"""
    x0=540; glow(c,x0,GY-430*p,760*p+80,'#ff5a1a',.55*p); glow(c,x0,GY-150,420*p+60,'#ffb03a',.5*p)
    g=1150; vm=1500*p
    # smoke
    for i in range(16):
        q=(t*.12+i/16)%1; glow(c,x0+120+260*q*q+60*sin(i*2),GY-300-1150*q,130+260*q,'#1c1020',.42*(1-q)*cl(q*6)*p,False)
    for ph,sx,sp,sz in P:
        v=vm*(.55+.45*sp); life=2*v/g; 
        if life<.05: continue
        a=((t+ph*7)%life)/life; tt=a*life; y=GY-(v*tt-g*tt*tt/2); x=x0+sx*(26+118*a*(1.25-sp*.5)); 
        vy=v-g*tt; L=.045; col=mix(hx('#fff0a8'),hx('#ff4a12'),cl(a*1.25)) if a<.8 else mix(hx('#ff4a12'),hx('#8a1c10'),(a-.8)*5)
        line(c,[(x,y),(x-sx*3,y+vy*L)],col,3.5+9*sz*sz*(1-.35*a),.92)
    for i in range(70): # hot core
        q=i/69; w=50*(1-q)**.8+3; glow(c,x0+9*sin(t*17+i*.5)*q,GY-q*800*p,w*1.9,mix(hx('#fff3c0'),hx('#ff9a2a'),q),.42*(1-q*.7))
def cone(c,t,p):
    poly(c,[(0,1560),(250,GY+60),(430,GY-20),(650,GY-20),(850,GY+70),(W,1540),(W,H),(0,H)],'#1b0d16')
    for s,k in((-1,0),(1,1.3)):
        pts=[(540+s*90,GY-18),(540+s*210,GY+90),(540+s*190,GY+210),(540+s*330,GY+350),(540+s*300,H+20)]
        line(c,pts,'#ff5a1a',44*p,.9,True); line(c,pts,'#ffd35a',16*p,.7+.3*sin(t*5+k),True)
    line(c,[(430,GY-18),(540,GY-6),(650,GY-18)],'#ffd35a',22,p,True)
def under(c,t):
    u=cl((t-A0)/(A1-A0)); # 0 deep, 1 surface
    s=6000*(.35*u+.65*u**2.4)
    vgrad(c,W,H,[(0,mix(hx('#2a1a2c'),hx('#4a2a30'),u)),(1,mix(hx('#170d1e'),hx('#38202a'),u))])
    for a,b,w,h in RK:
        y=(b*2600+s)%2600-300; x=a*W; blob(c,[(x-90-60*w,y),(x-30,y-50-40*h),(x+80+50*w,y-20),(x+60,y+60+30*h),(x-40,y+50)],'#5a3640' if w>.5 else '#22141f',.38)
    for i in range(6): y=(i*460+s)%2760-300; line(c,[(-20,y),(270,y+50),(540,y+10),(820,y+70),(1100,y+20)],'#7a4a48',10,.35,True)
    wv=lambda y:14*sin(y*.006-s*.006); hw=lerp(170,215,u)
    L=[(540-hw+wv(y),y) for y in range(-60,H+80,60)]; Rr=[(540+hw+wv(y+300),y) for y in range(H+60,-80,-60)]
    c.new_path(); c.move_to(*L[0]); [c.line_to(*q) for q in L[1:]+Rr]; c.close_path(); src(c,'#ff7a1e',.25); c.set_line_width(70); c.stroke_preserve()
    g=cairo.LinearGradient(540-hw,0,540+hw,0)
    for q,col in((0,'#b3200e'),(.25,'#ff5a14'),(.5,'#ff9a2a'),(.75,'#ff5a14'),(1,'#b3200e')): g.add_color_stop_rgba(q,*hx(col))
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    for i in range(16): # streaks show speed
        x=540+(i/15-.5)*hw*1.8; L_=60+420*u*u; y=((i*317)-s*0+t*(120+2600*u*u))%(H+500)-250; y=H-y; line(c,[(x,y),(x,y+L_)],'#ffd87a',7,.35)
    n=int(lerp(26,90,u))
    for i,(a,b,z) in enumerate(B[:n]):
        r=lerp(5,78,u**1.9)*(.45+.75*z); x=540+(a-.5)*2*(hw-r*.7)+8*sin(t*4+i); sp=70+1500*u*u*(.6+.5*z); 
        # integrate rise so that speed changes stay smooth
        up=(t-A0)*70+1500*(.6+.5*z)*(A1-A0)*u**3/3; y=H+100-((b*(H+200)+up)%(H+200))
        disc(c,x,y,r,'#fff1c0',.30); c.new_path(); c.arc(x,y,r,0,7); c.set_line_width(max(2.5,r*.10)); src(c,'#fff6d8',.95); c.stroke(); disc(c,x-r*.35,y-r*.35,r*.17,'#ffffff',.95)
    c.restore()
    if t>1.95: rrect(c,70,205,940,235,40,'#12080f',.66*cl((t-1.95)/.2))
    # pressure bar
    rrect(c,70,760,62,640,31,'#000000',.45); h=max(62,640*(1-u)); rrect(c,70,1400-h,62,h,31,mix(hx('#58d6ff'),hx('#ff4a4a'),1-u)); 
    with at(c,176,1080,1,-pi/2): text(c,'PRESSURE',0,0,44,'#ffffff',sh=3)
    n=max(1,math.ceil(10*(1-u)-1e-6)); ph=(t-A0)%1; k=1+.2*(1-ez(ph/.3))
    disc(c,905,860,104,'#000000',.5); text(c,str(n),905,860+58*k,150*k,'#ffc23a' if n>3 else '#ff5a3a','Anton')
def fr(c,t):
    if t<A0+.25:
        k=io((t-1.35)/.6); y=-lerp(0,2100,k)
        if k<1:
            with at(c,0,y): ground(c,t); fountain(c,t,1); cone(c,t,1)
        if k>0:
            c.save(); c.rectangle(0,max(0,1960+y),W,H); c.clip(); under(c,max(t,A0)); c.restore()
        say(c,t,-.6,1.5,['Why does lava','do [THIS]?'],330,136,YL,'Anton')
    elif t<A1: 
        under(c,t)
        say(c,t,1.95,4.9,['Deep down, gas is','[dissolved] in magma'],300,82,YL)
        say(c,t,5.0,8.1,['As it rises, the','[pressure drops]'],300,86,YL)
        say(c,t,8.2,A1,['Gas bubbles [swell]','and push the lava out'],300,80,YL)
        w=cl((t-(A1-.18))/.18); 
        if w>0: c.rectangle(0,0,W,H); src(c,'#fff2c8',w); c.fill()
    else:
        u=t-A1; p=lerp(.35,1,ez(u/.7)); q=14*(1-cl(u/.6)); 
        with at(c,q*sin(t*70),q*cos(t*63)): ground(c,t-D); fountain(c,t-D,p); cone(c,t-D,1)
        w=1-cl(u/.25)
        if w>0: c.rectangle(0,0,W,H); src(c,'#fff2c8',w); c.fill()
        say(c,t,A1+.1,D+1,['Like a [shaken soda]!'],300,96,YL,'Anton'); say(c,t,A1+.55,D+1,['Kīlauea, Hawaii: over 200 m'],395,54,'#ffffff')
if __name__=='__main__': main('mon_lava',fr,W,H,D,[0,1.2,1.65,2.6,4.6,6.5,8.8,10.8,11.85,13.7],lambda p:score(p,D,[(36,43,48,51),(36,43,50,55),(39,46,51,55),(34,41,46,50)],.24,arp=.06,bed=.12,hits=(0,2,11.7,11.95),swell=(1.7,11.7),amb=(30,.16),ticks=[(A0+i,i>=7) for i in range(10)]))
