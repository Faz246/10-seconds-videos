from sun_tornado import *
def th(c,t):
    with at(c,-130,-20,.80): 
        c.set_source_surface(bg('dusk','storm',13),0,0); c.paint(); s_multi(c,2.2,5); c.set_source_surface(cover('dusk','storm'),GX-750,145); c.paint()
    g=cairo.LinearGradient(0,0,760,0); g.add_color_stop_rgba(0,.05,.03,.08,.85); g.add_color_stop_rgba(1,.05,.03,.08,0); c.set_source(g); c.rectangle(0,0,1280,720); c.fill()
    text(c,'12 TYPES OF',50,190,120,'#ffffff','Anton','l',sh=6); text(c,'TORNADO',50,370,176,'#ffd84d','Anton','l',sh=6)
    rrect(c,50,470,560,110,20,'#c4472b'); text(c,'3 are look-alikes',330,545,60,'#ffffff')
s=render(th,1280,720,0); s.write_to_png('sun_tornado_thumb.png')
