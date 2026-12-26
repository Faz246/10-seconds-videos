from lib import *
import snail as S
K=1.4
P=[(290,800,'shark'),(790,800,'croc'),(290,1270,'hippo'),(790,1270,'snail')]
def fr(c,t):
    if t>=K: return S.fr(c,t-K)
    c.rectangle(0,0,1080,1920); src(c,'#12323a'); c.fill()
    for i,(x,y,n) in enumerate(P):
        rrect(c,x-235,y-215,470,430,46,S.BG[i]); k=.92+.07*sin(t*9+i*1.6)
        with at(c,x+8*sin(t*11+i),y+10*cos(t*8+i),k*(.98 if n!='snail' else 1.02),.05*sin(t*10+i)): getattr(S,n)(c,t) if n=='snail' else getattr(S,n)(c)
    text(c,'One of these',540,330,130,'#ffffff','Anton',maxw=940); text(c,'kills [thousands].',540,475,130,('#ffffff','#ffb43d'),'Anton',maxw=940)
D=S.D+K
if __name__=='__main__': main('tue_snail_v2',fr,1080,1920,D,[0,.4,.9,1.3,1.45,6,12.5,13.3,17,21.5],lambda p:score(p,D,[(48,55,60,64),(45,52,57,60),(41,48,53,57),(43,50,55,59)],.25,arp=.06,bed=.07,hits=(0,11.65+K,15.3+K,17+K),swell=(K,11.6+K),ticks=[(S.T0+K+i,i>=7) for i in range(10)]))
