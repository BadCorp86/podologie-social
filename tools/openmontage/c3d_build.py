"""3D-Cartoon Reels 6-8 (three.js Toon-Shading) in HyperFrames."""
import os, sys, shutil
sys.path.insert(0, "/home/claude/om")
import cartoon_build as cb
from cartoon_build import REELS, PRON, KENN, INK, run, tts, dur

OUT = "/home/claude/om/c3d"
LIB = open("/home/claude/om/c3d_lib.js").read()

def px(x, y, yoff=0):
    return 540 + x * 149.0, 960 - (y + yoff + 0.2) * 149.0

def bub(i, l, t, w, h, text, fs=76):
    return (f'<div id="{i}" style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:#fff;border:7px solid #4A2F22;'
            f'border-radius:{h//2}px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font-family:Kalam;font-weight:700;font-size:{fs}px;color:{INK}">{text}</div>')
def lab(i, x, y, text, yoff=0, fs=70):
    X, Y = px(x, y, yoff)
    return f'<div id="{i}" style="position:absolute;left:{X:.0f}px;top:{Y-fs*0.62:.0f}px;font-family:Kalam;font-weight:700;font-size:{fs}px;color:{INK};white-space:nowrap">{text}</div>'

SC = {}
SC["r6_0"] = ("""
const g=newScene(a,d,-0.2);const z=zehi('ouch',0xF59A8E);g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const ss=[[-2.6,1.9,0.4,0xD8503F],[2.7,0.5,0.3,0xF4B942],[-2.8,-0.4,0.28,0xF4B942]].map(v=>{const s=starM(v[2],v[3]);s.position.set(v[0],v[1],0.6);g.add(s);return s});
ss.forEach((s,i)=>{popIn(s,a+0.9+i*0.1,0.4);tl.to(s.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+1.0)});
tl.to(z.inner.position,{x:-0.12,duration:0.07,yoyo:true,repeat:9,ease:'sine.inOut'},a+0.8);
tl.to(z.nail.scale,{x:1.12,y:0.8,duration:0.35,yoyo:true,repeat:Math.max(2,Math.floor(d*2)),ease:'sine.inOut'},a+1.0);
tl.to(z.armL.rotation,{z:-1.3,duration:0.12,yoyo:true,repeat:9},a+0.8);tl.to(z.armR.rotation,{z:1.3,duration:0.12,yoyo:true,repeat:9},a+0.8);
""", bub("OV_b", 600, 520, 340, 130, "Autsch!", 78), "HP('OV_b',a+0.7);")

SC["r6_1"] = ("""
const g=newScene(a,d,-0.2);const z=zehi('smile');g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const br=new THREE.Group();br.add(TOR(0.9,0.1,0xB9C7D4,Math.PI,0.14));
[-0.9,0.9].forEach(x=>{const h=S(0.17,0xB9C7D4,0.2);h.position.x=x;br.add(h)});
br.position.set(0,1.3,1.3);br.rotation.x=-0.45;z.inner.add(br);tl.from(br.position,{y:5,duration:0.8,ease:'bounce.out'},a+0.6);
[-2.7,2.7].forEach((x,i)=>{const ar=new THREE.Group();const c=CY(0.2,0.2,1.1,0x2E8C7E,0.1);const h=part(new THREE.ConeGeometry(0.45,0.7,24),0x2E8C7E,0.1);h.position.y=0.9;ar.add(c,h);ar.position.set(x,0.6,0.6);g.add(ar);
 popIn(ar,a+1.6+i*0.1,0.4);tl.to(ar.position,{y:1.1,duration:0.6,yoyo:true,repeat:Math.max(1,Math.floor(d/0.6)),ease:'sine.inOut'},a+2.0)});
tl.to(z.nail.position,{y:1.62,duration:1.2,ease:'sine.inOut'},a+2.2);bobZ(z,a,d);
""", "", "")

SC["r6_2"] = ("""
const g=newScene(a,d,-0.6);const z=zehi('smile');g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const lamp=new THREE.Group();const lb=rbox(2.4,0.9,1.3,0.3,0x2E6FA3);lamp.add(lb);const gl=CY(0.85,0.85,0.16,0x8EC5F0,0.06);gl.position.y=-0.55;lamp.add(gl);lamp.position.set(0,3.7,0.4);g.add(lamp);slideIn(lamp,a+0.4,0,3,0.6);
const beam=new THREE.Mesh(new THREE.CylinderGeometry(0.65,1.35,1.9,32,1,true),basic(0x2F9BFF,{transparent:true,opacity:0.5,side:THREE.DoubleSide}));beam.position.set(0,2.3,0.8);g.add(beam);
const dr=S(0.28,0xBDEBFF,0.12);dr.position.set(0,3.0,1.0);g.add(dr);
tl.from(dr.scale,{x:0.001,y:0.001,z:0.001,duration:0.4},a+0.9);tl.to(dr.position,{y:1.75,duration:0.55,ease:'power2.in'},a+1.4);tl.to(dr.scale,{x:0.001,y:0.001,z:0.001,duration:0.25},a+1.95);
tl.from(beam.scale,{x:0.001,y:0.001,z:0.001,duration:0.4},a+2.3);tl.to(beam.material,{opacity:0.22,duration:0.25,yoyo:true,repeat:Math.max(3,Math.floor(d*2))},a+2.8);
[[-1.9,1.9,0.34,0x9ED8FF],[1.9,2.1,0.3,0x9ED8FF],[1.2,3.0,0.22,0xffffff]].forEach((v,i)=>{const s=starM(v[2],v[3]);s.position.set(v[0],v[1],1.0);g.add(s);popIn(s,a+3.2+i*0.2,0.4);tl.to(s.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+3.2)});
bobZ(z,a,d);
""", "", "")

SC["r6_3"] = ("""
const g=newScene(a,d,-0.4);const z=zehi('happy');z.scale.setScalar(0.85);z.position.y=-0.9;g.add(z);popIn(z,a+0.1,0.6);
function disc(x){const dd=new THREE.Group();const c=CY(1.05,1.05,0.3,0xffffff,0.05);c.rotation.x=Math.PI/2;dd.add(c);dd.position.set(x,2.3,0.4);g.add(dd);return dd}
const d1=disc(-2.4),d2=disc(0),d3=disc(2.4);
const SK=0xF7C9A4;const hd=S(0.6,SK,0.06);hd.position.z=0.35;d1.add(hd);
const hr=part(new THREE.SphereGeometry(0.64,20,14,0,Math.PI*2,0,Math.PI/2),0x7A4B2A,0.06);hr.position.set(0,0.06,0.35);hr.rotation.x=0.35;d1.add(hr);
[-0.2,0.2].forEach(x=>{const e=new THREE.Mesh(new THREE.SphereGeometry(0.07,10,8),basic(0x4A2F22));e.position.set(x,0.02,0.92);d1.add(e)});
const sm=new THREE.Mesh(new THREE.TorusGeometry(0.2,0.04,6,14,Math.PI),basic(0x4A2F22));sm.rotation.z=Math.PI;sm.position.set(0,-0.12,0.94);d1.add(sm);
const sh=S(0.5,0xD8503F,0.07);sh.scale.set(1.55,0.65,0.75);sh.position.set(0,-0.1,0.4);d2.add(sh);
const sl=B(1.7,0.12,0.7,0x4A2F22,0.02);sl.position.set(0,-0.42,0.4);d2.add(sl);
const ht=heartM(0.5,0xD8503F);ht.position.set(0,0,0.45);d3.add(ht);
[d1,d2,d3].forEach((o,i)=>{popIn(o,a+0.5+i*0.8,0.5);tl.to(o.position,{y:2.45,duration:0.9,yoyo:true,repeat:Math.max(1,Math.floor(d/0.9)),ease:'sine.inOut'},a+1.2+i*0.2)});
tl.to(z.armL.rotation,{z:-2.5,duration:0.4,yoyo:true,repeat:5,ease:'sine.inOut'},a+2.8);tl.to(z.armR.rotation,{z:2.5,duration:0.4,yoyo:true,repeat:5,ease:'sine.inOut'},a+2.8);
bobZ(z,a,d);
""", "", "")

SC["r7_0"] = ("""
const g=newScene(a,d,-0.2);const z=zehi('worry');g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
[[-2.8,1.3],[2.8,1.8],[2.9,0.1]].forEach((v,i)=>{const q=zigzag(0xD8503F,5,0.28,0.4,0.07);q.position.set(v[0],v[1],0.6);g.add(q);popIn(q,a+0.9+i*0.25,0.3);tl.to(q.position,{x:v[0]+0.18,duration:0.12,yoyo:true,repeat:Math.max(5,Math.floor(d*5))},a+1.0+i*0.2)});
tl.to(z.armR.rotation,{z:2.4,duration:0.18,yoyo:true,repeat:Math.max(6,Math.floor(d*3)),ease:'sine.inOut'},a+1.0);bobZ(z,a,d);
""", bub("OV_b", 70, 560, 320, 130, "Juck!", 76), "HP('OV_b',a+0.6);")

SC["r7_1"] = ("""
const g=newScene(a,d,0.4);const z=zehi('smile');g.add(z);popIn(z,a+0.1,0.6);
let n=0;for(let row=0;row<3;row++){for(let c=-4;c<=4;c++){const off=row%2?0.55:0;const col=[0xD9825B,0xC96F4A,0xE39A74][(row+c+9)%3];
 const b=B(1.0,0.6,0.7,col,0.06);b.position.set(c*1.1+off,-1.9+row*0.68,1.9);g.add(b);tl.from(b.position,{y:b.position.y-2.2,duration:0.35,ease:'power2.out'},a+0.4+(n++)*0.05)}}
function germ(){const gm=new THREE.Group();gm.add(S(0.46,0x8CC95E,0.08));for(let k=0;k<12;k++){const sp=part(new THREE.ConeGeometry(0.12,0.28,10),0x7BB450,0.12);const ph=Math.acos(1-2*(k+0.5)/12),th=Math.PI*(1+Math.sqrt(5))*k;
 sp.position.set(0.5*Math.sin(ph)*Math.cos(th),0.5*Math.sin(ph)*Math.sin(th),0.5*Math.cos(ph));sp.lookAt(sp.position.clone().multiplyScalar(2));sp.rotateX(Math.PI/2);gm.add(sp)}
 [-0.17,0.17].forEach(x=>{const e=new THREE.Mesh(new THREE.SphereGeometry(0.07,8,6),basic(0x4A2F22));e.position.set(x,0.06,0.45);gm.add(e)});return gm}
const g1=germ(),g2=germ();g1.position.set(-4.5,3,2.4);g2.position.set(4.5,3.3,2.4);g.add(g1,g2);
tl.to(g1.position,{x:-2.0,y:-0.35,duration:0.7,ease:'power1.in'},a+2.6);tl.to(g1.position,{x:-4.2,y:2.8,duration:0.7,ease:'power2.out'},a+3.3);tl.to(g1.rotation,{z:6,duration:1.4},a+2.6);
tl.to(g2.position,{x:2.0,y:-0.35,duration:0.7,ease:'power1.in'},a+3.6);tl.to(g2.position,{x:4.2,y:2.9,duration:0.7,ease:'power2.out'},a+4.3);tl.to(g2.rotation,{z:-6,duration:1.4},a+3.6);
g1.visible=true;bobZ(z,a,d);
""", "", "")

SC["r7_2"] = ("""
const g=newScene(a,d,-0.2);const z=zehi('smile');z.position.x=0.7;g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const cb_=new THREE.Group();const bd=rbox(1.9,2.7,0.2,0.2,0xffffff);cb_.add(bd);const cl=rbox(0.8,0.4,0.3,0.12,0xF4B942);cl.position.y=1.4;cb_.add(cl);
for(let k=0;k<3;k++){const ln=B(0.9,0.12,0.06,0xB9C7D4,0.02);ln.position.set(0.35,0.7-k*0.8,0.18);cb_.add(ln);const ck=checkM();ck.scale.setScalar(0.4);ck.position.set(-0.5,0.7-k*0.8,0.2);cb_.add(ck);ck.visible=true;tl.from(ck.scale,{x:0.001,y:0.001,z:0.001,duration:0.3},a+3.0+k*0.9)}
cb_.position.set(-2.6,-0.4,0.8);g.add(cb_);slideIn(cb_,a+0.4,-3,0,0.6);
const lens=new THREE.Group();const rg=TOR(0.9,0.14,0x2E8C7E,Math.PI*2,0.1);lens.add(rg);const gs=new THREE.Mesh(new THREE.CircleGeometry(0.88,32),basic(0xBDEBFF,{transparent:true,opacity:0.35}));lens.add(gs);
const hn=CY(0.15,0.15,1.3,0xF4B942,0.1);hn.position.set(0.9,-0.9,0);hn.rotation.z=Math.PI/4;lens.add(hn);lens.position.set(3.0,0.6,1.8);g.add(lens);
slideIn(lens,a+1.0,3,2,0.7);tl.to(lens.position,{x:0.7,y:1.55,duration:1.2,ease:'sine.inOut'},a+2.4);tl.to(lens.position,{x:0.95,y:1.35,duration:0.9,yoyo:true,repeat:Math.max(1,Math.floor(d/1.4)),ease:'sine.inOut'},a+3.8);
bobZ(z,a,d);
""", "", "")

SC["r7_3"] = ("""
const g=newScene(a,d,-0.2);const z=zehi('happy');z.position.x=0.9;g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const bt=new THREE.Group();bt.add(CY(0.85,0.85,2.5,0xffffff,0.05));const bn=CY(0.87,0.87,0.8,0x2E8C7E,0.05);bn.position.y=-0.2;bt.add(bn);const nk=CY(0.3,0.3,0.4,0xB9C7D4,0.06);nk.position.y=1.45;bt.add(nk);
const ps=CY(0.12,0.12,0.7,0xB9C7D4,0.1);ps.position.y=1.9;bt.add(ps);const nz=B(0.8,0.2,0.25,0xB9C7D4,0.08);nz.position.set(0.3,2.3,0);bt.add(nz);bt.position.set(-2.5,-0.7,0.6);g.add(bt);slideIn(bt,a+0.4,-3,0,0.6);
tl.to(bt.position,{y:-0.85,duration:0.18,yoyo:true,repeat:3},a+1.2);
[[-1.6,1.9,0.38],[-1.1,2.3,0.45],[-0.4,2.1,0.42],[0.2,2.9,0.5],[0.9,3.2,0.55],[1.6,2.9,0.48],[1.1,2.5,0.4],[0.5,2.5,0.4]].forEach((v,i)=>{const f=S(v[2],0xffffff,0.07);f.position.set(v[0],v[1],1.2);g.add(f);popIn(f,a+1.3+i*0.18,0.4)});
[[2.8,-0.8,0.2],[3.2,0.4,0.15],[2.6,1.4,0.17],[3.3,2.2,0.24],[2.7,3.0,0.13]].forEach((v,i)=>{const b=S(v[2],0xDFF6FF,0.1);b.position.set(v[0],v[1],0.8);g.add(b);popIn(b,a+2.6+i*0.25,0.3);tl.to(b.position,{y:v[1]+0.9,duration:1.8,ease:'sine.inOut'},a+2.6+i*0.25)});
bobZ(z,a,d);
""", "", "")

SC["r8_0"] = ("""
const g=newScene(a,d,-0.2);const z=zehi('flat');g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const f=new THREE.Group();const fb=S(0.8,0xffffff,0.07);fb.scale.set(1.9,0.22,0.55);f.add(fb);const fq=CY(0.05,0.05,2.2,0x4A2F22,0.2);fq.rotation.z=Math.PI/2;f.add(fq);f.position.set(-1.8,-2.15,1.6);g.add(f);
slideIn(f,a+0.6,-2.5,0,0.5);tl.to(f.position,{x:1.8,y:-1.9,duration:0.8,yoyo:true,repeat:Math.max(3,Math.floor(d/0.8)),ease:'sine.inOut'},a+1.2);tl.to(f.rotation,{z:0.3,duration:0.8,yoyo:true,repeat:Math.max(3,Math.floor(d/0.8))},a+1.2);
bobZ(z,a,d);
""", bub("OV_b", 640, 560, 250, 120, "…", 90), "HP('OV_b',a+1.0);")

# r8_1: Karte mit drei Zeilen; yoff=-0.3
Y8 = -0.3
SC["r8_1"] = ("""
const g=newScene(a,d,-0.3);
const card=rbox(6.2,4.4,0.3,0.35,0xffffff);card.position.set(0,1.6,0);g.add(card);tl.from(card.position,{y:-1.5,duration:0.5,ease:'back.out(1.5)'},a+0.3);
const ys=[2.7,1.6,0.5];
const i0=zigzag(0xD8503F,4,0.2,0.28,0.06);i0.position.set(-2.4,ys[0],0.35);g.add(i0);
const i1=S(0.34,0xFDE9D6,0.12);i1.scale.set(1.2,0.85,0.5);i1.position.set(-2.4,ys[1],0.4);g.add(i1);
const i2=S(0.32,0xD8503F,0.1);i2.scale.set(1,1,0.5);i2.position.set(-2.4,ys[2],0.4);g.add(i2);
for(let k=0;k<3;k++){const ck=checkM();ck.scale.setScalar(0.85);ck.position.set(2.3,ys[k],0.4);g.add(ck);popIn(ck,a+1.5+k*1.4,0.4);popIn([i0,i1,i2][k],a+0.9+k*1.4,0.4)}
const z=zehi('smile');z.scale.setScalar(0.5);z.position.set(-1.3,-1.4,0.3);g.add(z);popIn(z,a+0.5,0.5);
const lens=new THREE.Group();lens.add(TOR(0.7,0.12,0x2E8C7E,Math.PI*2,0.1));const gs=new THREE.Mesh(new THREE.CircleGeometry(0.68,28),basic(0xBDEBFF,{transparent:true,opacity:0.35}));lens.add(gs);
const hn=CY(0.12,0.12,1.0,0xF4B942,0.1);hn.position.set(0.7,-0.7,0);hn.rotation.z=Math.PI/4;lens.add(hn);lens.position.set(0.6,-1.2,0.8);g.add(lens);
tl.to(lens.position,{x:0.9,y:-1.0,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6)),ease:'sine.inOut'},a+1.0);bobZ(z,a,d);
""", "".join(lab(f"OV_l{k}", -1.45, [2.7, 1.6, 0.5][k], t, Y8, 72) for k, t in enumerate(["Risse", "Blasen", "Rote Stelle"])),
"for(let k=0;k<3;k++){tl.from('#OV_l'+k,{x:-60,opacity:0,duration:0.4},a+0.9+k*1.4);}")

SC["r8_2"] = ("""
const g=newScene(a,d,-0.2);
const z=zehi('smile');z.position.x=-0.4;g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const y2=zehi('smile');y2.scale.setScalar(0.82);y2.position.set(2.4,-0.4,0);g.add(y2);popIn(y2,a+0.3,0.6);
const tb=new THREE.Group();const tbody=part(new THREE.CylinderGeometry(0.62,0.9,2.3,28),0x2E8C7E,0.06);tbody.rotation.z=Math.PI/2;tb.add(tbody);
const cap=CY(0.3,0.3,0.4,0xffffff,0.07);cap.rotation.z=Math.PI/2;cap.position.x=1.3;tb.add(cap);tb.position.set(-3.0,-1.4,0.9);tb.rotation.z=0.5;g.add(tb);slideIn(tb,a+0.4,-3,0,0.6);
[[-1.7,-0.5],[-1.3,0.1],[-1.0,0.8],[-0.7,1.5],[-0.4,2.1]].forEach((v,i)=>{const c=S(0.3+i*0.04,0xffffff,0.08);c.position.set(v[0],v[1],1.5);g.add(c);popIn(c,a+1.4+i*0.2,0.35)});
const cr=S(0.7,0xffffff,0.07);cr.scale.set(1.2,0.7,0.8);cr.position.set(-0.4,2.5,1.2);g.add(cr);popIn(cr,a+2.5,0.4);
const no=new THREE.Group();no.add(TOR(0.75,0.13,0xD8503F,Math.PI*2,0.06));const bar=B(1.5,0.26,0.2,0xD8503F,0.06);bar.rotation.z=-Math.PI/4;no.add(bar);no.position.set(1.0,-0.4,2.0);g.add(no);popIn(no,a+3.2,0.5);tl.to(no.scale,{x:1.12,y:1.12,duration:0.4,yoyo:true,repeat:Math.max(2,Math.floor(d))},a+3.8);
bobZ(z,a,d);bobZ(y2,a+0.3,d);
""", "", "")

SC["r8_3"] = ("""
const g=newScene(a,d,-0.2);const z=zehi('happy');z.position.x=-1.7;g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const cal=new THREE.Group();const cb2=rbox(3.5,3.9,0.3,0.3,0xffffff);cal.add(cb2);const ch=rbox(3.5,1.0,0.34,0.3,0x2E8C7E);ch.position.set(0,1.45,0.03);cal.add(ch);
[[-0.8,0.5],[0.8,0.5],[-0.8,-0.8],[0.8,-0.8]].forEach((v,i)=>{const ck=checkM();ck.scale.setScalar(0.8);ck.position.set(v[0],v[1],0.3);cal.add(ck);popIn(ck,a+1.3+i*0.5,0.4)});
cal.position.set(2.0,1.2,0.4);g.add(cal);tl.from(cal.position,{y:-1.5,duration:0.5,ease:'back.out(1.6)'},a+0.5);
[[-0.9,3.0,0.36,0xF4B942],[-3.0,2.0,0.26,0xffffff]].forEach((v,i)=>{const s=starM(v[2],v[3]);s.position.set(v[0],v[1],0.8);g.add(s);popIn(s,a+3.4+i*0.2,0.4);tl.to(s.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+3.4)});
tl.to(z.armR.rotation,{z:2.5,duration:0.4,yoyo:true,repeat:7,ease:'sine.inOut'},a+2.0);bobZ(z,a,d);
""", "", "")

END_JS = """
const g=newScene(a,d,2.6);const z=zehi('happy');z.scale.setScalar(0.85);g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.7);
tl.to(z.armR.rotation,{z:2.5,duration:0.35,yoyo:true,repeat:9,ease:'sine.inOut'},a+0.9);bobZ(z,a,d);
"""

def build(r):
    global LIB
    wd = f"{OUT}/{r['slug']}"; hf = f"{wd}/hyperframes"
    if os.path.exists(hf): shutil.rmtree(hf)
    os.makedirs(f"{hf}/assets", exist_ok=True)
    for f, dst in (("/home/claude/om/gsap.min.js","gsap.min.js"),("/home/claude/om/t3d/package/build/three.min.js","three.min.js"),
                   (os.path.expanduser("~/.fonts/Bricolage.ttf"),"Bricolage.ttf"),(os.path.expanduser("~/.fonts/Kalam-Bold.ttf"),"Kalam-Bold.ttf")):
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
    starts = [cs[0][0] for _, _, cs in plan]
    run(f'ffmpeg -y -v error -f lavfi -i "sine=frequency=720:duration=0.14" -af "afade=t=out:st=0.03:d=0.11,volume=0.5" -ar 48000 -ac 2 "{wd}/pop.wav"')
    ins = f'-i "{wd}/narr.wav" ' + "".join(f'-i "{wd}/pop.wav" ' for _ in starts)
    fc = "".join(f'[{k+1}:a]adelay={int(s*1000)}|{int(s*1000)}[p{k}];' for k, s in enumerate(starts))
    mix = "[0:a]" + "".join(f"[p{k}]" for k in range(len(starts))) + f"amix=inputs={len(starts)+1}:normalize=0:duration=first[o]"
    run(f'ffmpeg -y -v error {ins} -filter_complex "{fc}{mix}" -map "[o]" -ar 48000 -ac 2 "{hf}/assets/narration.wav"')
    c1, c2 = r["bg"]; acc = r["acc"]; glow = r["glow"]
    tl = []; clips = []; caps = []; scenejs = []
    for si, (key, head, cs) in enumerate(plan):
        s0 = cs[0][0]; sd = sum(c[2] for c in cs); p = f"s{si}"
        if key == "end":
            scenejs.append("(function(a,d){" + END_JS + f"}})({s0:.3f},{sd:.3f});")
            ov = bub("OV_end", 650, 150, 300, 120, "Bis bald!", 62)
            inner = (f'<div id="{p}in" style="position:absolute;inset:0">{ov}'
                     f'<div id="{p}txt" style="position:absolute;left:70px;right:70px;top:880px;display:flex;flex-direction:column;gap:26px;color:{INK}">'
                     f'<div style="font-family:Kalam;font-weight:700;font-size:56px;color:{acc}">{r.get("endlabel","Mein Favorit in der Praxis")}</div>'
                     f'<div style="font-family:Bricolage;font-weight:800;font-size:96px;line-height:1.0;letter-spacing:-2px">{r["brand"]}</div>'
                     f'<div style="height:4px;background:{INK}33"></div>'
                     f'<div style="font-family:Bricolage;font-weight:800;font-size:70px">02161 / 69 80 580</div>'
                     f'<div style="font-family:Bricolage;font-weight:600;font-size:38px;line-height:1.35">WhatsApp 0152 / 264 12 617<br>Podologie Praxis wohlGefühl bei S. Wilt<br>Eickener Str. 55, Mönchengladbach</div></div></div>')
            tl.append(f'tl.from("#{p}txt > *", {{y:50, opacity:0, duration:0.6, stagger:0.15, ease:"power3.out"}}, {s0+0.3:.3f});')
            tl.append(f'tl.from("#OV_end", {{scale:0, opacity:0, duration:0.5, ease:"back.out(2)"}}, {s0+0.9:.3f});')
        else:
            js, ov, ovjs = SC[key]
            scenejs.append("(function(a,d){" + js + ovjs + f"}})({s0:.3f},{sd:.3f});")
            inner = (f'<div id="{p}in" style="position:absolute;inset:0">'
                     f'<div id="{p}head" style="position:absolute;left:70px;right:70px;top:250px;font-family:Bricolage;font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-2px;color:{INK}">{head}</div>{ov}</div>')
            tl.append(f'tl.from("#{p}head", {{y:60, opacity:0, duration:0.55, ease:"power3.out"}}, {s0+0.05:.3f});')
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
<title>{r["title"]}</title><script src="assets/three.min.js"></script><script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family: Bricolage; src: url(assets/Bricolage.ttf); font-weight: 200 800; }}
@font-face {{ font-family: Kalam; src: url(assets/Kalam-Bold.ttf); font-weight: 700; }}
body {{ margin:0; background:{c1}; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:Bricolage,system-ui,sans-serif; color:{INK}; }}
#bg {{ position:absolute; inset:0; background: linear-gradient(180deg, {c1} 0%, {c2} 100%); }}
.dot {{ position:absolute; border-radius:50%; background:#ffffff; opacity:.45; }}
#gl {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
.panel {{ position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; }}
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
<div id="gl"></div>
<div id="lower">PODOLOGIE WOHLGEFÜHL</div><div id="tagl">{r["tag"]}</div>
<div id="ki">{r.get("kenn", KENN)}</div></div>
{"".join(clips)}{"".join(caps)}
<audio id="narration" src="assets/narration.wav" data-start="0" data-duration="{total}" data-track-index="10" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{LIB}
tl.from("#lower", {{ x:-60, opacity:0, duration:0.6, ease:"power3.out" }}, 0.2);
tl.from("#tagl", {{ x:-60, opacity:0, duration:0.6, ease:"power3.out" }}, 0.35);
{chr(10).join(scenejs)}
{chr(10).join(tl)}
tl.eventCallback("onUpdate", render);
render();
window.__timelines["main"] = tl;
</script></body></html>
'''
    open(f"{hf}/index.html", "w").write(html)
    return hf, total

# Texte der Szenenschlüssel auf 3D-Szenen abbilden (r6_0 usw. sind identisch)
if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    for r in REELS:
        if w in ("all", r["slug"]): print(r["slug"], *build(r))
