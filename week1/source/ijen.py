from lib import *
import random
W,H,D=1080,1920,23
R=random.Random(4)
ST=[(R.random()*W,R.random()*900,R.random()) for _ in range(150)]
FL=[(R.random(),R.random(),R.random(),R.random()) for _ in range(150)]
def flames(c,t,path,scale=1,k=1,seed=0):
    """blue fire along a polyline"""
    n=len(FL)
    for i,(u,p,q,s) in enumerate(FL):
        u=(u+seed*.13)%1; x=u*(len(path)-1); j=min(int(x),len(path)-2); X=lerp(path[j][0],path[j+1][0],x-j); Y=lerp(path[j][1],path[j+1][1],x-j)
        ph=(t*(.7+.6*s)+p)%1; h=(90+120*q)*scale
        X+=sin(t*3+i)*10*scale*ph+(q-.5)*40*scale
        a=(1-ph)*min(1,ph*5)*k
        glow(c,X,Y-ph*h,(62-38*ph)*scale,mix(hx('#2f6bff'),hx('#8a5cff'),ph),a*.55)
        if i%3==0: glow(c,X,Y-ph*h*.4,26*scale,'#bfe6ff',a*.6)
def ridge(c,pts,col): poly(c,[(0,H)]+pts+[(W,H)],col)
RIV=[(690,900),(640,1010),(700,1120),(600,1230),(560,1350),(440,1470),(400,1600)]
RIV2=[(690,900),(780,1020),(820,1160),(900,1290)]
def crater(c,t,night=1):
    vgrad(c,W,H,[(0,mix(hx('#7fb2d8'),hx('#070b1f'),night)),(.6,mix(hx('#e9d9b8'),hx('#1a1f45'),night)),(1,mix(hx('#c8b48a'),hx('#0a0d22'),night))])
    for x,y,s in ST:
        disc(c,x,y,1+1.8*s,'#dfe8ff',(.35+.5*s)*night*(.7+.3*sin(t*2+x)))
    ridge(c,[(0,820),(170,740),(330,800),(520,690),(700,770),(880,680),(1080,760)],mix(hx('#9a8f86'),hx('#11152f'),night))
    ridge(c,[(0,1040),(220,960),(450,930),(690,880),(860,940),(1080,900)],mix(hx('#7d7167'),hx('#0b0e22'),night))
    ridge(c,[(0,1500),(260,1430),(520,1540),(800,1450),(1080,1560)],mix(hx('#5f554e'),hx('#070917'),night))
def fr(c,t):
    if t<6.2:
        z=1+.05*t
        with at(c,-640*(z-1),-1150*(z-1),z):
            crater(c,t); glow(c,640,1150,620,'#1c49d8',.42)
            for r in(RIV,RIV2): line(c,r,'#5f9bff',16,.55,True); line(c,r,'#e4f5ff',5,.8,True)
            flames(c,t,RIV,1.1); flames(c,t+3,RIV2,.8,.9,2)
        say(c,t,-.4,2.7,['This lava','is [blue].'],330,150,('#ffffff','#6db6ff'),'Anton')
        say(c,t,2.8,6.1,['Except…','it’s [not lava].'],330,140,('#ffffff','#6db6ff'),'Anton')
    elif t<13:
        u=t-6.2; vgrad(c,W,H,[(0,'#0a1030'),(.52,'#141b45'),(.53,'#2c1c1c'),(1,'#4a1d12')])
        for i in range(26):
            x=(i*173)%W; y=1080+(i*271)%800; blob(c,[(x-60,y),(x,y-38),(x+70,y-6),(x+30,y+40),(x-40,y+34)],'#3a2320',.8)
        glow(c,540,1960,760,'#ff5a1f',.55)
        poly(c,[(470,1010),(610,1010),(585,1250),(640,1480),(590,1920),(480,1920),(505,1480),(455,1250)],'#170d10')
        for i in range(70):
            ph=(t*.42+i/70)%1; y=1900-ph*890; x=540+sin(i*2.3+t*2)*34*(1-.3*ph); disc(c,x,y,9+5*sin(i),'#ffd23e',.75*min(1,ph*6))
        on=ez((u-2.2)/.8)
        if on>0: glow(c,540,900,520,'#1f55ff',.4*on); flames(c,t,[(455,1010),(540,1000),(625,1010)],2.4*on,on*.32)
        poly(c,[(0,1010),(455,1010),(440,1040),(0,1050)],'#54423a'); poly(c,[(1080,1010),(625,1010),(640,1040),(1080,1050)],'#54423a')
        say(c,u,.1,3.2,['Sulphur gas bursts out','at up to [600°C]'],330,82,('#ffffff','#ffd23e'))
        say(c,u,3.3,6.7,['It meets the air','and [catches fire]'],330,88,('#ffffff','#6db6ff'))
        if u>.8: text(c,'sulphur gas',700,1500,46,'#ffd23e',al='l',a=ez((u-.8)/.4))
    elif t<18.2:
        u=t-13; crater(c,t,1-ez((u-2.5)/.8)*.96); n=1-ez((u-2.5)/.8)*.93
        glow(c,640,1150,620,'#1c49d8',.42*n)
        g=io(u/1.9); m=max(2,int(g*(len(RIV)-1))+1); r=RIV[:m]
        for q in(r,RIV2[:max(2,int(g*3)+1)]): line(c,q,'#e8b93a',24,.9,True); line(c,q,'#cfeaff',6,.8*n,True)
        flames(c,t,r,1.1,n); flames(c,t,RIV2[:max(2,int(g*3)+1)],.8,n,2)
        dk='#ffffff' if u<2.7 else '#1b1520'
        say(c,u,.1,2.6,['Some turns liquid and','[flows downhill, burning]'],330,80,('#ffffff','#6db6ff'))
        say(c,u,2.9,5.2,['By day, you can','[barely see it]'],330,92,('#1b1520','#b0361a'),sh=0)
    else:
        u=t-18.2; crater(c,t); glow(c,640,1150,620,'#1c49d8',.42)
        for r in(RIV,RIV2): line(c,r,'#5f9bff',16,.55,True); line(c,r,'#e4f5ff',5,.8,True)
        flames(c,t,RIV,1.1); flames(c,t+3,RIV2,.8,.9,2)
        say(c,u,.1,9,['Kawah Ijen'],320,150,'#ffffff','Anton'); say(c,u,.4,9,['East Java, Indonesia'],405,58,'#9fd0ff')
        say(c,u,1.7,9,['Would you hike up','at night to see it?'],560,72,'#ffffff')
if __name__=='__main__': main('sat_ijen',fr,W,H,D,[0,2,4,7.5,9.2,11.5,14,15,17,21.5],lambda p:score(p,D,[(45,52,57,60),(41,48,53,57),(43,50,55,59),(40,47,52,55)],.32,hits=(2.8,8.6,18.2),swell=(6.2,8.6,13),amb=(30,.05)))
