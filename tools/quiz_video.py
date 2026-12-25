import numpy as np, cv2, math, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont
import cairocffi as cairo
W,H,FPS=1080,1920,30
T0,T1,END=1.5,11.5,16.0
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
CREAM=(255,243,220);YEL=(255,201,60);MUT=(176,170,205);CORAL=(255,107,84)
rng=np.random.default_rng(7)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def back(x):
    x=min(max(x,0),1); c=1.5; return 1+(c+1)*(x-1)**3+c*(x-1)**2
# seamless noise
def noise(w,h,cx,cy,oct=5):
    o=np.zeros((h,w),np.float32);a=1;s=0
    for i in range(oct):
        g=rng.random((cy*2**i+1,cx*2**i),dtype=np.float32); g=np.concatenate([g[:,-2:],g,g[:,:2]],1)
        k=w//(cx*2**i); b=cv2.resize(g,(g.shape[1]*k,h),interpolation=cv2.INTER_CUBIC)[:,2*k:2*k+w]
        o+=a*b;s+=a;a*=.5
    return o/s
def grad(v,stops):
    xs=[s[0] for s in stops]
    return np.stack([np.interp(v,xs,[s[1][c] for s in stops]) for c in range(3)],-1).astype(np.uint8)
TW,TH=2048,1024
yy,xx=np.mgrid[0:TH,0:TW].astype(np.float32)
def warp(tex,n,amp): return cv2.remap(tex,(xx+(n-.5)*amp)%(TW-1),np.clip(yy+(n-.5)*amp*.4,0,TH-1),cv2.INTER_LINEAR)
def mercury():
    n=noise(TW,TH,8,4,6); g=80+110*n
    for _ in range(170):
        x,y,r=rng.integers(0,TW),rng.integers(100,TH-100),int(8+50*rng.random()**3)
        for dx in(-TW,0,TW):
            cv2.circle(g,(int(x+dx),int(y)),r,float(95+40*rng.random()),-1,cv2.LINE_AA)
            cv2.circle(g,(int(x+dx),int(y)),r,185.,max(2,r//8),cv2.LINE_AA)
    g=cv2.GaussianBlur(g,(0,0),1.5)
    return grad(g,[(60,(70,66,70)),(130,(142,134,132)),(200,(214,205,196))])
def venus():
    n=noise(TW,TH,4,4,5); m=noise(TW,TH,4,14,5)
    v=warp(m,n,420)
    return grad(v,[(.25,(176,104,40)),(.45,(226,160,74)),(.6,(246,205,128)),(.8,(255,238,190))])
def mars():
    n=noise(TW,TH,4,3,6)
    t=grad(n,[(.3,(92,38,30)),(.44,(158,66,40)),(.58,(212,100,56)),(.75,(238,152,98))])
    cap=np.clip((95+60*(n-.5)-yy)/14,0,1)[...,None]
    return (t*(1-cap)+np.array((250,240,232))*cap).astype(np.uint8)
def jupiter():
    n=noise(TW,TH,8,8,5)
    b=.5+.28*np.sin(yy/TH*41)+.2*np.sin(yy/TH*77+1)
    t=grad(warp(b.astype(np.float32),n,110),[(.1,(136,78,50)),(.35,(190,130,88)),(.6,(232,200,160)),(.9,(250,236,212))])
    for x in(500,1524):
        cv2.ellipse(t,(x,660),(120,62),0,0,360,(240,214,180),-1,cv2.LINE_AA)
        cv2.ellipse(t,(x,660),(98,46),0,0,360,(196,82,54),-1,cv2.LINE_AA)
    return cv2.GaussianBlur(t,(0,0),1.6)
TEX=[mercury(),venus(),mars(),jupiter()]
NAMES=['Mercury','Venus','Mars','Jupiter']; SPIN=[1,-1,1,1]
class Sph:
    def __init__(s,r):
        d=2*r+4;c=d/2-.5
        y,x=np.mgrid[0:d,0:d].astype(np.float32);x=(x-c)/r;y=(y-c)/r
        q=np.sqrt(x*x+y*y);s.a=np.clip((1-q)*r+.5,0,1).astype(np.float32)
        z=np.sqrt(np.clip(1-q*q,0,1))
        t=.2;x2=x*math.cos(t)+y*math.sin(t);y2=-x*math.sin(t)+y*math.cos(t)
        s.u=(np.arctan2(x2,z)/(2*math.pi)*TW).astype(np.float32);s.v=((np.arcsin(np.clip(y2,-1,1))/math.pi+.5)*(TH-1)).astype(np.float32)
        l=np.clip(-.5*x-.55*y+.67*z,0,1);s.sh=np.repeat((.13+1.0*l**.8)[...,None],3,2).astype(np.float32)
    def draw(s,i,rot):
        t=cv2.remap(TEX[i],(s.u+rot*TW)%TW,s.v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
        return cv2.multiply(t,s.sh,dtype=cv2.CV_8U),s.a
S1,S2=Sph(120),Sph(270)
def blit(f,rgb,a,cx,cy,op=1.,sc=1.):
    if op<=0.003 or sc<=.01:return
    if sc!=1:
        sz=(max(1,round(rgb.shape[1]*sc)),max(1,round(rgb.shape[0]*sc)));m=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR
        rgb=cv2.resize(rgb,sz,interpolation=m);a=cv2.resize(a,sz,interpolation=m)
    h,w=a.shape;x=round(cx-w/2);y=round(cy-h/2)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0:return
    A=(a[y0-y:y1-y,x0-x:x1-x]*op)[...,None];p=f[y0:y1,x0:x1]
    p[:]=(p*(1-A)+rgb[y0-y:y1-y,x0-x:x1-x]*A+.5).astype(np.uint8)
def text(runs,size,track=0):  # runs: [(str,color)]
    ft=ImageFont.truetype(F,size);w=int(sum(ft.getlength(s)+track*len(s) for s,_ in runs))+12
    im=Image.new('L',(w,int(size*1.5)));col=np.zeros((im.height,w,3),np.uint8);d=ImageDraw.Draw(im);x=6
    for s,c in runs:
        x0=int(x)
        for ch in (s if track else [s]):
            d.text((x,size*.1),ch,font=ft,fill=255);x+=ft.getlength(ch)+track
        col[:,x0:]=c
    return col,np.asarray(im,np.float32)/255
def background():
    v=np.linspace(0,1,H)[:,None]*np.ones((1,W))
    b=grad(v,[(0,(44,22,74)),(.45,(24,14,52)),(1,(10,8,28))]).astype(np.float32)
    n=cv2.resize(noise(1024,1024,4,4,4),(W,H));b*=(.75+.5*n)[...,None]
    y,x=np.mgrid[0:H,0:W];g=np.exp(-((x-140)**2+(y+120)**2)/(2*430**2))[...,None];b+=g*np.array((190,92,40))
    b+=rng.normal(0,1.2,(H,W,1))
    b=np.clip(b,0,255).astype(np.uint8)
    for _ in range(260):
        p=(int(rng.integers(0,W*8)),int(rng.integers(0,H*8)));c=int(90+150*rng.random()**2)
        cv2.circle(b,p,int(8*(.8+1.7*rng.random()**4)),(c,c,min(255,c+20)),-1,cv2.LINE_AA,3)
    return b
BG=background()
TAG=text([('10 SECONDS TO ANSWER',YEL)],36,4)
Q=[text(r,78) for r in ([('Which planet takes',CREAM)],[('longer',YEL),(' to spin once',CREAM)],[('than to go around',CREAM)],[('the Sun?',CREAM)])]
LAB=[text([(l+'  ',YEL),(n,CREAM)],46) for l,n in zip('ABCD',NAMES)]
DIG=[text([(str(i),CREAM if i>3 else CORAL)],84) for i in range(11)]
POS=[(330,825),(750,825),(330,1175),(750,1175)]
VEN=text([('Venus',CREAM)],170)
L1=text([('One spin',MUT)],46);L2=text([('One trip around the Sun',MUT)],46)
D1=text([('243 days',(40,20,50))],56);D2=text([('225 days',(40,20,50))],56)
BKW=text([('It spins backwards, too',YEL)],50)
def patch(w,h,fn):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(s);fn(c);s.flush()
    b=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4).astype(np.float32)
    a=b[...,3]/255;rgb=b[...,2::-1]/np.maximum(a,1e-3)[...,None]
    return np.clip(rgb,0,255),a
def ring(fr,col):
    def fn(c):
        c.set_line_width(12);c.set_source_rgba(1,1,1,.14);c.arc(100,100,74,0,7);c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND);e=-math.pi/2+2*math.pi*fr;k=[v/255 for v in col]
        if fr>.001:c.set_source_rgb(*k);c.arc(100,100,74,-math.pi/2,e);c.stroke()
        c.set_source_rgb(1,.95,.86);c.arc(100+74*math.cos(e),100+74*math.sin(e),13,0,7);c.fill()
    return patch(200,200,fn)
def bar(w,col):
    def fn(c):
        r=20;c.set_source_rgb(*[v/255 for v in col]);w2=max(w,2*r)
        c.arc(w2-r,r,r,-math.pi/2,0);c.arc(w2-r,92-r,r,0,math.pi/2);c.arc(r,92-r,r,math.pi/2,math.pi);c.arc(r,r,r,math.pi,1.5*math.pi);c.fill()
    return patch(822,92,fn)
def left(f,s,x,cy,op=1.):blit(f,*s,x+s[1].shape[1]/2-6,cy,op)
def frame(t):
    f=BG.copy();r=t-T1;out=1-ease(r/.3)
    blit(f,*TAG,540,215,out)
    for i,l in enumerate(Q):blit(f,*l,540,322+i*94,out)
    for i in range(4):
        e=back((t+.2-.12*i)/.45);x,y=POS[i];rot=.1*i+SPIN[i]*t*.09
        if i==1 and r>0:continue
        blit(f,*S1.draw(i,rot),x,y,out,max(e,0)*(.8+.2*out))
        blit(f,*LAB[i],x,y+165,out*ease((t-.05-.12*i)/.3))
    if r<=0 or out>0:
        p=min(max((t-T0)/(T1-T0),0),1);n=max(0,math.ceil((T1-T0)*(1-p)-1e-6));col=YEL if n>3 else CORAL
        o=out*ease((t-.6)/.4);blit(f,*ring(1-p,col),540,1470,o)
        ph=((t-T0)%1) if t>=T0 else 1
        blit(f,*DIG[n],540,1470,o,1+.22*(1-ease(ph/.3)))
    if r>0:
        e=ease(r/.6);x=750+(540-750)*e;y=825+(560-825)*e
        blit(f,*S2.draw(1,.1-t*.09),x,y,1,.444+.556*e)
        blit(f,*LAB[1],750,825+165,out)
        blit(f,*VEN,540,955,ease((r-.3)/.3),.8+.2*back((r-.3)/.45))
        for l,d,y,w,c,st in((L1,D1,1140,820,YEL,.8),(L2,D2,1320,820*225/243,CREAM,1.2)):
            left(f,l,130,y-10,ease((r-st)/.3))
            k=ease((r-st)/.7)
            if k>0:
                b=bar(w*k,c);blit(f,*b,130+411,y+72,min(1,k*5));left(f,d,160,y+75,ease((r-st-.3)/.3))
        blit(f,*BKW,540,1510,ease((r-2.2)/.35))
    return f
def audio():
    sr=48000;n=int(END*sr);a=np.zeros(n)
    def add(t,s,g):
        i=int(t*sr);s=s[:n-i];a[i:i+len(s)]+=s*g
    def tone(fr,d,dec):
        t=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*fr*t)+.3*np.sin(4*np.pi*fr*t))*np.exp(-t*dec)*np.minimum(t/.003,1)
    for i in range(4):add(.15+.12*i,tone(392*2**(i*2/12),.3,16),.22)
    for i in range(10):
        l=i>=7;add(T0+i,tone(1175 if l else 784,.2,28),.34 if l else .22);add(T0+i+.5,tone(523,.12,40),.09)
    t=np.arange(n)/sr
    bed=sum(np.sin(2*np.pi*f*t+k) for k,f in enumerate((98,146.8,196,233.1)))/4
    a+=bed*(.05+.07*np.clip((t-T0)/10,0,1))*np.clip(t/.4,0,1)*np.clip((T1-t)/.08,0,1)
    d=int(.5*sr);w=np.diff(np.cumsum(rng.normal(0,1,d+1))*.995);w=np.convolve(w,np.ones(24)/24,'same');add(T1-.35,w*np.sin(np.linspace(0,np.pi,d))**2,.45)
    for i,f in enumerate((392,493.9,587.3,784)):add(T1+.05+.07*i,tone(f,2.6,2.2),.2)
    for s,f in((.8,587.3),(1.2,493.9),(2.2,880)):add(T1+s,tone(f,.5,9),.16)
    a*=np.clip((END-t)/.4,0,1);a=np.tanh(a*1.3);a*=.8/np.abs(a).max()
    with wave.open('a.wav','wb') as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((a*32767).astype('<i2').tobytes())
def seg(name,a,b):
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{name}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{name}.mp4',f'{name}.mp4')
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        im=[frame(t) for t in(0,.5,5,10.2,11.7,12.5,13.2,15)]
        Image.fromarray(np.vstack([np.hstack([cv2.resize(x,(486,864),interpolation=cv2.INTER_AREA) for x in im[k:k+4]]) for k in(0,4)])).save('sheet.png')
    elif sys.argv[1]=='audio':audio()
    else:
        m=int(T1*FPS);seg(*{'A':('A',0,m),'B':('B',m,int(END*FPS))}[sys.argv[1]])
