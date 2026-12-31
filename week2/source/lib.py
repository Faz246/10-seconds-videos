import cairocffi as cairo, math, subprocess, os, sys, wave, numpy as np
from math import pi,sin,cos
FPS=30
def hx(h,a=1): return (int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a)
def cl(x,a=0,b=1): return max(a,min(b,x))
def ez(x): x=cl(x); return 1-(1-x)**3
def io(x): x=cl(x); return x*x*(3-2*x)
def bk(x): x=cl(x); k=1.6; return 1+(k+1)*(x-1)**3+k*(x-1)**2
def lerp(a,b,x): return a+(b-a)*x
def mix(a,b,x): return tuple(lerp(p,q,x) for p,q in zip(a,b))
def vis(t,a,b,f=.3): return cl((t-a)/f)*cl((b-t)/f)
def src(c,col,a=1):
    if isinstance(col,str): col=hx(col)
    c.set_source_rgba(col[0],col[1],col[2],(col[3] if len(col)>3 else 1)*a)
def vgrad(c,W,H,stops,y0=0,y1=None,x0=0):
    g=cairo.LinearGradient(0,y0,0,H if y1 is None else y1)
    for p,col in stops:
        col=hx(col) if isinstance(col,str) else col; g.add_color_stop_rgba(p,*(tuple(col)+(1,))[:4])
    c.set_source(g); c.rectangle(x0,y0,W,(H if y1 is None else y1)-y0); c.fill()
def glow(c,x,y,r,col,a=1,add=True):
    col=hx(col) if isinstance(col,str) else col
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col[:3],a); g.add_color_stop_rgba(.4,*col[:3],a*.38); g.add_color_stop_rgba(1,*col[:3],0)
    c.save()
    if add: c.set_operator(cairo.OPERATOR_ADD)
    c.set_source(g); c.arc(x,y,r,0,7); c.fill(); c.restore()
def smooth(c,pts,closed=True):
    n=len(pts); c.move_to(*pts[0])
    for i in range(n if closed else n-1):
        g=(lambda j:pts[j%n]) if closed else (lambda j:pts[cl(j,0,n-1)])
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
        c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    if closed:c.close_path()
def blob(c,pts,col,a=1): smooth(c,pts); src(c,col,a); c.fill()
def poly(c,pts,col,a=1):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); src(c,col,a); c.fill()
def line(c,pts,col,w,a=1,sm=False):
    c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if sm: smooth(c,pts,False)
    else:
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    src(c,col,a); c.stroke()
def disc(c,x,y,r,col,a=1): c.new_path(); c.arc(x,y,r,0,7); src(c,col,a); c.fill()
def rrect(c,x,y,w,h,r,col=None,a=1):
    c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
    if col is not None: src(c,col,a); c.fill()
def arrow(c,x,y0,y1,col,w=16,a=1):
    s=1 if y1>y0 else -1
    if abs(y1-y0)<8: return
    h=min(w*1.9,abs(y1-y0)); line(c,[(x,y0),(x,y1-s*h)],col,w,a) if abs(y1-y0)>h else None
    poly(c,[(x-w*1.5,y1-s*h),(x+w*1.5,y1-s*h),(x,y1)],col,a)
def harrow(c,x0,x1,y,col,w=12,a=1):
    c.save(); c.translate(0,0); s=1 if x1>x0 else -1; h=min(w*1.9,abs(x1-x0))
    if abs(x1-x0)>h: line(c,[(x0,y),(x1-s*h,y)],col,w,a)
    poly(c,[(x1-s*h,y-w*1.5),(x1-s*h,y+w*1.5),(x1,y)],col,a); c.restore()
class at:
    def __init__(s,c,x=0,y=0,sc=1,rot=0,sy=None): s.c=c;s.v=(x,y,sc,rot,sy)
    def __enter__(s):
        x,y,k,r,sy=s.v; s.c.save(); s.c.translate(x,y); s.c.rotate(r); s.c.scale(k,k if sy is None else sy)
    def __exit__(s,*a): s.c.restore()
def font(c,f,size): c.select_font_face(f,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if f in('Poppins','DM Sans') else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def wid(c,s,f,size): font(c,f,size); return c.text_extents(s)[4]
def text(c,s,x,y,size,col='#ffffff',f='Poppins',al='c',a=1,maxw=None,sh=0):
    """s may hold [marked] words drawn in the accent given as col=(base,accent)"""
    base,acc=col if isinstance(col,tuple) and isinstance(col[0],str) else (col,col)
    runs=[];cur='';on=False
    for ch in s:
        if ch in'[]': runs.append((cur,on));cur='';on=ch=='['
        else:cur+=ch
    runs.append((cur,on)); w=sum(wid(c,r,f,size) for r,_ in runs)
    if maxw and w>maxw: size*=maxw/w; w=sum(wid(c,r,f,size) for r,_ in runs)
    px=x-(w/2 if al=='c' else w if al=='r' else 0); font(c,f,size)
    for r,o in runs:
        if sh: c.move_to(px,y+sh*.6); src(c,'#000000',a*.45); c.show_text(r)
        c.move_to(px,y); src(c,acc if o else base,a); c.show_text(r); px+=wid(c,r,f,size)
def say(c,t,a,b,lines,y,size,col='#ffffff',f='Poppins',x=540,al='c',maxw=900,lead=1.16,sh=4):
    v=vis(t,a,b,.22)
    if v<=0: return
    for i,l in enumerate(lines):
        k=ez((t-a-.07*i)/.35); text(c,l,x,y+i*size*lead+(1-k)*26,size,col,f,al,k*cl((b-t)/.22),maxw,sh)
# ---------- sound
SR=48000
def tone(f,d,dec,h=(1,.3,.1)):
    t=np.arange(int(d*SR))/SR; return sum(a*np.sin(2*pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*dec)*np.minimum(t/.004,1)
def noise(d,lo): 
    r=np.random.default_rng(3); n=r.normal(0,1,int(d*SR)); k=int(lo); return np.convolve(n,np.ones(k)/k,'same')*math.sqrt(k)*.4
def mid(n): return 440*2**((n-69)/12)
def score(path,dur,chords,step=.3,beat=4,arp=.09,bed=.10,hits=(),ticks=(),amb=None,swell=()):
    n=int(dur*SR); a=np.zeros(n)
    def add(t,s,g):
        i=int(t*SR); 
        if i<n and i>=0: s=s[:n-i]; a[i:i+len(s)]+=s*g
    L=step*beat*2; k=0; t=0
    while t<dur:
        ch=chords[k%len(chords)]; m=int(min(L*1.25,dur-t)*SR); tt=np.arange(m)/SR; env=np.minimum(tt/.5,1)*np.clip((L*1.25-tt)/.5,0,1)
        for j,q in enumerate(ch): add(t,(np.sin(2*pi*mid(q)*tt)+.35*np.sin(2*pi*mid(q)*1.003*tt)+.15*np.sin(4*pi*mid(q)*tt))*env,bed/len(ch)*2)
        for i in range(beat*2): add(t+i*step,tone(mid(ch[(i*2+k)%len(ch)]+12),.9,5),arp*(1 if i%beat==0 else .7))
        t+=L;k+=1
    if amb: add(0,noise(dur,amb[0]),amb[1])
    for h in hits: add(h,tone(mid(chords[0][0]-12),.8,5,(1,.5)),.35); add(h,tone(mid(chords[0][2]+24),1.2,4),.12)
    for h in swell: d=.6; w=noise(d,18)*np.linspace(0,1,int(d*SR))**2; add(h-d,w,.22)
    for tk,hi in ticks: add(tk,tone(1175 if hi else 784,.2,28),.3 if hi else .2)
    tt=np.arange(n)/SR; a*=np.clip(tt/.15,0,1)*np.clip((dur-tt)/.7,0,1); a=np.tanh(a*1.3); a*=.8/np.abs(a).max()
    with wave.open(path,'wb') as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((a*32767).astype('<i2').tobytes())
# ---------- output
def render(fn,W,H,t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); fn(c,t); s.flush(); return s
def sheet(fn,W,H,ts,out,cols=5,w=380):
    k=w/W; h=int(H*k); rows=-(-len(ts)//cols); S=cairo.ImageSurface(cairo.FORMAT_RGB24,cols*w,rows*h); C=cairo.Context(S)
    for i,t in enumerate(ts):
        C.save(); C.translate((i%cols)*w,(i//cols)*h); C.rectangle(0,0,w,h); C.clip(); C.scale(k,k); C.set_source_surface(render(fn,W,H,t)); C.paint(); C.restore()
    S.write_to_png(out)
def seg(fn,W,H,a,b,out):
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -threads 1 -crf {os.environ.get('CRF','19')} -preset {os.environ.get('PRE','veryfast')} -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {out}.tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(bytes(render(fn,W,H,i/FPS).get_data()))
    p.stdin.close(); assert p.wait()==0; os.rename(out+'.tmp.mp4',out+'.mp4')
def main(name,fn,W,H,dur,ts,audio):
    m=sys.argv[1]
    if m=='sheet': sheet(fn,W,H,ts,name+'_sheet.png',cols=5 if H>W else 4,w=380 if H>W else 480); return
    N=int(dur*FPS); audio(name+'.wav')
    ps=[os.fork() for _ in ()]
    pid=os.fork()
    if pid==0: seg(fn,W,H,0,N//2,name+'_a'); os._exit(0)
    seg(fn,W,H,N//2,N,name+'_b'); assert os.waitpid(pid,0)[1]==0
    open(name+'.txt','w').write(f'file {name}_a.mp4\nfile {name}_b.mp4\n')
    subprocess.check_call(f'ffmpeg -y -loglevel error -f concat -i {name}.txt -i {name}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 48000 -movflags +faststart -shortest {name}.mp4'.split())
