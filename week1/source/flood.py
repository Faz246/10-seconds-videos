from lib import *
W,H,D=1080,1920,23
RD=1330; PX=3.2   # road y, px per cm  (car 400 cm -> 1000px? drawn at 2.05 px/cm horizontally)
def car(c,col='#e8452f'):
    # 760 wide, wheels touch y=0
    blob(c,[(-380,-95),(-372,-150),(-300,-190),(-190,-205),(-110,-290),(20,-318),(150,-300),(245,-215),(340,-195),(382,-150),(380,-80),(300,-62),(-300,-62)],col)
    blob(c,[(-165,-208),(-95,-276),(-10,-294),(-10,-208)],'#bfe3ee'); blob(c,[(14,-208),(14,-294),(120,-282),(205,-212)],'#bfe3ee')
    line(c,[(2,-205),(4,-80)],'#00000055' if 0 else '#a42d1d',4); line(c,[(-330,-110),(330,-110)],'#a42d1d',5)
    disc(c,-352,-150,17,'#ffe9a8'); rrect(c,346,-165,28,34,8,'#7d1414'); rrect(c,40,-178,48,10,5,'#a42d1d')
    for x in(-225,225): disc(c,x,-62,64,'#17191f'); disc(c,x,-62,34,'#c9ced6'); disc(c,x,-62,12,'#5d6470')
def water(c,y,t,sp,a=.72,col='#a8743c'):
    if y>=RD+66:return
    c.move_to(0,H)
    for x in range(0,W+20,20): c.line_to(x,y+7*sin(x*.017+t*sp)+4*sin(x*.041-t*sp*1.4))
    c.line_to(W,H); c.close_path(); src(c,col,a); c.fill()
    for i in range(16):
        X=(i*197+t*sp*120)%(W+300)-150; Y=y+24+(i*53)%max(30,int(RD-y+150)); line(c,[(X,Y),(X+70+20*sin(i),Y)],'#f1d6a8',5,.4)
def person(c,t,lean):
    with at(c,470,RD+62,1.05,lean):
        line(c,[(-34,0),(-26,-120),(0,-240)],'#24405c',46,1,True); line(c,[(48,0),(34,-120),(0,-240)],'#1c3550',46,1,True)
        rrect(c,-58,-430,116,215,44,'#f2b632'); line(c,[(-44,-400),(-120,-330),(-150,-400-20*sin(t*7))],'#f2b632',34,1,True); line(c,[(44,-400),(120,-350),(165,-420+20*sin(t*7))],'#f2b632',34,1,True)
        disc(c,0,-486,52,'#8a5a3b'); blob(c,[(-56,-486),(-46,-540),(0,-560),(48,-538),(56,-490),(20,-512),(-24,-512)],'#1d1512')
def scene(c,t,cm,cx=540,lift=0,rot=0,sp=2,rain=1,who=0):
    vgrad(c,W,H,[(0,'#54707a'),(.55,'#9db2ab'),(1,'#7a7d6d')])
    for i,x in enumerate(range(-60,1200,150)):   # palms and hills
        blob(c,[(x-150,1130),(x,1010-40*sin(i*2)),(x+170,1130)],'#5e8069',.8)
    for x,k in((90,1),(930,1.15),(1040,.8)):
        line(c,[(x,1230),(x+20*k,1080),(x+12*k,860-60*k)],'#4c4a38',18*k,1,True)
        for j in range(8):
            an=pi*(.02+.137*j)+.05*sin(t*2+j); L=150*k; X,Y=x+12*k,860-60*k; line(c,[(X,Y),(X-L*.6*cos(an),Y-L*.55*sin(an)-14),(X-L*cos(an),Y-L*.25*sin(an)+50)],'#2f6146',15*k,1,True)
    c.rectangle(0,1220,W,110); src(c,'#6f8a5e'); c.fill(); c.rectangle(0,RD-40,W,H); src(c,'#3f4348'); c.fill()
    for i in range(6): rrect(c,40+i*190,RD+190,110,14,6,'#e9e3cf')
    y=RD+62-cm*PX
    if who: person(c,t,rot)
    else:
        with at(c,cx,RD+62-lift,1,rot): car(c)
    water(c,y,t,sp)
    if rain:
        for i in range(60):
            X=(i*97+t*260)%W; Y=(i*211+t*1700)%H; line(c,[(X,Y),(X-10,Y+46)],'#e6f1f2',3,.28)
    return y
def gauge(c,cm,a=1):
    x=960; b=RD+62
    rrect(c,x-26,b-75*PX,52,75*PX,12,'#fdf6e3',a)
    for k in range(0,71,10): line(c,[(x-26,b-k*PX),(x-(4 if k%30 else -8),b-k*PX)],'#20303a',5,a)
    for k in(30,60): text(c,str(k),x-46,b-k*PX+13,38,'#ffffff',al='r',a=a if abs(cm-k)>9 else 0,sh=3)
    poly(c,[(x-34,b-cm*PX),(x-66,b-cm*PX-20),(x-66,b-cm*PX+20)],'#e8452f',a)
def fr(c,t):
    if t<3.4: cm=lerp(8,30,io(t/3)); scene(c,t,cm,540-16*max(0,t-2.4)**2*20,10*io((t-2)/1),.03*io((t-2)),3)
    elif t<7.3: cm=lerp(3,15,io((t-3.6)/1.5)); k=io((t-4.8)/1.2); scene(c,t,cm,rot=-k*(.13+.07*sin(t*5)),who=1,sp=4)
    elif t<16: cm=lerp(15,30,io((t-7.5)/3)); b=io((t-12.6)/1.2); scene(c,t,cm,540,b*(16+7*sin(t*3)),b*.022*sin(t*2.2),2.4)
    elif t<19.2: u=t-16; cm=lerp(30,60,io(u/1.8)); scene(c,t,cm,540-55*u*u,60+10*sin(t*3),.05*sin(t*2)-.03*u,4)
    else: cm=30; scene(c,t,cm,540,0,0,2.4)
    if t<3.4: say(c,t,-.4,3.35,['How deep is','[too deep]','to drive through?'],300,112,('#ffffff','#ffd84d'),'Anton')
    elif t<7.3:
        gauge(c,cm); say(c,t,3.5,7.2,['[15 cm] of fast water','can knock you over'],320,84,('#ffffff','#ffd84d'))
    elif t<16:
        gauge(c,cm); b=RD+62; sub=max(0,cm-17); k=sub/13
        say(c,t,7.4,12.4,['At [30 cm], water pushes','up on the whole car'],320,80,('#ffffff','#ffd84d'))
        arrow(c,540,930,930+120,'#ffffff',18,ez((t-8.6)/.4)); text(c,'weight',590,985,44,'#ffffff',al='l',a=ez((t-8.6)/.4),sh=3)
        for x in(330,750): arrow(c,x,1560,1560-150*k,'#ffd84d',22,cl(k*4))
        if k>.1: text(c,'lift',540,1530,54,'#ffd84d',a=cl(k*3),sh=3)
        say(c,t,12.6,15.9,['A small car can','start to [float]'],320,98,('#ffffff','#ffd84d'))
    elif t<19.2: gauge(c,cm); say(c,t,16.1,19.1,['[60 cm] can carry away','[bigger cars] too'],320,84,('#ffffff','#ffd84d'))
    else:
        say(c,t,19.3,99,['You can’t see','how deep it is.'],320,96); say(c,t,20.4,99,['[Turn around.]'],630,150,('#ffffff','#ffd84d'),'Anton')
if __name__=='__main__': main('mon_flood',fr,W,H,D,[0,2.6,6,9,11.5,14.5,17.4,18.6,20,22.5],lambda p:score(p,D,[(43,50,55,58),(39,46,51,55),(41,48,53,56),(38,45,50,54)],.28,hits=(3.5,7.4,12.6,16.1,20.4),swell=(16,),amb=(8,.13)))
