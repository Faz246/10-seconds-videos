from lib import *
W,H,D=1080,1920,20.5
INK='#12323a'; T0,T1=1.6,11.6
def shark(c):
    blob(c,[(-190,10),(-120,-40),(0,-62),(110,-34),(168,-6),(110,18),(0,46),(-120,40)],'#6d8794'); blob(c,[(-180,14),(-90,22),(40,30),(110,16),(0,48),(-120,42)],'#eef2ee')
    poly(c,[(-30,-52),(26,-130),(44,-50)],'#6d8794'); poly(c,[(150,-6),(215,-86),(196,-4),(212,60)],'#6d8794'); poly(c,[(-40,26),(20,92),(24,30)],'#56707d')
    disc(c,-128,-14,7,INK); line(c,[(-166,22),(-140,28),(-112,24)],INK,5,1,True)
    for i in range(3): line(c,[(-78+i*15,-10),(-82+i*15,18)],'#4c6470',4)
def croc(c):
    blob(c,[(-215,8),(-190,-14),(-110,-16),(-82,-44),(-52,-26),(60,-44),(140,-14),(225,26),(130,28),(60,44),(-70,40),(-110,24)],'#5c8a4a')
    for i in range(9): poly(c,[(-40+i*24,-34+abs(i-4)*3),(-28+i*24,-58+abs(i-4)*4),(-16+i*24,-34+abs(i-4)*3)],'#47703a')
    for x in(-50,-16,70,100): rrect(c,x,30,22,38,9,'#4f7a40')
    disc(c,-80,-34,9,'#f4e28a'); disc(c,-80,-34,4,INK); line(c,[(-208,12),(-100,10)],INK,4)
    for i in range(7): poly(c,[(-200+i*14,10),(-193+i*14,24),(-186+i*14,10)],'#ffffff')
def hippo(c):
    blob(c,[(-60,-60),(60,-84),(170,-50),(190,20),(150,56),(-30,58),(-80,10)],'#8b7488')
    for x in(-30,20,110,150): rrect(c,x,36,38,52,12,'#7a6478')
    blob(c,[(-190,10),(-180,-40),(-120,-54),(-90,-88),(-40,-74),(-40,0),(-80,42),(-160,50)],'#9c8398'); disc(c,-82,-90,15,'#9c8398'); disc(c,-46,-84,13,'#7a6478')
    disc(c,-108,-52,8,INK); disc(c,-172,-14,7,'#5e4a5c'); line(c,[(-184,20),(-140,30),(-98,18)],INK,5,1,True); rrect(c,-160,24,12,18,4,'#ffffff')
def snail(c,t=0):
    blob(c,[(-190,60),(-168,24),(-150,-28),(-120,-34),(-104,10),(-40,34),(120,40),(210,66),(100,76),(-150,76)],'#d8b98a')
    for x in(-146,-122): line(c,[(x,-24),(x-14+4*sin(t*3),-82)],'#d8b98a',9); disc(c,x-14+4*sin(t*3),-84,9,INK)
    # spiral shell
    blob(c,[(-70,20),(-60,-60),(10,-104),(86,-80),(118,-10),(92,40),(0,50)],'#b4552d')
    c.set_line_width(10); src(c,'#7a3216'); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(90):
        a=i*.16; r=82-i*.86; x,y=22+r*cos(a+.6),-22+r*sin(a+.6)*.86; (c.move_to if i==0 else c.line_to)(x,y)
    c.stroke()
AN=[('Shark',shark),('Crocodile',croc),('Hippo',hippo),('Freshwater snail',snail)]
BG=['#ffd9a0','#bfe3c0','#e6cbe6','#a9dbe6']
def fr(c,t):
    r=t-T1; c.rectangle(0,0,W,H); src(c,'#fff6e4'); c.fill()
    if r<.5:
        o=1-ez(r/.4)
        text(c,'10 SECONDS TO ANSWER',540,215,40,'#c4472b',a=o)
        for i,l in enumerate(['Which one is linked to','the [most human deaths]','every year?']): text(c,l,540,310+i*92,80,(INK,'#c4472b'),a=o,maxw=900)
        for i,(n,d) in enumerate(AN):
            y=590+i*205; k=bk((t+.8-.1*i)/.4)
            with at(c,540,y+92,1,0): 
                rrect(c,-450*k,-94,900*k,188,34,BG[i],o)
            if k>.6:
                c.save(); c.rectangle(90,y,900,186); c.clip()
                with at(c,300,y+104+4*sin(t*2+i),.82): 
                    c.push_group(); d(c,t) if d is snail else d(c); c.pop_group_to_source(); c.paint_with_alpha(o)
                c.restore(); text(c,n,535,y+112,54,INK,al='l',a=o,maxw=430)
        p=cl((t-T0)/(T1-T0)); w=900*(1-p); n=math.ceil(10*(1-p)-1e-6); col='#1f7a8c' if n>3 else '#c4472b'
        rrect(c,90,1440,900,34,17,'#ead9ba',o)
        if w>34: rrect(c,90,1440,w,34,17,col,o)
        ph=((t-T0)%1) if t>=T0 else 1
        text(c,str(n),540,1600,110*(1+.18*(1-ez(ph/.3))),col,'Anton',a=o)
    if r>0:
        g=ez(r/.5); rad=lerp(100,2300,g); disc(c,300,1300,rad,'#a9dbe6')
        with at(c,lerp(300,540,g),lerp(1300,780,g),lerp(.92,2.1,bk(r/.6))): snail(c,t)
        say(c,r,.35,99,['The snail'],420,170,INK,'Anton',sh=0)
        # worm larvae
        if r>2.4:
            for i in range(26):
                q=((r-2.4)*.28+i/26)%1; an=i*2.4; x=600+cos(an)*(80+430*q); y=800+sin(an)*(60+300*q); 
                with at(c,x,y,1,an+sin(t*6+i)): line(c,[(0,0),(12,6*sin(t*9+i)),(26,0)],'#c4472b',6,(1-q)*cl((r-2.4)*2),True)
        say(c,r,.9,3.6,['It’s not the snail itself…'],1130,64,INK,sh=0)
        say(c,r,3.7,99,['It carries a [parasite]','that infects people','through the water'],1090,72,(INK,'#c4472b'),sh=0)
        say(c,r,5.4,99,['Over [10,000 deaths] a year'],1400,64,(INK,'#c4472b'),sh=0); say(c,r,5.8,99,['Schistosomiasis · WHO estimate'],1470,40,'#3d6670',sh=0)
if __name__=='__main__': main('tue_snail',fr,W,H,D,[0,.4,5,10.5,11.75,12.2,13.6,15.6,17.6,20],lambda p:score(p,D,[(48,55,60,64),(45,52,57,60),(41,48,53,57),(43,50,55,59)],.25,arp=.06,bed=.07,hits=(11.65,15.3,17),swell=(11.6,),ticks=[(T0+i,i>=7) for i in range(10)]))
