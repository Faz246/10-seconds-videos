from ocean import *
def th(c,t):
    vgrad(c,1280,720,[(0,'#4cc3dc'),(.25,'#0f5a90'),(.6,'#061d3d'),(1,'#02050d')])
    with at(c,1010,420,1.3): angler(c,1)
    with at(c,1010,95,1.0): diver(c,1)
    text(c,'HOW DEEP',60,230,140,'#ffffff','Anton','l'); text(c,'DOES IT GO?',60,380,126,'#ffe27a','Anton','l'); text(c,'10,935 m',64,630,130,'#8fd6ff','Anton','l')
s=render(th,1280,720,0); s.write_to_png('sun_ocean_thumb.png')
