from lib import *
W,H,D=1080,1920,23
Y0=1240
def f1(c,t,v):
    """generic open-wheel racer, side view facing right, wheels on y=0"""
    a='#1fb6a6';b='#0f2e3a'
    blob(c,[(-330,-60),(-300,-120),(-170,-150),(-90,-205),(-40,-198),(20,-128),(90,-118),(250,-92),(430,-52),(470,-34),(430,-22),(250,-26),(-300,-26)],a)
    blob(c,[(-250,-60),(-130,-92),(60,-78),(120,-44),(60,-26),(-250,-26)],b); poly(c,[(-90,-204),(-60,-262),(-26,-262),(-30,-196)],b)
    line(c,[(-20,-140),(20,-186),(86,-172),(120,-118)],'#26343d',14,1,True); disc(c,30,-140,27,'#ffcf33'); rrect(c,38,-150,22,14,6,'#1a242b')
    poly(c,[(-420,-238),(-300,-222),(-300,-198),(-420,-206)],b); poly(c,[(-424,-250),(-404,-250),(-392,-90),(-424,-90)],a); line(c,[(-330,-200),(-316,-110)],b,12)
    poly(c,[(400,-52),(520,-30),(524,-12),(400,-20)],b); poly(c,[(500,-62),(528,-62),(530,-8),(500,-8)],a); rrect(c,-300,-22,640,12,5,'#0a1a22')
    for x,r in((-300,84),(300,80)):
        disc(c,x,-r,r,'#15181c'); c.new_path(); c.arc(x,-r,r*.8,0,7); c.set_line_width(6); src(c,'#ffcf33'); c.stroke(); disc(c,x,-r,r*.55,'#3d464d')
        for k in range(5): q=k*2*pi/5+t*v*.09; line(c,[(x,-r),(x+r*.5*cos(q),-r+r*.5*sin(q))],'#aab4ba',9)
def tunnel(c,t,v,dist):
    c.rectangle(-1500,-1500,4100,5000); src(c,'#1a1830'); c.fill()
    vgrad(c,4100,H,[(0,'#2d2950'),(.5,'#3b3568'),(1,'#242044')],560,1420,-1500)
    for i in range(-9,18):
        x=i*260-(dist*260)%260; rrect(c,x,640,150,26,13,'#ffe9b0',.95); glow(c,x+75,655,170,'#ffcf6a',.28); rrect(c,x+180,560,16,860,0,'#211d40',.8)
    c.rectangle(-1500,1240,4100,400); src(c,'#33323f'); c.fill(); c.rectangle(-1500,420,4100,160); src(c,'#33323f'); c.fill()
    for i in range(-9,18): x=i*260-(dist*260*1.4)%260; rrect(c,x,1300,130,14,6,'#e9e3f5',.8); 
    for i in range(16):
        y=700+(i*97)%520; L=60+v*1.5; x=(i*331-dist*900)%2600-700; line(c,[(x,y),(x+L,y)],'#ffffff',4,.10+v*.0007)
def gau(c,v,y=1640):
    rrect(c,250,y-110,580,150,30,'#0f0d20'); text(c,str(int(v)),600,y+4,120,'#ffffff','Anton',al='r'); text(c,'km/h',628,y,50,'#1fd1bf',al='l')
def vel(t):
    return lerp(60,140,io(t/6)) if t<6.4 else lerp(140,212,io((t-6.4)/4.5)) if t<12 else 214+2*sin(t*2)
def dis(t): return sum(vel(i*.1)*.1 for i in range(int(t*10)))/26+vel(t)*(t*10%1)*.1/26
def fr(c,t):
    v=vel(t); d=dis(t)
    if t<3.2: rot=pi
    elif t<4: rot=pi*(1-io((t-3.2)/.75))
    elif t<12.2: rot=0
    else: rot=pi*io((t-12.2)/1.3)
    with at(c,540,910,1,rot):
        c.translate(-540,-910); tunnel(c,t,v,d)
        with at(c,540,Y0+3*sin(t*40)*(v/250),.92): f1(c,t,v)
    up=rot>pi/2
    if 6.4<=t<12.2 or t>=13.4:
        # weight always points down on screen; downforce pushes to the track
        dn=(v/211)**2; cy=1010 if not up else 830
        A=ez((t-7)/.4) if t<12.2 else ez((t-13.5)/.4)
        if t>18: A*=1-io((t-18)/.4)
        if not up:
            arrow(c,300,820,820+130,'#ffffff',20,A); text(c,'weight',300,790,46,'#ffffff',a=A,sh=3)
            arrow(c,720,960-140*dn,960,'#1fd1bf',26,A); text(c,'downforce',720,930-140*dn,46,'#1fd1bf',a=A,sh=3)
        else:
            arrow(c,300,900,900+130,'#ffffff',20,A); text(c,'weight',300,1090,46,'#ffffff',a=A,sh=3)
            arrow(c,720,1040,1040-140*dn,'#1fd1bf',26,A); text(c,'downforce',720,1100,46,'#1fd1bf',a=A,sh=3)
    if t>4: gau(c,v)
    b=('#ffffff','#1fd1bf')
    say(c,t,-.4,3.1,['Could an F1 car','[drive upside down?]'],290,104,b,'Anton')
    say(c,t,4,6.3,['Fast air [sucks it]','onto the track'],290,88,b)
    say(c,t,6.5,12,['More speed,','much more [downforce]'],290,84,b)
    if t>=12.2:
        say(c,t,12.4,17.6,['At about [210 km/h],','downforce beats its weight'],290,72,b)
        say(c,t,17.8,20.3,['So on paper…','[yes, it could!]'],300,104,b,'Anton'); say(c,t,20.5,99,['Who would you trust','[to try it?]'],300,88,b)
if __name__=='__main__': main('fri_f1',fr,W,H,D,[0,2.5,3.6,5,8,11,12.9,15,19,22],lambda p:score(p,D,[(40,47,52,55),(40,47,52,55),(43,50,55,59),(38,45,50,54)],.19,beat=4,arp=.10,bed=.09,hits=(3.2,6.4,12.3,17.8),swell=(3.2,12.3),amb=(12,.12)))
