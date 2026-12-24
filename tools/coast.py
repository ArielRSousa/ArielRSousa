"""Small, deterministic pixel scenes. Coordinates are in four-pixel units."""
from collections import defaultdict
from math import sin, pi, sqrt
from random import Random


def box(x, y, w, h, color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>'


def group(content, cls='', delay=0):
    return f'<g class="{cls}" style="animation-delay:{delay}s">{content}</g>'


def gradient(name, colors, horizontal=False):
    stops = ''.join(f'<stop offset="{offset}%" stop-color="{color}"/>' for offset, color in colors)
    return f'<linearGradient id="{name}" x2="{int(horizontal)}" y2="{int(not horizontal)}">{stops}</linearGradient>'


class Pixels:
    """Pack runs of pixels of the same color into a single SVG path."""
    def __init__(self):
        self.rows = defaultdict(dict)

    def rect(self, x, y, w, h, color):
        for row in range(y, y+h):
            for col in range(x, x+w):
                self.rows[row][col] = color

    def line(self, x, y, xx, yy, color, width=1):
        n = max(abs(xx-x), abs(yy-y), 1)
        for i in range(n+1):
            self.rect(round(x+(xx-x)*i/n), round(y+(yy-y)*i/n), width, width, color)

    def disc(self, x, y, radius, color):
        for dy in range(-radius, radius+1):
            dx = round(sqrt(radius**2-dy**2))
            self.rect(x-dx, y+dy, 2*dx+1, 1, color)

    def svg(self):
        paths = defaultdict(list)
        for y, row in self.rows.items():
            for x in sorted(row):
                c = row[x]
                if row.get(x-1) == c:
                    continue
                end = x+1
                while row.get(end) == c:
                    end += 1
                paths[c].append(f'M{x} {y}h{end-x}v1H{x}z')
        return ''.join(f'<path fill="{c}" d="{"".join(runs)}"/>' for c, runs in paths.items())


def stars(seed, x, y, w, h, count):
    rng = Random(seed)
    layers = [Pixels() for _ in range(4)]
    for i in range(count):
        a, b = rng.randrange(x,x+w), rng.randrange(y,y+h)
        p = layers[i % 4]
        if i % 14 == 0:
            p.rect(a-1,b,3,1,'#a4cce1')
            p.rect(a,b-2,1,5,'#a4cce1')
            p.rect(a,b,1,1,'#fffcdc')
        else:
            p.rect(a,b,1,1,rng.choice(['#56879c','#4d6e8b','#eefbf3']))
    return ''.join(group(p.svg(),'spark',-i*1.1) for i,p in enumerate(layers))


def sea(y, depth, center, start, seed):
    rng = Random(seed)
    layers = [Pixels() for _ in range(5)]
    for i in range(depth):
        for _ in range(9):
            x = rng.randrange(start,220)
            layers[i%5].rect(x,y+i,rng.randint(1,10),1,rng.choice(['#146677','#16415b','#218791','#143653']))
        spread = 17-i//4
        for _ in range(4):
            x = center+rng.randint(-spread,spread)
            color = rng.choice(['#fce8a7','#ffbe87','#fff6b8'] if i<7 else ['#ffae87','#ffcf94','#62d5bd'])
            layers[i%5].rect(x,y+i,rng.randint(1, max(2,spread//2)),1,color)
    return ''.join(group(p.svg(),'tide',-i*1.3) for i,p in enumerate(layers))


def palm(p, x, base, height, lean, size):
    shade, edge = '#081527', '#10283a'
    for i in range(height):
        dx = round(lean*(i/height)**1.6)
        p.rect(x+dx,base-i,2+(height-i)//18,1,shade)
    x, y = x+lean, base-height
    for direction, length, lift, drop in [(-1,33,7,6),(-1,24,2,18),(-1,20,13,-8),
                                           (1,27,8,6),(1,17,3,17),(1,19,14,-6),(-1,10,2,19)]:
        last = (x, y)
        for i in range(length):
            t = i/length
            a = x+round(direction*i*size)
            b = y+round(size*(drop*t-lift*4*t*(1-t)))
            p.line(*last,a,b,shade,2)
            last = a,b
            n = round(size*(1+5*sin(pi*t)))
            if i%5 == 0:
                n //= 2
            p.line(a,b,a+round(direction*size*2),b+n,shade)
            if i%4:
                p.rect(a,b,1,1,edge)


def skyline():
    rng = Random(38)
    p = Pixels()
    for layer, color in enumerate(('#21536a','#102b45')):
        x = 69
        while x<222:
            w = rng.randint(3,9)
            h = rng.randint(4,23) if x<132 or x>179 else rng.randint(1,4)
            if layer:
                h = int(h*.67)
            y = 69-h
            p.rect(x,y,w,h,color)
            p.rect(x+1,y-1,w-2,1,color)
            if h>14:
                p.rect(x+1,y-4,1,4,color)
                p.rect(x+1,y-5,1,1,'#f59582')
            for j in range(y+1,68,2):
                for k in range(x+1,x+w-1,2):
                    if rng.random()<.43:
                        p.rect(k,j,1,1,rng.choice(['#ffcb94','#64dbc2','#438d98']))
            x += w+rng.randint(0,2)
    p.rect(65,68,160,2,'#0e253e')
    for x in range(75,221,3):
        p.rect(x,68,1,1,rng.choice(['#fdd693','#d58481','#75cdca']))
    return p.svg()


def jangada():
    p = Pixels()
    p.line(168,61,164,82,'#132338')
    for i in range(17):
        width = round((i/16)**1.4*13)
        x = 168-i//5
        p.rect(x-width,63+i,width,1,'#ffeabd')
        p.rect(x,63+i,1,1,'#e88f73')
    p.line(168,63,174,80,'#25324a')
    p.rect(152,81,22,1,'#ffad78')
    p.rect(153,82,20,1,'#0b1831')
    p.rect(155,83,15,1,'#0b1831')
    p.rect(168,61,3,1,'#ff7764')
    return group(p.svg(), 'float')


def coast():
    defs = gradient('sky', [(0,'#0c142c'),(34,'#233964'),(66,'#247a8b'),(85,'#f7a080'),(100,'#ffe9a9')])
    defs += gradient('ocean', [(0,'#309aa0'),(100,'#071429')])
    defs += '''<radialGradient id="halo"><stop stop-color="#ffd78e" stop-opacity=".64"/>
    <stop offset="1" stop-color="#ffc699" stop-opacity="0"/></radialGradient>
    <linearGradient id="dusk"><stop stop-color="#081322"/><stop offset=".45" stop-color="#081322" stop-opacity=".97"/>
    <stop offset=".65" stop-color="#081322" stop-opacity="0"/></linearGradient>'''
    sky = box(0,0,220,70,'url(#sky)') + stars(57,82,2,137,38,76)
    sky += '<circle cx="154" cy="43" r="41" fill="url(#halo)"/>'
    moon = Pixels()
    moon.disc(154,43,15,'#fff4c6')
    for y,x,w in [(42,123,21),(44,136,15),(50,159,21),(51,163,26),(53,132,16)]:
        moon.rect(x,y,w,1,'#ffcd99')
    sky += moon.svg()
    sky += group('<path d="M109 24l11 -6" stroke="#beffe2" stroke-width=".5"/>'+box(120,17,1,1,'white'),'meteor')
    sky += skyline()+box(0,70,220,30,'url(#ocean)')+sea(70,30,153,80,131)+jangada()
    p = Pixels()
    palm(p,206,98,72,-12,1)
    palm(p,217,98,54,-6,.76)
    for i in range(41):
        p.rect(180+i,100-i//3,1,15,'#081527')
    return sky+p.svg()+box(0,0,220,100,'url(#dusk)'), defs


def lighthouse():
    """Dusk at the breakwater. The beam is behind the lantern and balcony."""
    defs = gradient('sunset', [(0,'#291d43'),(48,'#a14459'),(93,'#ffae6f'),(100,'#ffdf88')])
    defs += gradient('bay', [(0,'#93476a'),(100,'#291e45')])
    defs += '''<linearGradient id="beam"><stop stop-color="#ffed99" stop-opacity="0"/>
    <stop offset="1" stop-color="#ffed99" stop-opacity=".65"/></linearGradient>'''
    art = box(0,0,220,44,'url(#sunset)') + stars(12,125,2,94,22,23)
    p = Pixels()
    p.disc(155,39,10,'#ffe4a5')
    p.rect(134,36,18,1,'#ffb779')
    p.rect(161,38,13,1,'#ffbb78')
    art += p.svg() + box(0,44,220,18,'url(#bay)') + sea(44,18,155,124,10)
    art += '<path class="beam" d="M185 18L124 10V26Z" fill="url(#beam)"/>'
    p = Pixels()
    dark, trim, cream = '#191831', '#e16c51', '#ffddac'
    for i in range(32):
        half = 4+i//9
        p.rect(185-half,21+i,half*2,1,cream if i//6%2==0 else trim)
        p.rect(185+half-3,21+i,3,1,'#b86b66' if i//6%2==0 else '#833d53')
    for y in [25,37,48]:
        p.rect(183,y,2,3,dark)
    p.rect(181,14,8,7,dark)
    p.rect(182,15,6,5,'#fff6ae')
    p.rect(185,15,1,5,'#ff995b')
    p.rect(178,20,14,2,dark)
    for i in range(5):
        p.rect(184-i,9+i,2+i*2,1,dark)
    p.rect(184,6,1,4,dark)
    rng = Random(4)
    for x in range(149,220):
        top = max(49,63-(x-149)//2)+rng.randrange(4)
        p.rect(x,top,1,16,dark)
    palm(p,208,54,27,-4,.45)
    return art + p.svg(), defs


def workstation():
    art = stars(3,127,1,93,47,30)
    p = Pixels()
    p.rect(121,50,100,2,'#b099ff')
    p.rect(121,52,100,10,'#382f63')
    p.rect(164,47,35,2,'#100f29')
    p.rect(158,12,39,35,'#0e1029')
    p.rect(159,11,36,35,'#b39adc')
    p.rect(159,13,31,33,'#e6d8ff')
    p.rect(190,13,6,33,'#7261ab')
    for y in range(18,30,2):
        p.rect(191,y,4,1,'#413879')
    p.rect(161,15,27,23,'#977fbd')
    p.rect(162,16,25,21,'#171936')
    p.rect(163,17,23,19,'#103045')
    p.rect(174,41,13,2,'#392e59')
    p.rect(162,41,3,2,'#5e4493')
    p.rect(159,46,35,4,'#7668a6')
    p.rect(155,49,31,3,'#c2ace4')
    for x in range(156,186,3):
        p.rect(x,49,2,1,'#fff7e3')
    for x in (168,180):
        p.rect(x,22,2,5,'#83ffcc')
    p.rect(172,30,6,1,'#83ffcc')
    p.rect(171,29,1,1,'#83ffcc')
    p.rect(178,29,1,1,'#83ffcc')
    p.rect(141,39,8,11,'#f29e8a')
    p.rect(149,41,3,6,'#f29e8a')
    p.rect(149,42,2,4,'#342356')
    p.rect(141,39,8,1,'#fcd9ae')
    for i in range(2):
        p.rect(204+i,40+5*i,10-2*i,5,'#ffae93')
    for x,y in [(204,30),(209,24),(215,31)]:
        p.line(208,38,x,y,'#3aab94',3)
        p.line(208,38,x,y,'#8decc5')
    steam = box(143,34,1,3,'#e3c3ff')+box(144,32,1,2,'#e3c3ff')+box(147,34,1,2,'#e3c3ff')
    blink = box(167,21,17,4,'#103045')
    return art + p.svg()+group(steam,'float')+group(blink,'eyes')
