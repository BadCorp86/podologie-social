"""Cartoon-Look Reels 6-8: Maskottchen 'Zehi', gezeichnete Szenen, Piper-Stimme, HyperFrames-Projekt."""
import os, sys, shutil, subprocess

MODEL = "/home/claude/tts/vits-piper-de_DE-thorsten-high/de_DE-thorsten-high.onnx"
OUT = "/home/claude/om/cartoon"
KENN = "Markennennung · Mit KI erstellt (Stimme und Grafik) · Allgemeine Information, keine Diagnose"
INK = "#17302E"; LN = "#4A2F22"; SKIN = "#F7C9A4"; CHEEK = "#F29B8C"
BLUE = "#2E6FA3"; TEAL = "#2E8C7E"; AMB = "#F4B942"; RED = "#D8503F"; WHITE = "#FFFFFF"

# ---------------------------------------------------------------- Figur
def zehi(i, x, y, s, mood="smile", nail="#FFEFE3", extra=""):
    if mood == "ouch":
        eyes = (f'<path d="M-64,-50 L-30,-30 L-64,-10" fill="none" stroke="{LN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M64,-50 L30,-30 L64,-10" fill="none" stroke="{LN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
        mouth = f'<ellipse cx="0" cy="52" rx="24" ry="30" fill="#7A2E2E" stroke="{LN}" stroke-width="6"/>'
    elif mood == "happy":
        eyes = (f'<path d="M-64,-22 Q-42,-58 -20,-22" fill="none" stroke="{LN}" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M64,-22 Q42,-58 20,-22" fill="none" stroke="{LN}" stroke-width="9" stroke-linecap="round"/>')
        mouth = (f'<path d="M-42,20 Q0,86 42,20 Z" fill="#7A2E2E" stroke="{LN}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-20,52 Q0,40 20,52 Q0,70 -20,52 Z" fill="#E7777A"/>')
    else:
        brow = ""
        if mood == "worry":
            brow = (f'<path d="M-66,-50 L-22,-68" stroke="{LN}" stroke-width="7" stroke-linecap="round"/>'
                    f'<path d="M66,-50 L22,-68" stroke="{LN}" stroke-width="7" stroke-linecap="round"/>')
        eyes = (f'<ellipse cx="-40" cy="-28" rx="21" ry="25" fill="#fff" stroke="{LN}" stroke-width="6"/>'
                f'<ellipse cx="40" cy="-28" rx="21" ry="25" fill="#fff" stroke="{LN}" stroke-width="6"/>'
                f'<circle cx="-35" cy="-24" r="10" fill="{LN}"/><circle cx="45" cy="-24" r="10" fill="{LN}"/>'
                f'<circle cx="-31" cy="-29" r="3.5" fill="#fff"/><circle cx="49" cy="-29" r="3.5" fill="#fff"/>' + brow)
        if mood == "worry":
            mouth = f'<path d="M-30,52 Q0,24 30,52" fill="none" stroke="{LN}" stroke-width="7" stroke-linecap="round"/>'
        elif mood == "flat":
            mouth = f'<path d="M-26,44 L26,44" fill="none" stroke="{LN}" stroke-width="7" stroke-linecap="round"/>'
        else:
            mouth = f'<path d="M-34,28 Q0,66 34,28" fill="none" stroke="{LN}" stroke-width="7" stroke-linecap="round"/>'
    def arm(sign):
        d = f"M0,0 Q{sign*50},10 {sign*72},58"
        return (f'<g transform="translate({sign*110},52)"><g id="{i}-a{"L" if sign<0 else "R"}" class="tb">'
                f'<circle r="105" fill="none"/>'
                f'<path d="{d}" fill="none" stroke="{LN}" stroke-width="18" stroke-linecap="round"/>'
                f'<path d="{d}" fill="none" stroke="{SKIN}" stroke-width="7" stroke-linecap="round"/>'
                f'<circle cx="{sign*74}" cy="60" r="20" fill="{SKIN}" stroke="{LN}" stroke-width="6"/></g></g>')
    body = ("M-112,150 L-112,-50 C-112,-150 -62,-196 0,-196 C62,-196 112,-150 112,-50 L112,150 Q0,182 -112,150 Z")
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{i}" class="tb">'
            f'<ellipse cx="-52" cy="170" rx="56" ry="26" fill="{BLUE}" stroke="{LN}" stroke-width="7"/>'
            f'<ellipse cx="52" cy="170" rx="56" ry="26" fill="{BLUE}" stroke="{LN}" stroke-width="7"/>'
            + arm(-1) + arm(1) +
            f'<path d="{body}" fill="{SKIN}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M70,-120 Q96,-90 98,-40" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".55"/>'
            f'<rect id="{i}-nail" class="tb" x="-64" y="-170" width="128" height="80" rx="38" fill="{nail}" stroke="{LN}" stroke-width="7"/>'
            + extra +
            f'<circle cx="-76" cy="22" r="17" fill="{CHEEK}" opacity=".75"/><circle cx="76" cy="22" r="17" fill="{CHEEK}" opacity=".75"/>'
            f'<g id="{i}-eyes" class="tb">{eyes}</g>{mouth}</g></g>')

def bubble(i, x, y, w, h, text, fs=64, tail="left"):
    tx = x + (60 if tail == "left" else w - 60)
    tl_ = f"M{tx-30},{y+h-4} L{tx+(-30 if tail=='left' else 30)},{y+h+52} L{tx+30},{y+h-4} Z"
    return (f'<g id="{i}" class="tb"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h//2}" fill="#fff" stroke="{LN}" stroke-width="7"/>'
            f'<path d="{tl_}" fill="#fff" stroke="{LN}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="{tx-34}" y="{y+h-12}" width="68" height="14" fill="#fff"/>'
            f'<text x="{x+w/2}" y="{y+h/2+fs*0.34}" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="{fs}" fill="{INK}">{text}</text></g>')

def star(i, x, y, r, col=AMB):
    pts = []
    import math
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = -math.pi/2 + k*math.pi/5
        pts.append(f"{x+rr*math.cos(a):.1f},{y+rr*math.sin(a):.1f}")
    return f'<polygon id="{i}" class="tb" points="{" ".join(pts)}" fill="{col}" stroke="{LN}" stroke-width="5" stroke-linejoin="round"/>'

def check(i, x, y, col=TEAL):
    return (f'<g id="{i}" class="tb"><circle cx="{x}" cy="{y}" r="34" fill="{col}" stroke="{LN}" stroke-width="6"/>'
            f'<path d="M{x-16},{y} L{x-4},{y+13} L{x+18},{y-14}" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>')

# ---------------------------------------------------------------- Szenen
# jede Szene: (svg-Inhalt 960x860, [GSAP-Zeilen]); p = Prefix, a = Start, d = Dauer
def bob(p, a, d, el=None):
    el = el or f"{p}z"
    return [f'tl.to("#{el}", {{y:-14, duration:1.0, yoyo:true, repeat:{max(1,int(d))}, ease:"sine.inOut"}}, {a+0.8:.3f});',
            f'tl.to("#{el}-eyes", {{scaleY:0.08, duration:0.07, yoyo:true, repeat:1}}, {a+2.1:.3f});',
            f'tl.to("#{el}-eyes", {{scaleY:0.08, duration:0.07, yoyo:true, repeat:1}}, {a+4.6:.3f});']

def pop(el, t, dur=0.5, **kw):
    extra = "".join(f", {k}:{v}" for k, v in kw.items())
    return f'tl.from("#{el}", {{scale:0, opacity:0, duration:{dur}, ease:"back.out(2)"{extra}}}, {t:.3f});'

def S_r6_0(p, a, d):
    svg = (zehi(f"{p}z", 440, 500, 1.3, "ouch", nail="#F59A8E") +
           bubble(f"{p}b", 580, 40, 340, 130, "Autsch!", 78, "left") +
           star(f"{p}s1", 140, 200, 40, RED) + star(f"{p}s2", 820, 330, 30, AMB) + star(f"{p}s3", 130, 420, 26, AMB))
    js = [pop(f"{p}b", a+0.7), pop(f"{p}s1", a+0.9, 0.4), pop(f"{p}s2", a+1.0, 0.4), pop(f"{p}s3", a+1.1, 0.4),
          f'tl.to("#{p}z", {{x:-12, duration:0.07, yoyo:true, repeat:9, ease:"sine.inOut"}}, {a+0.8:.3f});',
          f'tl.to("#{p}z-nail", {{scale:1.12, duration:0.35, yoyo:true, repeat:{max(2,int(d*2))}, ease:"sine.inOut"}}, {a+1.0:.3f});']
    return svg, js

def S_r6_1(p, a, d):
    brace = (f'<g id="{p}br"><path d="M-84,-100 Q0,-188 84,-100" fill="none" stroke="{LN}" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M-84,-100 Q0,-188 84,-100" fill="none" stroke="#B9C7D4" stroke-width="9" stroke-linecap="round"/>'
             f'<circle cx="-84" cy="-100" r="14" fill="#B9C7D4" stroke="{LN}" stroke-width="6"/><circle cx="84" cy="-100" r="14" fill="#B9C7D4" stroke="{LN}" stroke-width="6"/></g>')
    arrow = lambda i, x: (f'<g id="{i}" class="tb"><path d="M{x},330 L{x},190 M{x-34},228 L{x},184 L{x+34},228" fill="none" stroke="{TEAL}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g>')
    svg = (zehi(f"{p}z", 480, 510, 1.3, "smile", extra=brace) + arrow(f"{p}ar1", 150) + arrow(f"{p}ar2", 810))
    js = [f'tl.from("#{p}br", {{y:-260, opacity:0, duration:0.7, ease:"bounce.out"}}, {a+0.6:.3f});',
          pop(f"{p}ar1", a+1.6, 0.4), pop(f"{p}ar2", a+1.7, 0.4),
          f'tl.to("#{p}ar1", {{y:-24, duration:0.6, yoyo:true, repeat:{max(1,int(d/0.6))}, ease:"sine.inOut"}}, {a+2.0:.3f});',
          f'tl.to("#{p}ar2", {{y:-24, duration:0.6, yoyo:true, repeat:{max(1,int(d/0.6))}, ease:"sine.inOut"}}, {a+2.1:.3f});',
          f'tl.to("#{p}z-nail", {{y:-10, duration:1.2, ease:"sine.inOut"}}, {a+2.2:.3f});'] + bob(p, a, d)
    return svg, js

def S_r6_2(p, a, d):
    lamp = (f'<g id="{p}lamp"><rect x="380" y="40" width="200" height="86" rx="30" fill="{BLUE}" stroke="{LN}" stroke-width="7"/>'
            f'<rect x="402" y="56" width="90" height="16" rx="8" fill="#fff" opacity=".6"/>'
            f'<rect x="420" y="124" width="120" height="26" rx="10" fill="#8EC5F0" stroke="{LN}" stroke-width="6"/></g>')
    beam = f'<polygon id="{p}beam" points="430,152 530,152 640,330 320,330" fill="#2F9BFF" opacity=".7"/>'
    drop = f'<path id="{p}drop" class="tb" d="M480,170 C440,225 440,260 480,260 C520,260 520,225 480,170 Z" fill="#BDEBFF" stroke="{LN}" stroke-width="6"/>'
    svg = (zehi(f"{p}z", 480, 560, 1.25, "smile") + beam + lamp + drop +
           star(f"{p}s1", 270, 270, 34, "#9ED8FF") + star(f"{p}s2", 700, 290, 30, "#9ED8FF") + star(f"{p}s3", 600, 200, 22, "#fff"))
    js = [f'tl.from("#{p}lamp", {{y:-120, opacity:0, duration:0.6, ease:"power3.out"}}, {a+0.4:.3f});',
          f'tl.from("#{p}drop", {{y:-80, opacity:0, duration:0.4}}, {a+0.9:.3f});',
          f'tl.to("#{p}drop", {{y:105, duration:0.55, ease:"power2.in"}}, {a+1.4:.3f});',
          f'tl.to("#{p}drop", {{opacity:0, scale:1.6, duration:0.25}}, {a+1.95:.3f});',
          f'tl.from("#{p}beam", {{opacity:0, duration:0.4}}, {a+2.3:.3f});',
          f'tl.to("#{p}beam", {{opacity:0.3, duration:0.25, yoyo:true, repeat:{max(3,int(d*2))}}}, {a+2.8:.3f});',
          pop(f"{p}s1", a+3.2, 0.4), pop(f"{p}s2", a+3.4, 0.4), pop(f"{p}s3", a+3.6, 0.4)] + bob(p, a, d)
    return svg, js

def S_r6_3(p, a, d):
    def badge(i, x, y, inner):
        return f'<g id="{i}" class="tb"><circle cx="{x}" cy="{y}" r="104" fill="#fff" stroke="{LN}" stroke-width="8"/>{inner}</g>'
    child = (f'<circle cx="190" cy="170" r="62" fill="{SKIN}" stroke="{LN}" stroke-width="6"/>'
             f'<path d="M130,150 Q150,92 200,100 Q240,96 252,150 Q220,126 190,134 Q160,126 130,150 Z" fill="#7A4B2A" stroke="{LN}" stroke-width="6" stroke-linejoin="round"/>'
             f'<circle cx="170" cy="176" r="7" fill="{LN}"/><circle cx="212" cy="176" r="7" fill="{LN}"/>'
             f'<path d="M168,198 Q190,216 214,198" fill="none" stroke="{LN}" stroke-width="6" stroke-linecap="round"/>')
    shoe = (f'<path d="M410,198 L410,146 Q444,154 478,176 L536,182 Q558,188 558,206 L410,206 Z" fill="{RED}" stroke="{LN}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M406,208 L562,208" stroke="{LN}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M446,170 L458,192 M472,178 L482,198" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    heart = (f'<path d="M770,236 C700,190 700,130 748,124 C770,122 770,146 770,150 C770,146 770,122 792,124 C840,130 840,190 770,236 Z" fill="{RED}" stroke="{LN}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M742,150 Q750,134 764,136" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>')
    svg = (badge(f"{p}b1", 190, 170, child) + badge(f"{p}b2", 480, 170, shoe) + badge(f"{p}b3", 770, 170, heart) +
           zehi(f"{p}z", 480, 610, 1.05, "happy"))
    js = [pop(f"{p}b1", a+0.5), pop(f"{p}b2", a+1.3), pop(f"{p}b3", a+2.1),
          f'tl.to("#{p}z-aL", {{rotation:35, duration:0.4, yoyo:true, repeat:5, ease:"sine.inOut"}}, {a+2.8:.3f});',
          f'tl.to("#{p}z-aR", {{rotation:-35, duration:0.4, yoyo:true, repeat:5, ease:"sine.inOut"}}, {a+2.8:.3f});'] + bob(p, a, d)
    return svg, js

def S_r7_0(p, a, d):
    zz = lambda i, x, y: (f'<path id="{i}" d="M{x},{y} l24,-26 l24,26 l24,-26 l24,26" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    svg = (zehi(f"{p}z", 480, 500, 1.3, "worry") + zz(f"{p}q1", 40, 300) + zz(f"{p}q2", 770, 250) + zz(f"{p}q3", 760, 440) +
           bubble(f"{p}b", 40, 60, 300, 130, "Juck!", 76, "right"))
    js = [pop(f"{p}b", a+0.6)]
    for k in range(3):
        js.append(f'tl.from("#{p}q{k+1}", {{opacity:0, duration:0.15}}, {a+0.9+0.25*k:.3f});')
        js.append(f'tl.to("#{p}q{k+1}", {{x:10, duration:0.12, yoyo:true, repeat:{max(5,int(d*5))}}}, {a+1.0+0.2*k:.3f});')
    js.append(f'tl.to("#{p}z-aR", {{rotation:-70, duration:0.18, yoyo:true, repeat:{max(6,int(d*3))}, ease:"sine.inOut"}}, {a+1.0:.3f});')
    js += bob(p, a, d)
    return svg, js

def S_r7_1(p, a, d):
    import random
    random.seed(4)
    bricks = []; n = 0
    for row in range(4):
        off = 0 if row % 2 == 0 else 70
        for col in range(-1, 7):
            x = col*140 + off - 0; y = 560 + row*66
            col_ = ["#D9825B", "#C96F4A", "#E39A74"][(row+col) % 3]
            bricks.append(f'<rect id="{p}br{n}" x="{x}" y="{y}" width="132" height="58" rx="8" fill="{col_}" stroke="{LN}" stroke-width="6"/>'); n += 1
    def germ(i, x, y):
        sp = "".join(f'<circle cx="{x+46*__import__("math").cos(k*0.785):.0f}" cy="{y+46*__import__("math").sin(k*0.785):.0f}" r="12" fill="#7BB450" stroke="{LN}" stroke-width="5"/>' for k in range(8))
        return (f'<g id="{i}" class="tb">{sp}<circle cx="{x}" cy="{y}" r="40" fill="#8CC95E" stroke="{LN}" stroke-width="6"/>'
                f'<path d="M{x-22},{y-14} L{x-6},{y-6} M{x+22},{y-14} L{x+6},{y-6}" stroke="{LN}" stroke-width="6" stroke-linecap="round"/>'
                f'<circle cx="{x-14}" cy="{y}" r="6" fill="{LN}"/><circle cx="{x+14}" cy="{y}" r="6" fill="{LN}"/>'
                f'<path d="M{x-14},{y+20} Q{x},{y+10} {x+14},{y+20}" fill="none" stroke="{LN}" stroke-width="5" stroke-linecap="round"/></g>')
    svg = (zehi(f"{p}z", 480, 400, 1.2, "smile") + "".join(bricks) + germ(f"{p}g1", 90, 200) + germ(f"{p}g2", 870, 260))
    js = []
    for k in range(n):
        js.append(f'tl.from("#{p}br{k}", {{y:90, opacity:0, duration:0.35, ease:"power2.out"}}, {a+0.4+k*0.05:.3f});')
    js += [f'tl.from("#{p}g1", {{x:-200, opacity:0, duration:0.4}}, {a+2.4:.3f});',
           f'tl.to("#{p}g1", {{x:150, y:300, duration:0.7, ease:"power1.in"}}, {a+2.8:.3f});',
           f'tl.to("#{p}g1", {{x:-120, y:60, rotation:300, opacity:0, duration:0.7, ease:"power2.out"}}, {a+3.5:.3f});',
           f'tl.from("#{p}g2", {{x:200, opacity:0, duration:0.4}}, {a+3.0:.3f});',
           f'tl.to("#{p}g2", {{x:-140, y:230, duration:0.7, ease:"power1.in"}}, {a+3.4:.3f});',
           f'tl.to("#{p}g2", {{x:150, y:30, rotation:-300, opacity:0, duration:0.7, ease:"power2.out"}}, {a+4.1:.3f});'] + bob(p, a, d)
    return svg, js

def S_r7_2(p, a, d):
    lens = (f'<g id="{p}lens"><line x1="720" y1="540" x2="820" y2="690" stroke="{LN}" stroke-width="30" stroke-linecap="round"/>'
            f'<line x1="720" y1="540" x2="820" y2="690" stroke="{AMB}" stroke-width="14" stroke-linecap="round"/>'
            f'<circle cx="640" cy="430" r="130" fill="#BDEBFF" fill-opacity=".35" stroke="{LN}" stroke-width="22"/>'
            f'<circle cx="640" cy="430" r="130" fill="none" stroke="{TEAL}" stroke-width="10"/>'
            f'<path d="M560,370 Q590,330 640,324" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity=".8"/></g>')
    clip = (f'<g id="{p}clip" class="tb"><rect x="60" y="440" width="270" height="360" rx="26" fill="#fff" stroke="{LN}" stroke-width="8"/>'
            f'<rect x="150" y="420" width="90" height="46" rx="14" fill="{AMB}" stroke="{LN}" stroke-width="7"/>'
            + "".join(f'<path d="M100,{540+k*84} l16,18 l32,-34" fill="none" stroke="{TEAL}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" id="{p}ck{k}"/><path d="M180,{545+k*84} h110" stroke="#B9C7D4" stroke-width="12" stroke-linecap="round"/>' for k in range(3)) +
            '</g>')
    svg = zehi(f"{p}z", 480, 410, 1.1, "smile") + clip + lens + star(f"{p}s1", 470, 120, 30, "#fff")
    js = [f'tl.from("#{p}clip", {{x:-200, opacity:0, duration:0.6, ease:"power3.out"}}, {a+0.4:.3f});',
          f'tl.from("#{p}lens", {{x:260, y:-120, opacity:0, duration:0.7, ease:"power3.out"}}, {a+1.0:.3f});',
          f'tl.to("#{p}lens", {{x:-150, y:-120, duration:1.2, ease:"sine.inOut"}}, {a+2.4:.3f});',
          f'tl.to("#{p}lens", {{x:-110, y:-130, duration:0.9, yoyo:true, repeat:{max(1,int(d/1.4))}, ease:"sine.inOut"}}, {a+3.8:.3f});']
    for k in range(3):
        js.append(f'tl.from("#{p}ck{k}", {{opacity:0, scale:0, transformOrigin:"50% 50%", duration:0.3}}, {a+3.0+k*0.9:.3f});')
    js += bob(p, a, d)
    return svg, js

def S_r7_3(p, a, d):
    bottle = (f'<g id="{p}bt"><rect x="70" y="360" width="190" height="340" rx="46" fill="#fff" stroke="{LN}" stroke-width="8"/>'
              f'<rect x="70" y="480" width="190" height="110" fill="{TEAL}" stroke="{LN}" stroke-width="8"/>'
              f'<rect x="130" y="320" width="70" height="46" rx="12" fill="#B9C7D4" stroke="{LN}" stroke-width="8"/>'
              f'<path d="M150,324 L150,280 L250,280 L250,300" fill="none" stroke="{LN}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="M150,324 L150,280 L250,280 L250,300" fill="none" stroke="#B9C7D4" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>')
    cl = lambda i, x, y, r: f'<circle id="{i}" class="tb" cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{LN}" stroke-width="6"/>'
    foam = "".join(cl(f"{p}f{k}", x, y, r) for k, (x, y, r) in enumerate([(300,330,40),(350,280,48),(410,320,42),(450,230,50),(520,210,56),(590,235,48),(540,150,44),(470,150,40)]))
    bub = "".join(cl(f"{p}u{k}", x, y, r) for k, (x, y, r) in enumerate([(760,520,22),(820,430,16),(720,360,18),(840,300,26),(760,220,14)]))
    svg = (zehi(f"{p}z", 560, 510, 1.15, "happy") + bottle + foam + bub)
    js = [f'tl.from("#{p}bt", {{x:-200, opacity:0, duration:0.6, ease:"power3.out"}}, {a+0.4:.3f});',
          f'tl.to("#{p}bt", {{y:14, duration:0.18, yoyo:true, repeat:3}}, {a+1.2:.3f});']
    for k in range(8):
        js.append(pop(f"{p}f{k}", a+1.3+k*0.18, 0.4))
    for k in range(5):
        js.append(f'tl.from("#{p}u{k}", {{opacity:0, scale:0, duration:0.3}}, {a+2.6+k*0.25:.3f});')
        js.append(f'tl.to("#{p}u{k}", {{y:-60, duration:1.8, ease:"sine.inOut"}}, {a+2.6+k*0.25:.3f});')
    js += bob(p, a, d)
    return svg, js

def S_r8_0(p, a, d):
    feather = (f'<g id="{p}ft"><path d="M30,0 Q-30,-60 -110,-70 Q-60,-20 -90,50 Q-20,40 30,0 Z" fill="#fff" stroke="{LN}" stroke-width="7" stroke-linejoin="round"/>'
               f'<path d="M30,0 L-80,-50" stroke="{LN}" stroke-width="6" stroke-linecap="round"/><path d="M30,0 L56,22" stroke="{LN}" stroke-width="9" stroke-linecap="round"/></g>')
    svg = (zehi(f"{p}z", 480, 480, 1.3, "flat") +
           bubble(f"{p}b", 590, 60, 250, 120, "…", 90, "left") +
           f'<g transform="translate(300,740)">{feather}</g>')
    js = [pop(f"{p}b", a+1.0),
          f'tl.from("#{p}ft", {{x:-160, opacity:0, duration:0.5}}, {a+0.6:.3f});',
          f'tl.to("#{p}ft", {{x:150, y:-26, duration:0.8, yoyo:true, repeat:{max(3,int(d/0.8))}, ease:"sine.inOut"}}, {a+1.2:.3f});'] + bob(p, a, d)
    return svg, js

def S_r8_1(p, a, d):
    rows = [("Risse", f'<path d="M0,0 l16,-18 l16,18 l16,-18" fill="none" stroke="{RED}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'),
            ("Blasen", f'<ellipse cx="22" cy="-6" rx="30" ry="22" fill="#FDE9D6" stroke="{LN}" stroke-width="6"/><path d="M8,-14 Q14,-22 24,-20" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'),
            ("Rote Stelle", f'<circle cx="22" cy="-4" r="24" fill="{RED}" stroke="{LN}" stroke-width="6"/>')]
    card = f'<rect id="{p}card" class="tb" x="70" y="40" width="820" height="520" rx="40" fill="#fff" stroke="{LN}" stroke-width="8"/>'
    txt = ""
    for k, (label, ico) in enumerate(rows):
        y = 150 + k*150
        txt += (f'<g id="{p}r{k}" class="tb"><g transform="translate(150,{y})">{ico}</g>'
                f'<text x="290" y="{y+18}" font-family="Kalam" font-weight="700" font-size="74" fill="{INK}">{label}</text></g>' + check(f"{p}c{k}", 790, y-4))
    lens = (f'<g id="{p}lens" class="tb"><line x1="150" y1="40" x2="215" y2="120" stroke="{LN}" stroke-width="26" stroke-linecap="round"/>'
            f'<line x1="150" y1="40" x2="215" y2="120" stroke="{AMB}" stroke-width="11" stroke-linecap="round"/>'
            f'<circle cx="100" cy="-20" r="78" fill="#BDEBFF" fill-opacity=".4" stroke="{LN}" stroke-width="16"/></g>')
    svg = card + txt + zehi(f"{p}z", 300, 730, 0.62, "smile") + f'<g transform="translate(400,700)">{lens}</g>'
    js = [f'tl.from("#{p}card", {{y:80, opacity:0, duration:0.5}}, {a+0.3:.3f});']
    for k in range(3):
        js.append(f'tl.from("#{p}r{k}", {{x:-60, opacity:0, duration:0.4}}, {a+0.9+k*1.4:.3f});')
        js.append(pop(f"{p}c{k}", a+1.5+k*1.4, 0.4))
    js.append(f'tl.to("#{p}lens", {{x:25, rotation:12, duration:0.6, yoyo:true, repeat:{max(3,int(d/0.6))}, ease:"sine.inOut"}}, {a+1.0:.3f});')
    js += bob(p, a, d)
    return svg, js

def S_r8_2(p, a, d):
    tube = (f'<g id="{p}tb"><path d="M60,520 L60,440 Q60,420 80,420 L240,420 Q260,420 260,440 L260,520 Q160,550 60,520 Z" fill="{TEAL}" stroke="{LN}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="130" y="380" width="60" height="44" rx="10" fill="#fff" stroke="{LN}" stroke-width="8"/></g>')
    cream = lambda i, x, y: (f'<path id="{i}" class="tb" d="M{x-50},{y} Q{x},{y-50} {x+50},{y} Q{x+10},{y+36} {x-30},{y+18} Q{x},{y-10} {x+34},{y+8}" fill="none" stroke="#fff" stroke-width="28" stroke-linecap="round"/>'
                             f'<path id="{i}o" class="tb" d="M{x-50},{y} Q{x},{y-50} {x+50},{y}" fill="none" stroke="{LN}" stroke-width="0"/>')
    nosign = (f'<g id="{p}no" class="tb"><circle cx="562" cy="560" r="66" fill="#fff" fill-opacity=".85" stroke="{RED}" stroke-width="16"/>'
              f'<line x1="517" y1="515" x2="607" y2="605" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g>')
    svg = (zehi(f"{p}z", 420, 520, 1.1, "smile") + zehi(f"{p}y", 700, 560, 0.95, "smile") + tube +
           f'<path id="{p}cr" class="tb" d="M262,420 Q340,320 420,300" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round"/>' + nosign)
    js = [f'tl.from("#{p}tb", {{x:-200, opacity:0, duration:0.6, ease:"power3.out"}}, {a+0.4:.3f});',
          f'tl.from("#{p}cr", {{opacity:0, scale:0, duration:0.5}}, {a+1.4:.3f});',
          pop(f"{p}no", a+3.2, 0.5),
          f'tl.to("#{p}no", {{scale:1.12, duration:0.4, yoyo:true, repeat:{max(2,int(d))}}}, {a+3.8:.3f});'] + bob(p, a, d) + bob(p, a+0.3, d, f"{p}y")
    return svg, js

def S_r8_3(p, a, d):
    cal = [f'<rect id="{p}cal" class="tb" x="520" y="60" width="400" height="460" rx="36" fill="#fff" stroke="{LN}" stroke-width="8"/>',
           f'<rect x="520" y="60" width="400" height="96" rx="36" fill="{TEAL}" stroke="{LN}" stroke-width="8"/>',
           f'<rect x="520" y="110" width="400" height="46" fill="{TEAL}" stroke="none"/><path d="M520,156 H920" stroke="{LN}" stroke-width="8"/>']
    cks = "".join(check(f"{p}k{k}", 590+(k%2)*170+ (0 if k<2 else 0), 250+(k//2)*120) for k in range(4))
    svg = "".join(cal) + cks + zehi(f"{p}z", 250, 520, 1.15, "happy") + star(f"{p}s1", 400, 120, 36) + star(f"{p}s2", 120, 190, 26, "#fff")
    js = [f'tl.from("#{p}cal", {{y:90, opacity:0, duration:0.5, ease:"back.out(1.6)"}}, {a+0.5:.3f});']
    for k in range(4):
        js.append(pop(f"{p}k{k}", a+1.3+k*0.5, 0.4))
    js += [pop(f"{p}s1", a+3.4, 0.4), pop(f"{p}s2", a+3.6, 0.4),
           f'tl.to("#{p}z-aR", {{rotation:-30, duration:0.4, yoyo:true, repeat:7, ease:"sine.inOut"}}, {a+2.0:.3f});'] + bob(p, a, d)
    return svg, js

SCENES = dict(r6_0=S_r6_0, r6_1=S_r6_1, r6_2=S_r6_2, r6_3=S_r6_3, r7_0=S_r7_0, r7_1=S_r7_1, r7_2=S_r7_2, r7_3=S_r7_3,
              r8_0=S_r8_0, r8_1=S_r8_1, r8_2=S_r8_2, r8_3=S_r8_3)

REELS = [
 dict(slug="reel-6-nagelspange", title="Nagelspange statt Schneiden", tag="Eingewachsener Nagel", bg=("#FBEBD8", "#F2CFA7"), acc="#B3541E", glow="#F2C25B", brand="Unguisan Blue Light Gel",
  scenes=[("r6_0","Autsch! Der Nagel wächst ein",[("Autsch! Der Nagel wächst ein.",)*2,("Muss man ihn immer abschneiden? Nicht unbedingt.",)*2]),
          ("r6_1","Die Spange",[("Es gibt eine dünne Spange.",)*2,("Sie hebt die Nagelkante ganz langsam an.",)*2]),
          ("r6_2","Das Blue-Light-Gel",[("Befestigt wird sie mit einem Gel, das mit blauem Licht hart wird.",)*2,("Das Gel bleibt elastisch. Der Nagel kann sich bewegen.",)*2]),
          ("r6_3","Für Kinder, Sportler, Diabetiker",[("Das nutze ich bei Kindern, Sportlern und Menschen mit Diabetes.",)*2,("Ob es für dich passt, schaue ich vorher genau an.",)*2]),
          ("end","",[("Ruf an und vereinbare einen Termin.",)*2])]),
 dict(slug="reel-7-pilzempfindlich", title="Juckt es zwischen den Zehen?", tag="Fußpilz und Hautpflege", bg=("#E3F3EC", "#BFDDCF"), acc="#1F6B5E", glow="#F2C25B", brand="Allpresan No. 7",
  scenes=[("r7_0","Juckt es? Schuppt es?",[("Juckt es zwischen den Zehen?",)*2,("Oder schuppt die Haut?",)*2]),
          ("r7_1","Haut = Schutzmauer",[("Deine Haut ist wie eine Schutzmauer.",)*2,("Ist sie kaputt, kommen Keime leichter hinein.",)*2]),
          ("r7_2","Erst abklären lassen",[("Das kann ein Zeichen für Fußpilz sein.",)*2,("Lass es abklären, von einer Ärztin oder einem Podologen.",)*2]),
          ("r7_3","Pflege dazu",[("Zur Pflege nutze ich die Allpresan Nummer sieben Schaumcreme.",)*2,("Sie begleitet die Behandlung. Sie ersetzt sie nicht.",)*2]),
          ("end","",[("Fragen? Ruf einfach an.",)*2])]),
 dict(slug="reel-8-diabetes-check", title="Der tägliche Fuß-Check", tag="Diabetes und Füße", bg=("#E2EEF9", "#BCD6EE"), acc="#245E8C", glow="#F2C25B", brand="GEHWOL",
  scenes=[("r8_0","Diabetes und Füße",[("Diabetes und Füße. Das gehört zusammen.",)*2,("Denn Füße können dann weniger spüren.",)*2]),
          ("r8_1","Der 3er-Check",[("Schau jeden Tag eine Minute hin.",)*2,("Gibt es Risse, Blasen oder eine rote Stelle?",)*2]),
          ("r8_2","Pflegen, nicht aufweichen",[("Creme die Füße jeden Tag ein, aber nicht zwischen den Zehen.",)*2,("Welche Pflege von Gehwol passt, zeige ich dir in der Praxis.",)*2]),
          ("r8_3","Regelmäßig zur Fußpflege",[("Geh regelmäßig zur Fußpflege.",)*2,("Wir sehen, was du nicht spürst.",)*2]),
          ("end","",[("Ruf an und vereinbare deinen Termin.",)*2])]),
]
PRON = {"Unguisan": "Ungwisan", "GEHWOL": "Gehwol"}

def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr); sys.exit(1)
    return r.stdout
def dur(p): return float(run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{p}"').strip())
def tts(text, out):
    if not os.path.exists(out):
        p = subprocess.run(["python3","-m","piper","-m",MODEL,"-f",out,"--length-scale","1.12","--sentence-silence","0.25"],input=text,text=True,capture_output=True)
        if p.returncode: print(p.stderr); sys.exit(1)
    return dur(out)

def build(r):
    wd = f"{OUT}/{r['slug']}"; hf = f"{wd}/hyperframes"
    if os.path.exists(hf): shutil.rmtree(hf)
    os.makedirs(f"{hf}/assets", exist_ok=True)
    for f, dst in (("/home/claude/om/gsap.min.js","gsap.min.js"),(os.path.expanduser("~/.fonts/Bricolage.ttf"),"Bricolage.ttf"),(os.path.expanduser("~/.fonts/Kalam-Bold.ttf"),"Kalam-Bold.ttf")):
        shutil.copy(f, f"{hf}/assets/{dst}")
    t = 0.0; plan = []; parts = []; n = len(r["scenes"])
    for si, (key, head, cards) in enumerate(r["scenes"]):
        cs = []
        for ci, (shown, spoken) in enumerate(cards):
            sp = spoken
            for k, v in PRON.items(): sp = sp.replace(k, v)
            wav = f"{wd}/s{si}c{ci}.wav"; d = tts(sp, wav)
            last = ci == len(cards)-1
            hold = d + (0.5 if last else 0.25)
            if si == n-1 and last: hold = d + 2.6
            cs.append((t, d, hold, shown)); parts.append((wav, hold)); t += hold
        plan.append((key, head, cs))
    total = round(t, 3)
    lst = f"{wd}/audio.txt"
    with open(lst, "w") as f:
        for i, (w, h) in enumerate(parts):
            pw = w.replace(".wav", "_pad.wav")
            run(f'ffmpeg -y -v error -i "{w}" -af "apad=whole_dur={h:.3f}" -ar 48000 -ac 2 "{pw}"')
            f.write(f"file '{pw}'\n")
    run(f'ffmpeg -y -v error -f concat -safe 0 -i "{lst}" -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -ac 2 "{wd}/narr.wav"')
    # kleine Pop-Geräusche bei jedem Szenenwechsel
    starts = [cs[0][0] for _, _, cs in plan]
    run(f'ffmpeg -y -v error -f lavfi -i "sine=frequency=720:duration=0.14" -af "afade=t=out:st=0.03:d=0.11,volume=0.5" -ar 48000 -ac 2 "{wd}/pop.wav"')
    ins = f'-i "{wd}/narr.wav" ' + "".join(f'-i "{wd}/pop.wav" ' for _ in starts)
    fc = "".join(f'[{k+1}:a]adelay={int(s*1000)}|{int(s*1000)}[p{k}];' for k, s in enumerate(starts))
    mix = "[0:a]" + "".join(f"[p{k}]" for k in range(len(starts))) + f"amix=inputs={len(starts)+1}:normalize=0:duration=first[o]"
    run(f'ffmpeg -y -v error {ins} -filter_complex "{fc}{mix}" -map "[o]" -ar 48000 -ac 2 "{hf}/assets/narration.wav"')
    c1, c2 = r["bg"]; acc = r["acc"]; glow = r["glow"]
    tl = []; clips = []; caps = []
    for si, (key, head, cs) in enumerate(plan):
        s0 = cs[0][0]; sd = sum(c[2] for c in cs); p = f"s{si}"
        if key == "end":
            svg = zehi(f"{p}z", 480, 430, 1.25, "happy")
            inner = (f'<div id="{p}in" style="position:absolute;inset:0">'
                     f'<svg id="{p}stage" viewBox="0 0 960 860" width="960" height="860" style="position:absolute;left:60px;top:150px">{svg}'
                     f'{bubble(p+"b", 640, 30, 280, 120, "Bis bald!", 62, "left")}</svg>'
                     f'<div id="{p}txt" style="position:absolute;left:70px;right:70px;top:1000px;display:flex;flex-direction:column;gap:26px;color:{INK}">'
                     f'<div style="font-family:Kalam;font-weight:700;font-size:56px;color:{acc}">Mein Favorit in der Praxis</div>'
                     f'<div style="font-family:Bricolage;font-weight:800;font-size:96px;line-height:1.0;letter-spacing:-2px">{r["brand"]}</div>'
                     f'<div style="height:4px;background:{INK}33"></div>'
                     f'<div style="font-family:Bricolage;font-weight:800;font-size:70px">02161 / 69 80 580</div>'
                     f'<div style="font-family:Bricolage;font-weight:600;font-size:38px;line-height:1.35">WhatsApp 0152 / 264 12 617<br>Podologie Praxis wohlGefühl bei S. Wilt<br>Eickener Str. 55, Mönchengladbach</div></div></div>')
            tl.append(f'tl.from("#{p}txt > *", {{y:50, opacity:0, duration:0.6, stagger:0.15, ease:"power3.out"}}, {s0+0.3:.3f});')
            tl.append(f'tl.from("#{p}z", {{scale:0, opacity:0, transformOrigin:"50% 80%", duration:0.7, ease:"back.out(1.8)"}}, {s0+0.1:.3f});')
            tl.append(f'tl.from("#{p}b", {{scale:0, opacity:0, duration:0.5, ease:"back.out(2)"}}, {s0+0.9:.3f});')
            tl.append(f'tl.to("#{p}z-aR", {{rotation:-40, duration:0.35, yoyo:true, repeat:9, ease:"sine.inOut"}}, {s0+0.9:.3f});')
            tl += bob(p, s0, sd)
        else:
            svg, js = SCENES[key](p, s0, sd)
            inner = (f'<div id="{p}in" style="position:absolute;inset:0">'
                     f'<div id="{p}head" style="position:absolute;left:70px;right:70px;top:250px;font-family:Bricolage;font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-2px;color:{INK}">{head}</div>'
                     f'<svg id="{p}stage" viewBox="0 0 960 860" width="960" height="860" style="position:absolute;left:60px;top:500px;overflow:visible">{svg}</svg></div>')
            tl.append(f'tl.from("#{p}head", {{y:60, opacity:0, duration:0.55, ease:"power3.out"}}, {s0+0.05:.3f});')
            tl.append(f'tl.from("#{p}stage", {{scale:0.85, opacity:0, transformOrigin:"50% 50%", duration:0.55, ease:"back.out(1.4)"}}, {s0+0.1:.3f});')
            tl += js
        tl.append(f'tl.from("#{p}panel", {{opacity:0, duration:0.35}}, {s0:.3f});')
        if si < n-1: tl.append(f'tl.to("#{p}panel", {{opacity:0, duration:0.3}}, {s0+sd-0.3:.3f});')
        clips.append(f'<div id="{p}panel" class="clip panel" data-start="{s0:.3f}" data-duration="{sd:.3f}" data-track-index="{2+si%2}" data-layout-allow-overflow>{inner}</div>')
        if key == "end": continue
        for ci, (cs_, cd, ch, text) in enumerate(cs):
            cid = f"{p}c{ci}"; ws = text.split(" ")
            spans = " ".join(f'<span id="{cid}w{i}" class="w">{w}</span>' for i, w in enumerate(ws))
            caps.append(f'<div id="{cid}" class="clip cap" data-start="{cs_:.3f}" data-duration="{ch:.3f}" data-track-index="5"><div class="capbox">{spans}</div></div>')
            tl.append(f'tl.from("#{cid} .capbox", {{y:24, opacity:0, duration:0.25, ease:"power2.out"}}, {cs_:.3f});')
            wts = [len(w)+2 for w in ws]; tot = sum(wts); acc_ = 0.0
            for wi in range(len(ws)):
                wt = cs_ + 0.05 + acc_/tot*cd*0.96; acc_ += wts[wi]
                tl.append(f'tl.to("#{cid}w{wi}", {{opacity:1, color:"{glow}", duration:0.1}}, {wt:.3f});')
                tl.append(f'tl.to("#{cid}w{wi}", {{color:"#FFFFFF", duration:0.2}}, {wt+max(0.18,wts[wi]/tot*cd*0.96):.3f});')
    html = f'''<!doctype html>
<html lang="de"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>{r["title"]}</title><script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family: Bricolage; src: url(assets/Bricolage.ttf); font-weight: 200 800; }}
@font-face {{ font-family: Kalam; src: url(assets/Kalam-Bold.ttf); font-weight: 700; }}
body {{ margin:0; background:{c1}; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:Bricolage,system-ui,sans-serif; color:{INK}; }}
#bg {{ position:absolute; inset:0; background: linear-gradient(180deg, {c1} 0%, {c2} 100%); }}
.dot {{ position:absolute; border-radius:50%; background:#ffffff; opacity:.45; }}
.panel {{ position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; }}
.tb {{ transform-box: fill-box; transform-origin: 50% 50%; }}
#lower {{ position:absolute; left:70px; top:120px; font-size:34px; font-weight:800; letter-spacing:.5px; color:{acc}; }}
#tagl {{ position:absolute; left:70px; top:172px; font-size:30px; font-weight:600; color:{INK}; opacity:.8; }}
.cap {{ position:absolute; left:70px; top:1420px; width:940px; height:300px; }}
.capbox {{ width:100%; box-sizing:border-box; background:rgba(23,48,46,.9); border-radius:28px; padding:26px 34px; display:flex; flex-wrap:wrap; align-items:center; justify-content:center; text-align:center; font-weight:700; font-size:58px; line-height:1.2; column-gap:.25em; min-height:200px; color:#fff; }}
.w {{ display:inline-block; opacity:.55; }}
#ki {{ position:absolute; left:70px; right:70px; top:1790px; font-size:24px; font-weight:500; color:{INK}; opacity:.7; text-align:center; }}
</style></head><body>
<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{total}" data-fps="30">
<div id="base" class="clip" data-start="0" data-duration="{total}" data-track-index="0" data-layout-allow-overflow>
<div id="bg"></div>
<div class="dot" style="left:-120px;top:980px;width:420px;height:420px"></div>
<div class="dot" style="left:800px;top:60px;width:300px;height:300px"></div>
<div class="dot" style="left:860px;top:1180px;width:200px;height:200px"></div>
<div id="lower">PODOLOGIE WOHLGEFÜHL</div><div id="tagl">{r["tag"]}</div>
<div id="ki">{KENN}</div></div>
{"".join(clips)}{"".join(caps)}
<audio id="narration" src="assets/narration.wav" data-start="0" data-duration="{total}" data-track-index="10" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.from("#lower", {{ x:-60, opacity:0, duration:0.6, ease:"power3.out" }}, 0.2);
tl.from("#tagl", {{ x:-60, opacity:0, duration:0.6, ease:"power3.out" }}, 0.35);
{chr(10).join(tl)}
window.__timelines["main"] = tl;
</script></body></html>
'''
    open(f"{hf}/index.html", "w").write(html)
    return hf, total

if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    for r in REELS:
        if w in ("all", r["slug"]): print(r["slug"], *build(r))
