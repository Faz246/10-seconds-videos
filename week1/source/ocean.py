from lib import *
from animals import sperm,diver
import random
W,H=1920,1080
def beam(c,t): pass
def penguin(c,t):
    with at(c,0,0,1,.9+.1*sin(t)):
        blob(c,[(-120,0),(-96,-34),(-40,-46),(50,-42),(120,-14),(120,16),(50,44),(-40,46),(-96,30)],'#1b2836'); blob(c,[(-84,14),(-20,4),(60,8),(108,14),(50,42),(-40,44)],'#f3f3ea')
        poly(c,[(-116,-6),(-164,4),(-116,10)],'#e8963a'); blob(c,[(-80,-26),(-58,-34),(-52,-6),(-74,2)],'#f0b84a'); disc(c,-94,-12,4,'#ffffff'); blob(c,[(-20,-20),(10,-28),(70,-72+20*sin(t*3)),(40,-20)],'#2b3c4d')
def turtle(c,t):
    k=24*sin(t*1.6); blob(c,[(-60,10),(-110,60+k),(-180,110+k),(-110,100+k),(-10,34)],'#33505a'); blob(c,[(-150,-10),(-60,-62),(70,-56),(190,6),(70,42),(-60,44)],'#28424c')
    for i in range(4): line(c,[(-110+i*8,-18+i*16),(40,-34+i*18),(176,6)],'#4a6e78',4,.8,True)
    blob(c,[(-146,-10),(-200,-30),(-236,-6),(-200,20),(-146,18)],'#33505a'); disc(c,-206,-10,5,'#ffffff'); blob(c,[(110,24),(170,60-k*.4),(196,54-k*.4),(150,14)],'#33505a')
def angler(c,t):
    glow(c,-190,-120,150,'#8ff5e0',.8); line(c,[(-60,-84),(-110,-160),(-180,-128)],'#5b4a4a',7,1,True); disc(c,-190,-120,13,'#e8fff8')
    blob(c,[(-150,-10),(-110,-76),(0,-100),(110,-60),(160,-8),(100,70),(-20,96),(-120,74)],'#4b3636'); blob(c,[(150,-10),(220,-60),(206,0),(220,58)],'#3b2a2a')
    blob(c,[(-158,-10),(-60,6),(-36,34),(-60,62),(-130,60),(-164,30)],'#170c0c')
    for i in range(6): poly(c,[(-146+i*18,-6+i*2),(-138+i*18,24),(-130+i*18,-4+i*2)],'#f2ead2'); poly(c,[(-140+i*16,58),(-132+i*16,30),(-124+i*16,60)],'#f2ead2')
    disc(c,-70,-40,14,'#d8e6d0'); disc(c,-73,-40,6,'#000000')
def beaked(c,t):
    k=10*sin(t*1.5); blob(c,[(-300,10),(-250,-14),(-210,-50),(-60,-70),(120,-44),(250,-6+k),(280,k),(240,10+k),(90,48),(-80,62),(-210,44),(-256,24)],'#7d7468'); blob(c,[(272,-2+k),(330,-46+k),(322,0+k),(332,44+k)],'#6b6358'); blob(c,[(90,-46),(130,-78),(146,-38)],'#6b6358'); blob(c,[(-90,50),(-60,100),(-36,60)],'#6b6358'); blob(c,[(-296,8),(-220,-40),(-150,-52),(-160,-10),(-230,14)],'#b3a897'); disc(c,-196,-8,5,'#161616')
def octo(c,t):
    for i in range(7):
        x=-60+i*20; line(c,[(x,30),(x*1.5+10*sin(t*2+i),90),(x*1.7,140+12*sin(t*2+i*1.3))],'#d98a72',18,1,True)
    blob(c,[(-90,30),(-84,-50),(-40,-104),(40,-104),(84,-50),(90,30),(50,66),(-50,66)],'#eba48a'); f=14*sin(t*4); blob(c,[(-74,-60),(-140,-90-f),(-124,-34),(-80,-30)],'#eba48a'); blob(c,[(74,-60),(140,-90-f),(124,-34),(80,-30)],'#eba48a'); disc(c,-34,0,13,'#201418'); disc(c,34,0,13,'#201418'); disc(c,-30,-4,4,'#ffffff'); disc(c,38,-4,4,'#ffffff')
def snailfish(c,t):
    k=[12*sin(t*3-i*.8) for i in range(5)]; blob(c,[(-130,0),(-112,-40),(-50,-52),(20,-34),(100,-18+k[2]),(190,-6+k[3]),(230,k[4]),(190,8+k[3]),(100,22+k[2]),(10,44),(-70,46),(-118,28)],'#f0c9cf',.95); blob(c,[(-60,20),(-20,14),(6,60+k[1]),(-40,58)],'#ffe2e4',.9); disc(c,-88,-14,7,'#1a1216'); line(c,[(-122,14),(-100,20)],'#a8727c',4)
def titanic(c,t):
    with at(c,0,0,1,.05):
        poly(c,[(-330,-10),(-300,70),(200,70),(214,20),(240,-10),(176,-26),(150,-10),(60,-24),(40,-10)],'#4f3a31'); rrect(c,-220,-46,210,38,3,'#6e5648'); rrect(c,-190,-74,130,30,3,'#7d6555')
        rrect(c,-160,-128,26,58,3,'#5a4238'); line(c,[(-290,-10),(-270,-130),(-230,-160)],'#5a4238',6)
        for i in range(16): disc(c,-290+i*28,16,4,'#1c1412')
        for i in range(10): line(c,[(-300+i*50,70),(-302+i*50,92+8*(i%3))],'#a5542f',5,.8)
    blob(c,[(-460,90),(-200,64),(120,70),(420,88),(460,130),(-460,130)],'#2b2a2b')
def tower(c,t):
    for s in(-1,1): blob(c,[(s*120,300),(s*62,120),(s*20,-120),(s*5,-300),(0,-300),(s*8,-60),(s*30,130),(s*72,300)],'#5f93ab')
    for y,w in((130,130),(20,74),(-140,30)): rrect(c,-w/2,y,w,12,3,'#7fb0c6')
def burj(c,t):
    for i,(w,y0,y1) in enumerate([(96,300,140),(76,160,20),(56,40,-110),(36,-90,-220),(16,-200,-330)]): rrect(c,-w/2+(8 if i%2 else -8),y1,w,y0-y1,4,'#2f5468' if i%2 else '#3a6278')
    line(c,[(0,-320),(0,-430)],'#3a6278',5)
def everest(c,t):
    poly(c,[(-420,-150),(-250,20),(-190,-10),(-30,250),(50,160),(110,190),(300,-40),(430,-150)],'#3b4760'); poly(c,[(-30,250),(-112,117),(-60,140),(-30,100),(6,150),(30,130),(50,160)],'#e6edf5'); 
def sub(c,t):
    glow(c,-60,90,420,'#ffe9b0',.35); rrect(c,-120,-80,240,96,40,'#d9dde3'); rrect(c,-100,-112,200,30,10,'#e8b23a'); disc(c,0,40,46,'#9aa6b2'); disc(c,0,44,20,'#fff2c0')
def people(c,t): pass
def red(c,t):
    for i,(x,col) in enumerate(((-130,'#c43a2e'),(0,'#6b3a3a'),(130,'#2f3a42'))): blob(c,[(x-52,0),(x-20,-28),(x+28,-22),(x+48,0),(x+28,22),(x-20,28)],col); poly(c,[(x+40,0),(x+72,-26),(x+72,26)],col); disc(c,x-26,-6,4,'#ffffff')
def whalei(c,t): sperm(c,t,eye=True)
def jelly(c,t,col='#ffd1e6',g=.4):
    glow(c,0,-20,300,col,g); p=1+.08*sin(t*2.2)
    for i in range(9): x=-88+i*22; line(c,[(x,20),(x+16*sin(t*1.5+i),110),(x+26*sin(t*1.5+i+.8),200),(x+30*sin(t*1.5+i+1.6),270+20*(i%3))],col,5,.6,True)
    c.save(); c.scale(p,2-p); blob(c,[(-120,20),(-112,-60),(-50,-120),(50,-120),(112,-60),(120,20),(60,34),(0,24),(-60,34)],col,.62); blob(c,[(-60,10),(-50,-50),(0,-80),(50,-50),(60,10)],'#ffffff',.35); c.restore()
def comb(c,t):
    jelly(c,t,'#7fe9ff',.75)
def third(c,t):
    rrect(c,-60,-300,120,600,20,'#ffffff',.10); rrect(c,-60,-300,120,202,20,'#8fd6ff',.85)
    text(c,'average',90,-190,40,'#8fd6ff',al='l'); text(c,'deepest',90,290,40,'#ffffff',al='l'); line(c,[(-80,-98),(80,-98)],'#ffffff',6)
def thermo(c,t):
    line(c,[(0,-200),(0,120)],'#dfe9f2',64); line(c,[(0,-200),(0,120)],'#10243c',44); disc(c,0,150,62,'#dfe9f2'); disc(c,0,150,48,'#6db6ff'); line(c,[(0,60),(0,140)],'#6db6ff',28)
    for i in range(7): line(c,[(46,-190+i*46),(72,-190+i*46)],'#dfe9f2',6)
    text(c,'1–4°C',100,74,70,'#6db6ff','Anton','l')
def amphi(c,t):
    k=6*sin(t*5); blob(c,[(-150,10),(-130,-40),(-60,-84),(40,-86),(120,-44),(160,30),(120,40),(70,-6),(0,-22),(-60,-10),(-110,30)],'#f2ddc4',.95)
    for i in range(6): line(c,[(-70+i*32,-84+abs(i-2.4)*9),(-66+i*31,-18+abs(i-2.4)*5)],'#c9a988',5)
    for i in range(7): line(c,[(-84+i*28,-10),(-96+i*28+k,40),(-80+i*28-k,74)],'#e6c9a8',8,1,True)
    line(c,[(-140,-20),(-220,-70+k),(-290,-60)],'#e6c9a8',5,1,True); disc(c,-124,-14,8,'#2a1a14')
IT=[(0,'The surface','Let’s sink to the deepest point on Earth.',None,1),
(40,'40 metres','The usual limit for recreational scuba divers.',lambda c,t:(c.scale(2,2),diver(c,t)),1),
(100,'100 metres','Red light is almost gone. Red things look nearly black.',red,1.2),
(200,'200 metres','The twilight zone begins. Too dark for plants to grow.',jelly,1),
(330,'330 metres','The Eiffel Tower would now be completely underwater.',tower,1),
(500,'500 metres','Emperor penguins can dive this deep on one breath.',penguin,1.25),
(828,'828 metres','The Burj Khalifa, the world’s tallest building, would be fully underwater.',burj,.92),
(1000,'1,000 metres','The midnight zone. No sunlight ever reaches here.',comb,1),
(1200,'1,200 metres','Leatherback turtles have been tracked this far down.',turtle,1.2),
(1500,'1,500 metres','Some animals bring their own light.',angler,1.3),
(2000,'2,000 metres','Sperm whales hunt down here, in total darkness.',whalei,.8),
(2992,'2,992 metres','The deepest dive recorded for any mammal: a Cuvier’s beaked whale.',beaked,1.25),
(3682,'3,682 metres','The average depth of the ocean. We are a third of the way.',third,1),
(3800,'3,800 metres','The Titanic rests here.',titanic,1.15),
(4000,'4,000 metres','The abyss. The water is close to freezing.',thermo,1),
(6000,'6,000 metres','Only deep trenches go further. This is the hadal zone.',amphi,1),
(6957,'6,957 metres','The deepest octopus ever filmed: a dumbo octopus.',octo,1.3),
(8336,'8,336 metres','The deepest fish ever filmed: a small, pale snailfish.',snailfish,1.35),
(8849,'8,849 metres','Turn Mount Everest upside down. Its peak stops here.',everest,.95),
(10935,'10,935 metres','Challenger Deep. The deepest known point in the ocean.',sub,1)]
GAP=1000; Y=[i*GAP for i in range(len(IT))]
SPD=104; END=Y[-1]; T_IN=4.5; T_DOWN=END/SPD; D=round(T_IN+T_DOWN+12,1)
def pos(t):
    u=t-T_IN
    if u<0:return -260*(1-io(t/T_IN))
    if u<2:return SPD*u*u/4
    p=SPD*(u-1); e=END-SPD*2
    return p if p<e else END-SPD*2*math.exp(-(p-e)/(SPD*2))
def depth(s):
    s=max(0,s); i=min(int(s//GAP),len(IT)-2); return lerp(IT[i][0],IT[i+1][0],(s-Y[i])/GAP)
CO=[(0,'#4cc3dc'),(100,'#1c86b8'),(200,'#0f5a90'),(500,'#0a3664'),(1000,'#061d3d'),(2000,'#040f24'),(4000,'#030a18'),(11000,'#02050d')]
def wc(d):
    for (a,p),(b,q) in zip(CO,CO[1:]):
        if d<=b: return mix(hx(p),hx(q),(d-a)/(b-a))
    return hx(CO[-1][1])
R=random.Random(2); SN=[(R.random()*W,R.random(),R.random()) for _ in range(150)]
def zone(d): return 'Sunlight zone' if d<200 else 'Twilight zone' if d<1000 else 'Midnight zone' if d<4000 else 'Abyssal zone' if d<6000 else 'Hadal zone'
def fr(c,t):
    s=pos(t); d=depth(s); d=10935 if d>10926 else d
    top=wc(depth(max(0,s-H/2))); bot=wc(depth(s+H/2)); vgrad(c,W,H,[(0,top),(1,bot)])
    sy=H/2-s-60    # screen y of the surface
    if sy>-40:
        vgrad(c,W,max(1,sy),[(0,'#f6c98e'),(1,'#fdebcb')],0,max(1,sy)) if sy>0 else None
        disc(c,1480,sy-190,70,'#fff6dc') if sy>0 else None
        c.move_to(0,sy+60)
        for x in range(0,W+30,30): c.line_to(x,sy+9*sin(x*.012+t*1.6)+5*sin(x*.03-t*2))
        c.line_to(W,sy+60); c.close_path(); src(c,wc(0)); c.fill()
        x=1250+18*sin(t*.5); y=sy+8*sin(t*1.2)
        with at(c,x,y,1,.03*sin(t*1.1)): poly(c,[(-110,-30),(120,-30),(84,22),(-84,22)],'#c4472b'); rrect(c,-40,-78,90,50,6,'#fff6e4'); line(c,[(10,-78),(10,-150)],'#5b3a2e',6)
    ray=cl(1-d/200)
    if ray>0:
        c.save(); c.rectangle(0,max(0,sy+10),W,H); c.clip(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(10):
            x=i*220+50*sin(t*.3+i); w=50+24*sin(i+t*.4); g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgba(0,.6,.9,1,.17*ray); g.add_color_stop_rgba(1,.6,.9,1,0); c.move_to(x,0);c.line_to(x+w,0);c.line_to(x+w*2-240,H);c.line_to(x-240,H);c.close_path();c.set_source(g);c.fill()
        c.restore()
    for x,p,q in SN:
        y=(p*H*1.3-s*(.55+.5*q)+t*6)%(H*1.2)-60
        if y>sy: disc(c,x+8*sin(t*.6+x),y,1.2+2.2*q,'#dff2ff',.16+.34*q)
    if d>950:   # sparks of living light
        for i in range(12):
            x=(i*367)%W; y=(i*431-s*.8)%(H*1.4)-120; a=max(0,sin(t*1.1+i*1.9))**6*cl((d-950)/300)*cl((9500-d)/1500)
            if a>.02: glow(c,x,y,46,'#5fe8ff',.5*a); disc(c,x,y,3,'#dffcff',a)
    if s+H>END+330:   # sea floor
        fy=H/2+END-s+330; c.move_to(0,H+20)
        for x in range(0,W+40,40): c.line_to(x,fy+16*sin(x*.006)+7*sin(x*.021))
        c.line_to(W,H+20); c.close_path(); src(c,'#4a4336'); c.fill()
        for i in range(26): disc(c,(i*181)%W,fy+50+(i*67)%160,5+(i%4)*3,'#5d5443')
    for i,(dd,ti,su,dr,k) in enumerate(IT):
        y=H/2+Y[i]-s
        if -650<y<H+650:
            if dr:
                with at(c,1230,y,1,0):
                    if dd>950 and dr is not angler and dr is not sub: glow(c,0,0,430,'#9fc6e8',.13)
                    c.translate(0,14*sin(t*.8+i)); c.scale(k*1.15,k*1.15); dr(c,t)
            if i==len(IT)-1 or i==0: continue
            a=cl((H-y-60)/160)*cl((y-60)/120)
            text(c,ti,130,y-20,92,'#ffffff','Anton','l',a); wrap(c,su,130,y+48,44,560,a,'#d3e8f5')
    if t<T_IN+4:
        a=vis(t,-.4,T_IN+3.2,.5); text(c,'How deep does the ocean go?',130,430,104,'#ffffff' if sy<330 else '#5b2c1c','Anton','l',a) ; text(c,'Watch the depth on the right.',134,510,46,'#ffffff' if sy<430 else '#5b2c1c',al='l',a=a)
    e=t-(T_IN+T_DOWN)
    if e>-.5:
        text(c,'10,935 metres',130,330,130,'#ffffff','Anton','l',ez((e+.5)/.6)); wrap(c,'Challenger Deep, the deepest known point in the ocean.',134,400,46,620,ez((e-.2)/.6),'#d3e8f5')
        wrap(c,'The pressure is more than 1,000 times what you feel right now.',134,625,46,620,ez((e-3.4)/.6),'#ffe27a')
        text(c,'What would you send down here?',134,835,50,'#ffffff',al='l',a=ez((e-7)/.6))
    # depth gauge
    rrect(c,1590,60,280,150,22,'#020a16',.62); text(c,f'{int(d):,} m',1730,135,66,'#ffffff','Anton'); text(c,zone(d),1730,184,28,'#8fd6ff')
    rrect(c,1834,250,14,760,7,'#ffffff',.18); rrect(c,1834,250,14,max(14,760*d/10935),7,'#8fd6ff'); disc(c,1841,250+760*d/10935,15,'#ffffff')
    rem=0
def wrap(c,s,x,y,size,mw,a,col):
    L='';n=0
    for w in s.split():
        if wid(c,L+' '+w,'Poppins',size)>mw: text(c,L,x,y+n*size*1.28,size,col,al='l',a=a); L=w; n+=1
        else: L=(L+' '+w).strip()
    text(c,L,x,y+n*size*1.28,size,col,al='l',a=a)
def tm(i): return T_IN+1+Y[i]/SPD
if __name__=='__main__':
    print('length',D)
    main('sun_ocean',fr,W,H,D,[0,3,8]+[tm(i) for i in range(1,19)]+[T_IN+T_DOWN+1,D-2,D-.8],lambda p:score(p,D,[(38,45,50,57),(34,41,50,53),(41,45,53,57),(36,43,48,55)],.75,arp=.05,bed=.15,hits=tuple(tm(i)-3 for i in(3,7,14,15)),amb=(90,.12)))
