"""Long video: a road trip past every type of tornado. One truck, one road, twelve twisters."""
from lib import *
import random
W,H=1920,1080
GX=1330; YB=800; YT=300
Rn=random.Random(11)
PT=[(Rn.random(),Rn.random(),Rn.random(),Rn.random()) for _ in range(900)]
# ---------- static scenery, painted once per scene
SKY=dict(
 storm=[(0,'#141a26'),(.45,'#37495a'),(.74,'#8b9a86'),(.78,'#c4bd8c')],
 green=[(0,'#101c1c'),(.45,'#2b4a46'),(.72,'#7d9a72'),(.78,'#b9c08a')],
 clear=[(0,'#2f7fc0'),(.5,'#8ec5e6'),(.78,'#f6e3bd')],
 dusk=[(0,'#231a35'),(.45,'#5b3a58'),(.72,'#d07a52'),(.78,'#f3b066')],
 fire=[(0,'#1a0d12'),(.4,'#4d1c18'),(.72,'#c04a1c'),(.78,'#ff9a3a')],
 sea=[(0,'#2b5a7c'),(.5,'#7fb4c6'),(.70,'#d9e6d6'),(.78,'#e9e0c0')],
 night=[(0,'#070a14'),(.5,'#18233a'),(.78,'#3a4a5e')],
 rain=[(0,'#1a2028'),(.5,'#3a444c'),(.78,'#6d7672')])
GND=dict(storm='#4d5a35',green='#3f5a34',clear='#c99a5c',dusk='#4a3a34',fire='#2a1512',sea='#2c6a86',night='#141c1c',rain='#38433a')
def puff(c,x,y,r,col,a): glow(c,x,y,r,col,a,False)
_bg={}
def bg(name,cloud,seed):
    k=(name,cloud,seed)
    if k in _bg: return _bg[k]
    BW=W+260; s=cairo.ImageSurface(cairo.FORMAT_RGB24,BW,H); c=cairo.Context(s); r=random.Random(seed)
    vgrad(c,BW,H,SKY[name]); 
    if cloud=='storm':
        base='#0f141c' if name!='fire' else '#1a0c0c'
        for i in range(130):
            x=r.random()*BW; y=r.random()**1.3*250; puff(c,x,y,120+r.random()*150,mix(hx(base),hx('#5a6876' if name not in('fire','dusk') else '#7a4a48'),r.random()*.5),.55)
        for i in range(60): x=GX+80+r.gauss(0,300); y=270+r.random()*50-abs(x-GX)*.10; puff(c,x,y,80+r.random()*70,base,.75)
    elif cloud=='cu':
        for q in range(4):
            cx=200+q*560+r.random()*120; 
            for i in range(26): puff(c,cx+r.gauss(0,120),190-abs(r.gauss(0,60)),60+r.random()*60,'#ffffff',.6)
            for i in range(14): puff(c,cx+r.gauss(0,120),235,60,'#8c9dab',.6)
        for i in range(60): puff(c,GX+80+r.gauss(0,210),230-abs(r.gauss(0,70)),80+r.random()*60,'#e8eef2',.6)
        for i in range(46): puff(c,GX+80+r.gauss(0,200),285,70+r.random()*30,'#5f7282',.7)
    elif cloud=='shelf':
        for i in range(150): x=r.random()*BW; y=r.random()*(330-.12*abs(x-300)); puff(c,x,y,110+r.random()*110,mix(hx('#10161f'),hx('#54626e'),r.random()*.6),.6)
    elif cloud=='few':
        for i in range(12): puff(c,300+r.random()*300,150+r.random()*30,70,'#ffffff',.35)
    g=hx(GND[name]); hz=int(H*.75)
    if name=='sea':
        vgrad(c,BW,H,[(0,'#6fa9b4'),(.35,'#2c6a86'),(1,'#174a63')],hz)
        for i in range(260): x=r.random()*BW; q=r.random(); y=hz+6+q*q*230; line(c,[(x,y),(x+20+60*q,y)],'#cfe8ea',1.5+3*q,.22)
    else:
        pts=[(x,hz-10-26*abs(sin(x*.0021+seed))-8*sin(x*.013)) for x in range(-20,BW+60,40)]; poly(c,pts+[(BW+40,H),(-20,H)],mix(g,hx(SKY[name][-1][1]),.35))
        vgrad(c,BW,H,[(0,mix(g,hx('#ffffff'),.10)),(1,mix(g,hx('#000000'),.35))],hz+8)
        for i in range(500):
            x=r.random()*BW; q=r.random(); y=hz+14+q*q*250; line(c,[(x,y),(x+4*r.gauss(0,1),y-3-13*q)],mix(g,hx('#000000' if i%2 else '#ffffff'),.28),1.5+2*q,.55)
        if name not in('clear','fire'):
            for bx in(1000,1720): # farm buildings give scale
                rrect(c,bx,hz-26,54,38,2,'#6e2f28'); poly(c,[(bx-5,hz-26),(bx+27,hz-50),(bx+59,hz-26)],'#2f2a2a'); rrect(c,bx+72,hz-46,20,58,8,'#9aa0a0')
            for i in range(9): x=r.random()*BW; disc(c,x,hz-10,13+8*r.random(),mix(g,hx('#0d1a10'),.6)); 
        if name=='clear':
            for i in range(16): x=r.random()*BW; y=hz+20+r.random()*90; disc(c,x,y,8+7*r.random(),'#8d8a4e')
        if name=='fire':
            for i in range(60): x=r.random()*BW; h=30+60*r.random(); poly(c,[(x-10,hz+8),(x+10,hz+8),(x,hz+8-h)],'#120808')
    _bg[k]=s; return s
_cv={}
def cover(name,cloud):
    """ragged cloud base that hides the flat top of a funnel"""
    k=(name,cloud)
    if k not in _cv:
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1500,330); c=cairo.Context(s); r=random.Random(5)
        A=['#0f141c','#1c242e'] if name not in('fire','dusk') else ['#141019','#231c28'] if name=='dusk' else ['#1a0c0c','#2a171c']
        if cloud=='cu': A=['#5f7282','#7c8e9c']
        w=560 if cloud=='storm' else 330
        for i in range(150): x=750+max(-w,min(w,r.gauss(0,w*.5))); q=1-abs(x-750)/750; puff(c,x,95+r.random()*70*q,60+r.random()*55,A[i%2],.7)
        _cv[k]=s
    return _cv[k]
# ---------- twisters
def tor(c,t,x,w,p,yb=YB,yt=YT,col='#5b6670',dark='#1f272f',lite='#a9b4b8',a=1,spin=5,n=70,soft=26):
    """w(h) half width, p(h) sideways offset; h is 0 at the ground and 1 at the cloud"""
    hs=[i/28 for i in range(29)]; Y=lambda h: lerp(yb,yt-40,h)
    def path(e):
        L=[(x+p(h)-w(h)-e,Y(h)) for h in hs]; R_=[(x+p(h)+w(h)+e,Y(h)) for h in reversed(hs)]
        c.move_to(*L[0]); [c.line_to(*q) for q in L[1:]+R_]; c.close_path()
    c.new_path(); m=max(w(h) for h in hs); mid=x+p(.6)
    for e,al in((soft,.16),(soft*.55,.25),(soft*.2,.4)): path(e); src(c,dark,al*a); c.fill()
    path(0); g=cairo.LinearGradient(mid-m,0,mid+m,0); g.add_color_stop_rgba(0,*hx(dark)[:3],a); g.add_color_stop_rgba(.36,*hx(lite)[:3],a); g.add_color_stop_rgba(.62,*hx(col)[:3],a); g.add_color_stop_rgba(1,*hx(dark)[:3],a); c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    for i in range(n):
        q=PT[i]; h=(q[0]-t*.10*(1+q[2]))%1; ph=q[1]*2*pi+t*spin*(1+.4*q[2]); z=cos(ph)
        if z<-.1: continue
        ww=w(h); pts=[]
        for k in range(5): b=ph-k*.24; hh=h-k*.016; pts.append((x+p(hh)+ww*sin(b),Y(hh)+ww*.13*cos(b)))
        line(c,pts,lite if i%3 else dark,2.5+7*q[3]*min(1,ww/90),.34*cl(z+.1)*a,True)
    c.restore()
def debris(c,t,x,r,h,col,n=120,a=1,y=YB,spin=4):
    puff(c,x,y-h*.10,r*1.15,col,.55*a)
    for i in range(n):
        q=PT[i]; k=(q[0]+t*.35*(.5+q[2]))%1; ph=q[1]*2*pi+t*spin*(.7+.6*q[2]); rr=r*(.35+.8*k)
        X=x+rr*sin(ph); Y=y+16*cos(ph)-h*k**1.2; s=(7+26*q[3])*(1-.4*k)
        disc(c,X,Y,s,mix(hx(col),hx('#000000'),.35*(1-cos(ph))/2),.32*(1-k)*a)
def cone(h): return 20+190*h**1.5
def stove(h): return 82+70*max(0,h-.72)**1.4*3
def rope(h): return 11+9*h+70*max(0,h-.86)
def wedge(h): return 400+230*h**1.4
def spout(h): return 11+95*h**4
def zero(h): return 0
def s_storm(c,t,u): 
    with_cloud(c,t); 
def ropep(t): return lambda h: 90*sin(h*4.4+t*.35)*sin(h*pi)+120*(h-.5)
def dustdevil(c,t,u):
    H_=560
    for i in range(420):
        q=PT[i]; h=(q[0]+t*.16*(1+q[2]))%1; ph=q[1]*2*pi+t*(5.5-2*h); w=(26+105*h**.8+26*q[3])*(1 if i%3 else q[2]); z=cos(ph)
        X=GX+40*sin(t*.6)+60*h*sin(t*.7+h*2.5)+w*sin(ph); Y=YB-H_*h+8*z; disc(c,X,Y,(5+20*q[3])*(1+h),mix(hx('#a8713a'),hx('#f3d6a2'),(z+1)/2),.27*(1-h)**.6)
    debris(c,t,GX+40*sin(t*.6),130,70,'#d9ac6c',90)
def gustnado(c,t,u):
    x=GX+30*sin(t*.5)
    for i in range(300): # dust pushed forward by the gust front
        q=PT[i+300]; X=(q[0]*2500+t*230*(1+q[2]))%2500-300; Y=YB-6-70*q[1]**2; disc(c,X,Y,10+34*q[3],'#a08a66',.16)
    for i in range(330):
        q=PT[i]; h=(q[0]+t*.3*(1+q[2]))%1; ph=q[1]*2*pi+t*7; w=34+70*h+20*q[3]; z=cos(ph)
        disc(c,x+90*h+w*sin(ph),YB-215*h+7*z,(6+20*q[3])*(1+.6*h),mix(hx('#5d4c34'),hx('#c9b48a'),(z+1)/2),.34*(1-h)**.7)
def flames(c,t,n=60,y=YB):
    for i in range(n):
        q=PT[i+500]; x=q[0]*(W+100)-50; h=(40+110*q[1])*(.7+.3*sin(t*9+i)); 
        for k,col in((1,'#ff5a1a'),(.6,'#ffb02e')): blob(c,[(x-20*k,y+18),(x-14*k,y-h*.4*k),(x+8*sin(t*7+i),y-h*k),(x+14*k,y-h*.4*k),(x+20*k,y+18)],col,.75)
def firewhirl(c,t,u):
    glow(c,GX,YB-150,620,'#ff6a1a',.55); flames(c,t)
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for i in range(520):
        q=PT[i]; h=(q[0]+t*.42*(1+q[2]))%1; ph=q[1]*2*pi+t*8-h*5; w=34+58*(1-h)**2+40*h; z=cos(ph); X=GX+30*h*sin(t+h*4)+w*sin(ph); Y=YB-500*h
        L=.16; line(c,[(X,Y),(GX+30*h*sin(t+h*4)+w*sin(ph+L),Y-16)],mix(hx('#ffd36a'),hx('#e0300a'),h),4+13*q[3]*(1-h*.4),.42*(1-h)**.5*(.55+.45*z))
    c.restore()
    for i in range(60): q=PT[i+200]; k=(q[0]+t*.25)%1; disc(c,GX+(q[1]-.5)*900*k+60*sin(t+i),YB-620*k,3,'#ffd36a',1-k)
    for i in range(18): q=PT[i+90]; k=(q[0]+t*.1)%1; puff(c,GX+80*sin(i)+120*k,YB-440-260*k,110+90*k,'#1a0c0c',.4*sin(k*pi))
def landspout(c,t,u):
    g=io(u/5); p=lambda h:34*sin(h*3+t*.5)
    tor(c,t,GX,lambda h:15+6*h+60*max(0,h-.88),p,yt=lerp(YB-60,YT,g),col='#b9a184',dark='#7d6a54',lite='#e6d5b8',soft=12,n=50,spin=6); debris(c,t,GX+p(0),95,80,'#c9a877',80)
def waterspout(c,t,u):
    g=io(u/5); p=lambda h:60*sin(h*2.6+t*.4)*h
    tor(c,t,GX,spout,p,yt=lerp(YB-70,YT-10,g),yb=YB+16,col='#9db6c0',dark='#6c8b9a',lite='#eaf4f4',soft=10,n=50,spin=6)
    for i in range(110):
        q=PT[i]; ph=q[1]*2*pi+t*5; k=(q[0]+t*.6)%1; r=26+66*k; disc(c,GX+r*sin(ph),YB+18+13*cos(ph)-64*sin(k*pi),3+7*q[3],'#f4fbfb',.6*(1-k))
    for i in range(3): c.save(); c.translate(GX,YB+20); c.scale(1,.2); c.new_path(); c.arc(0,0,90+40*i+10*sin(t*3+i),0,7); c.restore(); c.set_line_width(4); src(c,'#e6f3f3',.45-.12*i); c.stroke()
def s_rope(c,t,u): p=ropep(t); tor(c,t,GX,rope,p,col='#aab3b0',dark='#56625f',lite='#e4e8e2',soft=10,n=60,spin=7); debris(c,t,GX+p(0),70,60,'#7a6a50',60)
def s_cone(c,t,u): p=lambda h:40*(h-.3)+14*sin(t*.6+h*2); tor(c,t,GX,cone,p,n=110); debris(c,t,GX+p(0),150,110,'#5d5140',130)
def s_stove(c,t,u): p=lambda h:18*sin(t*.5+h*1.5); tor(c,t,GX,stove,p,col='#54505c',dark='#1d1a26',lite='#9a8f98',n=110); debris(c,t,GX,190,120,'#4a3a34',140)
def s_wedge(c,t,u): p=lambda h:10*sin(t*.4); tor(c,t,GX+40,wedge,p,col='#36433f',dark='#121a1a',lite='#64756c',n=240,spin=3,soft=60); debris(c,t,GX+40,520,150,'#3c3a2c',230,spin=2)
def subv(t,k,n=4): a=t*1.5+k*2*pi/n; return 210*sin(a),cos(a)
def s_multi(c,t,u):
    tor(c,t,GX,lambda h:250+140*h,lambda h:0,col='#5a5560',dark='#2a2632',lite='#8a7f86',n=50,spin=2.6,a=.42,soft=60)
    for k in sorted(range(4),key=lambda k:subv(t,k)[1]):
        dx,z=subv(t,k); f=.75+.25*z; p=lambda h,dx=dx,k=k:dx*(1-.55*h)+34*sin(h*5+t*2+k)
        tor(c,t+k,GX,lambda h:(20+36*h)*f,p,yb=YB+12*z,col='#5b5058',dark='#1b1720',lite='#b3a3a0',n=34,spin=9,soft=12,a=.93); debris(c,t+k,GX+dx,60*f,60,'#4a3a34',34,y=YB+12*z)
    debris(c,t,GX,320,90,'#4a3a34',120,a=.8)
def s_sat(c,t,u):
    a=t*.55-1.2; dx=430*sin(a); z=cos(a); back=z<0
    def small(): 
        p=lambda h:dx*(1-.12*h)+30*sin(h*4+t); tor(c,t,GX,lambda h:15+22*h**2,p,yb=YB+10*z,col='#8b979a',dark='#3c474c',lite='#cdd6d4',n=50,spin=8,soft=10); debris(c,t,GX+dx,64,60,'#5d5140',50,y=YB+10*z)
    if back: small()
    tor(c,t,GX,lambda h:120+150*h**1.3,lambda h:8*sin(t*.5),n=130,spin=4); debris(c,t,GX,230,120,'#4d4636',140)
    if not back: small()
def s_rain(c,t,u):
    tor(c,t,GX,lambda h:210+150*h,lambda h:8*sin(t*.4),col='#2b343a',dark='#12181c',lite='#46525a',n=120,spin=3,soft=60); debris(c,t,GX,320,120,'#2f3430',120)
    k=lerp(.35,.93,io((u-2)/3)); 
    for i in range(9): puff(c,GX-480+i*120+20*sin(t*.4+i),560,330,'#6a757b',.42*k)
    c.save(); c.rectangle(560,0,W,YB+60); c.clip()
    for i in range(420): q=PT[i]; x=560+q[0]*1500; y=(q[1]*1000+t*(1500+500*q[2]))%1000-60; line(c,[(x,y),(x-16,y+70)],'#c8d4da',2.2,.34)
    c.restore()
def flash(c,t,ts):
    for q in ts:
        d=t-q
        if 0<=d<.5:
            a=(1-d/.5)*(1 if d<.08 or d>.16 else .3); c.rectangle(0,0,W,H); src(c,'#dfe9ff',.30*a); c.fill()
            r=random.Random(int(q*10)); x=700+r.random()*300; y=190; pts=[(x,y)]
            while y<YB-20: x+=r.gauss(0,34); y+=45; pts.append((x,y))
            line(c,pts,'#ffffff',7*a,a); line(c,pts,'#bcd2ff',20*a,.3*a)
def s_intro(c,t,u): s_cone(c,t,u); flash(c,u,(.12,3.1,7.4))
def s_anat(c,t,u):
    s_cone(c,t,u)
    for a,s,x,y,x2,y2 in((3.0,'storm cloud',1610,130,1500,205),(3.6,'funnel',1690,520,1450,500),(4.2,'debris',1690,770,1500,770)):
        k=ez((u-a)/.4)*cl((13-u)/.4)
        if k>0: line(c,[(x-20-10*0,y-14),(x2,y2)],'#ffd84d',5,k); disc(c,x2,y2,9,'#ffd84d',k); rrect(c,x-30,y-52,wid(c,s,'Poppins',38)+44,70,20,'#0b0f16',.75*k); text(c,s,x-8,y-4,38,'#ffd84d',al='l',a=k)
def s_super(c,t,u):
    # shear: slow wind below, fast wind above, a rolling tube that the updraft lifts upright
    k=io((u-6.4)/3); A=cl((u-.3)/.5)*(1-cl((u-14.0)/.6)); cx,cy=GX,lerp(610,500,k); ang=-pi/2*k
    B=1-cl((u-6.4)/1.5)
    for i,(y,v) in enumerate(((760,60),(660,120),(545,200),(430,300))):
        q=(u*v)%260
        for z in range(5): X=880+z*260+q-130; al=A*B*cl((X-820)/80)*cl((1850-X)/120); harrow(c,X,X+60+v*.4,y,'#ffffff',9,.65*al) if al>0 else None
    with at(c,cx,cy,1,ang):
        R_=78; L=430
        for i in range(34):
            q=i/33; x=-L+2*L*q; ph=u*5+q*7
            pts=[(x+12*j-24,R_*sin(ph+j*.5)) for j in range(5)]; z=cos(ph+1); line(c,pts,mix(hx('#5f7a8c'),hx('#eaf3f7'),(z+1)/2),13,.85*A,True)
    if k>0:
        for i in range(3): arrow(c,GX-210+i*210,lerp(YB,YB-60,(u*1.2+i*.3)%1),lerp(YB,YB-60,(u*1.2+i*.3)%1)-130,'#ff8a4a',18,A*k*.95)
    if u>13.6: 
        g=io((u-13.6)/2.2); tor(c,t,GX,lambda h:26+190*h**1.6,lambda h:0,yb=lerp(YT+20,YB,g),n=90,a=cl((u-13.6)/.6)); 
        if g>.9: debris(c,t,GX,140,100,'#5d5140',110,a=(g-.9)*10)
def s_life(c,t,u):
    # one tornado changes shape: thin, cone, wedge, rope
    def st(i): return [lambda h:14+30*h**2,cone,lambda h:260+200*h**1.4,rope][i]
    v=cl(u/11.6)*3; i=min(2,int(v)); f=io((v-i-.15)/.7); w0,w1=st(i),st(i+1); r=cl((v-2.2)/.8); rp=ropep(t)
    w=lambda h:lerp(w0(h),w1(h),f); p=lambda h:rp(h)*r; tor(c,t,GX,w,p,n=int(60+130*min(1,w(.5)/300)),soft=8+w(.5)*.14); debris(c,t,GX+p(0),70+w(0)*1.1,110,'#5d5140',130)
def house(c,x,y):
    rrect(c,x,y,620,400,6,'#efe3cc'); poly(c,[(x-40,y),(x+310,y-170),(x+660,y)],'#8a4a3a')
    line(c,[(x,y+200),(x+620,y+200)],'#8d7a62',14); line(c,[(x+220,y+207),(x+220,y+400)],'#8d7a62',10); line(c,[(x+400,y+207),(x+400,y+400)],'#8d7a62',10)
    for a,b in((60,50),(440,50),(50,250),(470,250)): rrect(c,x+a,y+b,100,86,4,'#7fb0c8'); line(c,[(x+a+50,y+b),(x+a+50,y+b+86)],'#efe3cc',6)
def s_safe(c,t,u): tor(c,t,1810,lambda h:20+90*h**1.5,lambda h:0,n=40,a=.8)
def s_house(c,t,u):
    x,y=1050,400
    house(c,x,y); k=ez((u-1.2)/.5); rrect(c,x+226,y+210,168,186,4,'#ffd84d',.75*k*(.75+.25*sin(t*5)))
    for dx in(0,54): # two people crouching
        disc(c,x+280+dx,y+338,17,'#2b3340',k); blob(c,[(x+258+dx,y+392),(x+262+dx,y+362),(x+284+dx,y+352),(x+304+dx,y+366),(x+306+dx,y+392)],'#c4472b' if dx else '#2f6f8c',k)
    text(c,'small inner',x+300,y+92,42,'#8f2f1b',a=k); text(c,'room',x+300,y+136,42,'#8f2f1b',a=k); arrow(c,x+310,y+150,y+222+6*sin(t*5),'#8f2f1b',12,k)
MINI=[('Dust devil',0),('Gustnado',1),('Fire whirl',2),('Landspout',3),('Waterspout',4),('Rope',5),('Cone',6),('Stovepipe',7),('Wedge',8),('Multi-vortex',9),('Satellite',10),('Rain-wrapped',11)]
DR=[dustdevil,gustnado,firewhirl,landspout,waterspout,s_rope,s_cone,s_stove,s_wedge,s_multi,s_sat,s_rain]
def s_end(c,t,u):
    c.rectangle(0,0,W,H); src(c,'#0b0f16',.82); c.fill()
    for i,(n,j) in enumerate(MINI):
        x=112+(i%6)*288; y=330+(i//6)*325; k=ez((u-.12*i)/.4)
        if k<=0: continue
        nm,cl_,sd=[s[3:6] for s in SC if s[2] is DR[j]][0]
        c.save(); rrect(c,x,y,264,220,18); c.clip()
        with at(c,x+132-GX*.30,y-96,.30): c.set_source_surface(bg(nm,cl_,sd),-60,0); c.paint_with_alpha(k); DR[j](c,t,20+u)
        c.restore(); text(c,n,x+132,y+266,34,'#ffffff',a=k)
    text(c,'Which one would scare you most?',W/2,150,96,('#ffffff','#ffd84d'),'Anton',a=ez(u/.5)); text(c,'Tell us in the comments',W/2,226,46,'#ffd84d',a=ez((u-.8)/.5))
# (length, accent, drawing, sky, cloud, seed, number, title, [(start, text)], cloud?, grows)
SC=[
(9,'#ffd84d',s_intro,'storm','storm',1,0,'12 Types of Tornado',[(1.6,'One road trip past them all.'),(4.6,'Three of them are only look-alikes.')],None,None),
(14,'#ffd84d',s_anat,'storm','storm',1,0,'What Makes It Real?',[(1.0,'A true tornado spins between a storm cloud and the ground.'),(6.0,'The funnel you see is water droplets and dust.'),(9.4,'The tornado itself is the wind.')],None,None),
(15,'#ffb35a',dustdevil,'clear','few',3,1,'Dust Devil',[(1.6,'Hot ground, clear sky. The heated air rises and starts to spin.'),(6.6,'Most last only minutes.'),(9.4,'Big ones can pass 95 km/h (60 mph).')],'NO','hot ground'),
(14,'#e6c78a',gustnado,'storm','shelf',4,2,'Gustnado',[(1.6,'Cold wind rushes out of a storm and curls into a small, dusty swirl.'),(7.0,'It is short-lived and not joined to the cloud, but it can still do damage.')],'NO','storm’s cold wind'),
(16,'#ff9a3a',firewhirl,'fire','storm',5,3,'Fire Whirl',[(1.6,'Fierce heat pulls air in from all sides, and it starts to spin.'),(6.4,'In 2018, one in California reached about 230 km/h (143 mph).'),(11.0,'If it joins a cloud made by the fire, many call it a fire tornado.')],'RARELY','the fire’s heat'),
(15,'#f0d9a8',landspout,'clear','cu',6,4,'Landspout',[(1.6,'Now a real one. The spin starts at the ground.'),(5.4,'A growing cloud stretches it into a thin tube.'),(9.8,'Usually weak, and soon gone.')],'YES','near the ground'),
(16,'#bff0f0',waterspout,'sea','cu',7,5,'Waterspout',[(1.6,'The fair-weather kind grows from the water up, under a line of clouds.'),(7.0,'Another kind comes from a severe storm: a true tornado over water.'),(12.0,'That one is far more dangerous.')],'YES','near the water'),
(19,'#ff9a5a',s_super,'storm','storm',8,0,'How the Big Ones Form',[(1.2,'Wind is faster higher up, so the air rolls like a tube.'),(6.6,'Rising warm air tilts that tube upright.'),(10.6,'Now the storm itself turns: a supercell.'),(14.8,'Sometimes that spin tightens into a tornado.')],None,None),
(13,'#d8f0d0',s_rope,'green','storm',9,6,'Rope',[(1.6,'Thin and twisting. Many tornadoes look like this as they die.'),(7.0,'Thin does not mean safe.')],'YES','rotating storm'),
(12,'#ffe08a',s_cone,'storm','storm',10,7,'Cone',[(1.6,'Wide at the cloud, narrow at the ground.'),(5.6,'Usually a wider path than a rope.')],'YES','rotating storm'),
(11,'#ffb08a',s_stove,'dusk','storm',11,8,'Stovepipe',[(1.6,'About as wide at the bottom as it is at the top.')],'YES','rotating storm'),
(16,'#c8f08a',s_wedge,'green','storm',12,9,'Wedge',[(1.6,'So wide that it can look wider than it is tall.'),(6.2,'The widest on record: 4.2 km (2.6 miles) across.'),(11.0,'Oklahoma, USA, in 2013.')],'YES','rotating storm'),
(16,'#ffb8d0',s_multi,'dusk','storm',13,10,'Multi-Vortex',[(1.6,'Several smaller whirlwinds circle inside one tornado.'),(7.4,'They can leave narrow streaks of much worse damage.')],'YES','rotating storm'),
(13,'#a8d8ff',s_sat,'storm','storm',14,11,'Satellite Tornado',[(1.6,'A second, separate tornado that circles near the main one.'),(7.2,'Easy to mistake for a multi-vortex.')],'YES','rotating storm'),
(14,'#cfe0ea',s_rain,'rain','storm',15,12,'Rain-Wrapped',[(1.6,'A tornado hidden behind a curtain of heavy rain.'),(7.0,'You may not see it coming, so trust the warning, not your eyes.')],'YES','rotating storm'),
(15,'#ffe08a',s_life,'storm','storm',16,0,'One Tornado, Many Shapes',[(1.4,'These are not all separate species.'),(5.2,'A single tornado can start thin, grow wide, and end as a rope.')],None,None),
(14,'#ffd84d',s_safe,'storm','storm',17,0,'If a Warning Comes',[(1.2,'Lowest floor. Small inner room. Away from windows.'),(6.6,'Never hide under a bridge.'),(9.6,'Follow your local weather service.')],None,None),
(10,'#ffd84d',s_end,'night','storm',18,0,'',[],None,None)]
S=[0]
for s in SC: S.append(S[-1]+s[0])
D=S[-1]; F=.7
def lines(c,s,size,mw):
    out=[];L=''
    for w in s.split(' '):
        if wid(c,L+' '+w,'Poppins',size)>mw: out.append(L);L=w
        else:L=(L+' '+w).strip()
    return out+[L]
def scene(c,i,t):
    n,acc,dr,sky,cloud,seed,num,title,tx,hasc,grow=SC[i]; u=t-S[i]
    c.set_source_surface(bg(sky,cloud,seed),-60-u*5,0); c.paint()
    dr(c,t,u)
    if dr is s_end: return
    if cloud in('storm','cu') and dr not in(firewhirl,): c.set_source_surface(cover(sky,cloud),(1810 if dr is s_safe else GX)-750+5*sin(t*.3),145); c.paint()
    if dr is s_safe: s_house(c,t,u)
    # text side
    g=cairo.LinearGradient(0,0,980,0); g.add_color_stop_rgba(0,.03,.05,.09,.80); g.add_color_stop_rgba(.62,.03,.05,.09,.58); g.add_color_stop_rgba(1,.03,.05,.09,0); c.set_source(g); c.rectangle(0,0,980,H); c.fill()
    a0=.0 if i==0 else .9
    k=1 if i==0 else ez((u-a0)/.4); y=215
    if num: text(c,f'{num} of 12',104,82,40,acc,al='l',a=k)
    ts=lines2(c,title,118,780)
    for q,l in enumerate(ts): text(c,l,100-40*(1-k),y+q*128,118,'#ffffff','Anton','l',k,sh=4)
    y+=len(ts)*128-20
    y0=y; pages=[[]]
    for a,s in tx:
        ls=lines(c,s,46,780); h=len(ls)*58+22
        if y+h>815: pages.append([]); y=y0
        pages[-1].append((a,s,ls,y)); y+=h
    for pi_,pg in enumerate(pages):
      end=pages[pi_+1][0][0] if pi_+1<len(pages) else 1e9
      for a,s,ls,y in pg:
        k=ez((u-a)/.45)*cl((end-u)/.3)
        for q,l in enumerate(ls): text(c,l,100,y+q*58+(1-k)*20,46,acc if (a,s)==tx[-1] else '#ffffff',al='l',a=k,sh=3)
    if hasc:
        k=ez((u-2.6)/.4); 
        for q,(l,v) in enumerate((('Joined to a cloud?',hasc),('Spin comes from',grow))):
            yy=40+q*70; rrect(c,1180,yy,690,60,30,'#0a0e14',.72*k); text(c,l,1210,yy+42,34,'#d6dee6',al='l',a=k); text(c,v,1842,yy+42,34,'#ff8a7a' if v in('NO','RARELY') else acc,al='r',a=k)
def lines2(c,s,size,mw):
    out=[];L=''
    for w in s.split():
        if L and wid(c,L+' '+w,'Anton',size)>mw: out.append(L);L=w
        else:L=(L+' '+w).strip()
    return out+[L]
def road(c,t):
    vgrad(c,W,H,[(0,'#2b2f35'),(1,'#17191d')],905); c.rectangle(0,900,W,8); src(c,'#d8d2c0',.55); c.fill()
    for i in range(9): x=(i*260-t*420)%(9*260)-200; rrect(c,x,990,130,12,4,'#e8c34a',.85)
    for i in range(6): x=(i*420-t*420)%(6*420)-120; rrect(c,x,846,12,64,3,'#3a3128'); 
    b=2.4*sin(t*11); x=420+26*sin(t*.35); y=950+b
    with at(c,x,y,1.05):
        glow(c,190,-30,300,'#ffe9b0',.35); poly(c,[(140,-40),(420,-64),(420,30),(140,-16)],'#ffe9b0',.16)
        rrect(c,-150,-64,300,62,14,'#c4472b'); poly(c,[(-60,-62),(-36,-116),(60,-116),(92,-62)],'#a83a22'); poly(c,[(-46,-66),(-28,-106),(4,-106),(4,-66)],'#bfe0ea'); poly(c,[(14,-66),(14,-106),(52,-106),(76,-66)],'#bfe0ea')
        rrect(c,-150,-38,300,8,3,'#8f2f1b'); rrect(c,138,-52,14,18,5,'#fff2c0'); line(c,[(-90,-64),(-96,-150)],'#22262b',4); disc(c,-96,-152,6,'#ffd84d'); 
        with at(c,-20,-128,1): line(c,[(0,12),(0,0)],'#22262b',4); [line(c,[(0,0),(17*cos(t*9+q*2.1),6*sin(t*9+q*2.1))],'#e8eef2',4) for q in range(3)]
        for wx in(-92,92): 
            disc(c,wx,0,33,'#14161a'); disc(c,wx,0,16,'#9aa3aa')
            for q in range(3): an=t*13+q*2.1; line(c,[(wx,0),(wx+15*cos(an),15*sin(an))],'#4a5258',4)
def fr(c,t):
    t=min(t,D-1/60); i=max(k for k in range(len(SC)) if S[k]<=t); u=t-S[i]
    if i>0 and u<F:
        scene(c,i-1,t); c.push_group(); scene(c,i,t); c.pop_group_to_source(); c.paint_with_alpha(io(u/F))
    else: scene(c,i,t)
    if i<len(SC)-1 or u<F:
        if i==len(SC)-1: c.push_group(); road(c,t); c.pop_group_to_source(); c.paint_with_alpha(1-u/F)
        else: road(c,t)
def ts(): return [S[i]+d for i in range(len(SC)) for d in(SC[i][0]*.42,SC[i][0]-.3)]
if __name__=='__main__':
    print('length',D,S)
    main('sun_tornado',fr,W,H,D,ts(),lambda p:score(p,D,[(38,45,50,53),(34,41,50,53),(41,48,53,56),(36,43,48,52),(38,45,53,57),(43,50,55,58)],.5,arp=.055,bed=.13,hits=tuple(s+.9 for s in S[1:-1])+(.12,3.1,7.4),swell=tuple(S[1:-1]),amb=(70,.13)))
