from lib import *
import random
W,H,D=1080,1920,23
R=random.Random(9); CL=[(R.random(),R.random(),R.random()) for _ in range(26)]
def sky(c,t,x,y,w,h):
    c.save(); c.rectangle(x,y,w,h); c.clip(); _sky(c,t,x,y,w,h); c.restore()
def _sky(c,t,x,y,w,h):
    vgrad(c,w,h,[(0,'#1b5fb0'),(.55,'#7fbdea'),(1,'#dff1fb')],y,y+h,x)
    for a,b,s in sorted(CL,key=lambda q:q[1]):
        X=x-200+((a*1.4*w-t*(18+70*b))%(w+400)); Y=y+h*(.55+.45*b); r=40+90*b
        for k in range(5): disc(c,X+(k-2)*r*.8,Y-(12 if k%2 else 30)*b,r*(.7+.3*(k%2)),'#ffffff',.55)
def pane(c,x,y,w,h,r): rrect(c,x,y,w,h,r)
def win(c,t,fog=0,hole=1):
    c.rectangle(-600,-900,2300,3800); src(c,'#e9e4da'); c.fill()
    for X in(-250,1330): rrect(c,X-300,560,600,880,250,'#d5cfc2'); 
    line(c,[(-600,1640),(1700,1640)],'#cfc8ba',10)
    rrect(c,200,520,680,960,300,'#cdc6b8'); rrect(c,226,546,628,908,280,'#f6f2ea'); rrect(c,268,590,544,820,240,'#b9b2a4')
    c.save(); rrect(c,284,606,512,788,228); c.clip(); sky(c,t,284,606,512,788)
    blob(c,[(284,1240),(480,1170),(800,1040),(800,1090),(560,1240),(300,1330)],'#d7dde2'); poly(c,[(770,1050),(812,960),(812,1080)],'#c4472b')
    if fog: c.rectangle(284,606,512,788); src(c,'#ffffff',.72*fog); c.fill()
    line(c,[(350,1000),(470,690)],'#ffffff',26,.18); c.restore()
    if hole: disc(c,540,1316,11,'#24303a'); disc(c,540,1316,15,'#ffffff',.25)
def fr(c,t):
    if t<6.6:
        z=lerp(1,1.12,t/3) if t<3 else lerp(1.12,5.2,io((t-3)/1.6))
        fx,fy=540,1316; 
        with at(c,540-fx*z+0,lerp(1316,1000,io((t-3)/1.6))-fy*z,z): win(c,t)
        if t<3.1:
            k=.5+.5*sin(t*6); c.new_path(); c.arc(540,1316,46+10*k,0,7); c.set_line_width(9); src(c,'#e8452f'); c.stroke()
            rrect(c,70,200,940,310,40,'#123a63'); say(c,t,-.4,3.05,['There’s a [hole] in','your plane window'],325,100,('#ffffff','#ffd84d'),maxw=860)
        else: 
            rrect(c,70,200,940,300,40,'#123a63'); say(c,t,3.2,6.5,['It’s there','[on purpose]'],330,120,('#ffffff','#ffd84d'),'Anton')
    elif t<18.6:
        u=t-6.6; vgrad(c,W,H,[(0,'#123a63'),(1,'#0b2542')])
        # cabin left, outside right
        c.rectangle(0,640,430,900); src(c,'#f3e3c3'); c.fill(); sky(c,t,700,640,380,900)
        P=[(430,'inner'),(520,'middle'),(670,'outer')]; 
        c.rectangle(430,640,270,900); src(c,'#cfe3ee'); c.fill()
        op=io((u-3)/1)
        for x,n in P:
            w=16 if n=='inner' else 26 if n=='middle' else 36
            rrect(c,x-w/2,620,w,940,8,'#6fa9cc' if n!='outer' else mix(hx('#6fa9cc'),hx('#ffb02e'),io((u-6)/.8)))
        # hole in the middle pane and the matching gap under the inner pane
        c.rectangle(505,1392,30,46); src(c,'#cfe3ee'); c.fill(); 
        for x,n,y in((330,'inner',585),(520,'middle',540),(740,'outer',585)): text(c,n,x,y,46,'#ffffff',a=ez((u-.5)/.4))
        text(c,'CABIN',205,1620,46,'#f3e3c3'); text(c,'OUTSIDE',880,1620,46,'#9fd0ff')
        # air dots
        for i in range(90):
            a=(i*.618)%1; b=(i*.367)%1; x=30+a*380+10*sin(t*2+i); y=680+b*830+10*cos(t*1.7+i); disc(c,x,y,9,'#d08a2e',.85)
        g=io((u-3.2)/2)
        for i in range(34):
            a=(i*.618)%1; b=(i*.367)%1
            if i/34<g: 
                k=ez((g-i/34)*4); x=lerp(520,552+a*88,k)+6*sin(t*2+i); y=lerp(1415,680+b*830,k); disc(c,x,y,9,'#d08a2e',.85)
        for i in range(14): a=(i*.618)%1; b=(i*.367)%1; disc(c,730+a*320+10*sin(t+i),690+b*800,9,'#ffffff',.5)
        if g>.02:
            for i in range(6): ph=(t*.9+i/6)%1; disc(c,lerp(460,580,ph),1415+4*sin(i+t*3),8,'#d08a2e',sin(ph*pi)*(1-io((u-7)/1)*.6))
            c.new_path(); c.arc(520,1415,58,0,7); c.set_line_width(8); src(c,'#e8452f',ez((u-3.2)/.3)*(1-io((u-6.2)/.5))); c.stroke()
        k=io((u-6.2)/1)
        for i in range(5): harrow(c,565,565+75*k,760+i*150,'#c4472b',12,k)
        say(c,u,.1,3,['The window is really','[three layers]'],300,88,('#ffffff','#ffd84d'))
        say(c,u,3.1,6,['The hole lets cabin air','[into the gap]'],300,84,('#ffffff','#ffd84d'))
        say(c,u,6.1,9,['So the [outer] pane','takes the pressure'],300,88,('#ffffff','#ffd84d'))
        say(c,u,9.1,11.9,['…and the middle one','waits as a [backup]'],300,88,('#ffffff','#ffd84d'))
        if u>9: 
            q=ez((u-9.2)/.4); c.new_path(); rrect(c,488,606,64,968,20); c.set_line_width(9); src(c,'#ffd84d',q*(.7+.3*sin(t*6))); c.stroke()
    else:
        u=t-18.6; win(c,t,1-io((u-.5)/1.4)); rrect(c,70,200,940,300,40,'#123a63')
        say(c,u,.05,2.2,['Bonus: it also','[clears the fog]'],325,96,('#ffffff','#ffd84d')); say(c,u,2.3,99,['Window or aisle?'],380,104,'#ffffff')
if __name__=='__main__': main('wed_window',fr,W,H,D,[0,2,3.8,5.5,8,11.5,14,16.8,19.3,22],lambda p:score(p,D,[(48,55,60,64),(47,55,59,62),(45,52,57,60),(41,48,53,57)],.27,hits=(3.2,9.7,12.7,15.7),swell=(6.6,18.6),amb=(40,.07)))
