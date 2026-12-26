from lib import *
import flood as F
K=1.5
def fr(c,t):
    if t>=K: return F.fr(c,t-K)
    u=t; z=1.12
    with at(c,540-540*z,1250-1250*z,z): F.scene(c,2+t,34,620-330*u,16+16*sin(t*7),-.06+.10*sin(t*5),5)
    text(c,'[30 cm] of water',540,330,122,('#ffffff','#ffd84d'),'Anton',maxw=940,sh=5); text(c,'can do this.',540,470,122,'#ffffff','Anton',maxw=940,sh=5)
D=F.D+K
if __name__=='__main__': main('mon_flood_v2',fr,F.W,F.H,D,[0,.4,.9,1.4,1.55,4.2,7.5,13,18.5,23.8],lambda p:score(p,D,[(43,50,55,58),(39,46,51,55),(41,48,53,56),(38,45,50,54)],.28,hits=(0,K,3.5+K,7.4+K,12.6+K,16.1+K,20.4+K),swell=(K,16+K),amb=(8,.13)))
