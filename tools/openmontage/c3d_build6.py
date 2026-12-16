"""Serie Gesundheit/Hygiene/Beratung: 8 Reels im 3D-Cartoon-Stil mit Zehi."""
import sys
sys.path.insert(0, "/home/claude/om")
import c3d_build as c3
from c3d_build import bub, SC

PROPS = r"""
function label(txt,w,h,col,fs){const cv=document.createElement('canvas');cv.width=256*w;cv.height=256*h;const x=cv.getContext('2d');x.fillStyle=col||'#fff';x.font='800 '+(fs||200)+'px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,cv.width/2,cv.height/2+8);const t=new THREE.CanvasTexture(cv);return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true}));}
function cellM(r){return S(r||0.2,0xD8503F,0.1);}
function magM(s){const l=new THREE.Group();l.add(TOR(0.7,0.12,0x2E8C7E,Math.PI*2,0.1));l.add(new THREE.Mesh(new THREE.CircleGeometry(0.68,28),basic(0xBDEBFF,{transparent:true,opacity:0.35})));const h=CY(0.12,0.12,1.0,0xF4B942,0.1);h.position.set(0.7,-0.7,0);h.rotation.z=Math.PI/4;l.add(h);l.scale.setScalar(s||1);return l;}
function vesselM(narrow,len){const pts=[];for(let i=0;i<=40;i++){const y=-len/2+len*i/40;const r=0.95-(narrow?0.62*Math.exp(-y*y/0.9):0);pts.push(new THREE.Vector2(r,y));}
 const g=new THREE.Group();const geo=new THREE.LatheGeometry(pts,32);const m=new THREE.Mesh(geo,toon(0xE8908A,{side:THREE.DoubleSide,transparent:true,opacity:0.7}));const h=new THREE.Mesh(geo,inkMat);h.scale.setScalar(1.04);g.add(m,h);return g;}
function crossM(col){const g=new THREE.Group();g.add(rbox(0.5,1.5,0.3,0.1,col||0x2E8C7E),rbox(1.5,0.5,0.3,0.1,col||0x2E8C7E));return g;}
function clockM(){const g=new THREE.Group();const f=CY(1.0,1.0,0.25,0xffffff,0.05);f.rotation.x=Math.PI/2;g.add(f);const a=B(0.1,0.7,0.1,0x4A2F22,0.02);a.position.set(0,0.3,0.2);g.add(a);const b=B(0.55,0.1,0.1,0x4A2F22,0.02);b.position.set(0.25,0,0.2);g.add(b);return g;}
function chairM(){const g=new THREE.Group();const s=rbox(2.6,0.4,2.0,0.15,0x2E6FA3);s.position.y=-0.2;g.add(s);const bk=rbox(2.6,2.2,0.4,0.15,0x2E6FA3);bk.position.set(0,0.9,-0.8);g.add(bk);[-1,1].forEach(x=>{const l=CY(0.1,0.1,0.9,0x4A2F22,0.1);l.position.set(x*1.0,-0.8,0.6);g.add(l)});return g;}
function bubbleM(txt,col){const g=new THREE.Group();const b=S(0.8,0xffffff,0.07);b.scale.set(1.5,1,0.3);g.add(b);const t=label(txt,1.6,1.0,col||'#4A2F22',190);t.position.z=0.35;g.add(t);return g;}
function shoeM(){const g=new THREE.Group();const b=S(0.8,0xD8503F,0.07);b.scale.set(1.7,0.75,0.8);g.add(b);const so=rbox(2.8,0.22,1.2,0.1,0xffffff);so.position.set(0,-0.5,0);g.add(so);return g;}
function glassM(){const g=new THREE.Group();const c=new THREE.Mesh(new THREE.CylinderGeometry(0.55,0.42,1.3,24),toon(0xBDEBFF,{transparent:true,opacity:0.7}));const h=new THREE.Mesh(new THREE.CylinderGeometry(0.55,0.42,1.3,24),inkMat);h.scale.setScalar(1.05);const w=new THREE.Mesh(new THREE.CylinderGeometry(0.5,0.4,0.9,24),basic(0x5BB8F0));w.position.y=-0.15;g.add(h,c,w);return g;}
function crystalM(col){const g=new THREE.Group();for(let k=0;k<7;k++){const c=part(new THREE.ConeGeometry(0.12,0.9,6),col||0xF2F2F2,0.1);const a=k/7*Math.PI*2;c.rotation.z=a;c.position.set(-Math.sin(a)*0.3,Math.cos(a)*0.3,0);g.add(c);}return g;}
function flameM(){const g=new THREE.Group();const a=part(new THREE.ConeGeometry(0.28,0.8,12),0xF4B942,0.1);const b=part(new THREE.ConeGeometry(0.16,0.5,12),0xD8503F,0.1);b.position.y=-0.05;g.add(a,b);return g;}
function snowM(){const g=new THREE.Group();[0,1,2].forEach(i=>{const b=B(0.9,0.12,0.12,0x9ED8FF,0.1);b.rotation.z=i*Math.PI/3;g.add(b)});return g;}
function cushionM(){const c=S(0.9,0xF4B942,0.06);c.scale.set(1.6,0.45,0.9);return c;}
function steamM(){return S(0.35,0xffffff,0.08);}
function glovesM(){const g=new THREE.Group();g.add(S(0.55,0x8EC5F0,0.07));for(let k=0;k<4;k++){const f=CAP(0.13,0.5,0x8EC5F0,0.08);f.position.set(-0.36+k*0.24,0.62,0);g.add(f)}const t=CAP(0.13,0.4,0x8EC5F0,0.08);t.position.set(0.55,0.15,0);t.rotation.z=-0.9;g.add(t);return g;}
function bagM(){const g=new THREE.Group();g.add(rbox(1.8,1.2,0.25,0.12,0xffffff));const s=B(1.8,0.14,0.3,0x2E8C7E,0.03);s.position.y=0.45;g.add(s);const c=checkM();c.scale.setScalar(0.4);c.position.set(0,-0.1,0.2);g.add(c);return g;}
function tool(col){const g=new THREE.Group();const c=CAP(0.07,1.4,col||0xB9C7D4,0.08);c.rotation.z=0.4;g.add(c);return g;}
function pinM(s){const g=new THREE.Group();const h=S(0.35*(s||1),0xD8503F,0.07);h.position.y=0.55*(s||1);g.add(h);return g;}
"""

C = lambda *p: [(a, a) for a in p]
CARD = lambda shown, spoken=None: (shown, spoken or shown)

# ---------------- Szenen ----------------
Z = "const g=newScene(a,d,-0.2);"
def zbase(mood, x=0, sc=1, extra=""):
    return f"const z=zehi('{mood}');z.position.x={x};z.scale.setScalar({sc});g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);{extra}"

def S_(js, ov="", ovjs=""): return (js, ov, ovjs)

# --- PAVK ---
SC["p_0"] = S_("""const g=newScene(a,d,0.2);const v=vesselM(true,7);v.rotation.z=Math.PI/2;v.position.set(0,1.0,0);g.add(v);popIn(v,a+0.2,0.5);
for(let i=0;i<10;i++){const c=cellM(0.2);c.position.set(-3.6,1.0+((i%3)-1)*0.3,0.3);g.add(c);const tm=i<4?3.6:-0.7;tl.fromTo(c.position,{x:-3.6},{x:tm,duration:i<4?3.2:1.6,ease:'none',repeat:Math.max(1,Math.floor(d/3)),delay:i*0.35},a+0.9)}
const z=zehi('worry');z.scale.setScalar(0.5);z.position.set(-2.2,-2.2,0.5);g.add(z);popIn(z,a+0.5,0.5);
const dn=label('!',1,1,'#D8503F',220);dn.position.set(0.0,2.5,1.2);g.add(dn);popIn(dn,a+2.4,0.4);bobZ(z,a,d);""")
SC["p_1"] = S_(Z + zbase('worry', 0, 1, """
[[-2.7,1.4],[2.7,1.9],[-2.5,-0.6],[2.6,-0.5]].forEach((v,i)=>{const s=snowM();s.position.set(v[0],v[1],0.8);s.scale.setScalar(0.7);g.add(s);popIn(s,a+0.9+i*0.2,0.4);tl.to(s.rotation,{z:6.28,duration:Math.max(3,d),ease:'none'},a+1.0)});
tl.to(z.inner.position,{x:-0.1,duration:0.06,yoyo:true,repeat:Math.max(10,Math.floor(d*8))},a+1.0);"""))
SC["p_2"] = S_(Z + zbase('smile', 0.7, 1, """
const m=magM(1.3);m.position.set(-2.4,0.8,1.5);g.add(m);slideIn(m,a+0.6,-3,0,0.5);tl.to(m.position,{x:-0.6,y:0.0,duration:0.8,ease:'sine.inOut'},a+1.5);tl.to(m.position,{y:-0.4,duration:0.7,yoyo:true,repeat:Math.max(2,Math.floor(d/1.4)),ease:'sine.inOut'},a+2.4);
const cs=crossM(0x2E8C7E);cs.scale.setScalar(0.8);cs.position.set(-2.6,2.6,0.6);g.add(cs);popIn(cs,a+d*0.55,0.5);bobZ(z,a,d);"""))
SC["p_3"] = S_(Z + zbase('happy', 0, 1, """
const sh=shoeM();sh.scale.setScalar(0.5);sh.position.set(-2.6,-1.6,1.0);g.add(sh);popIn(sh,a+0.8,0.4);
const ht=heartM(0.5,0xD8503F);ht.position.set(1.9,2.1,0.8);g.add(ht);popIn(ht,a+1.4,0.4);tl.to(ht.scale,{x:1.2,y:1.2,duration:0.5,yoyo:true,repeat:Math.max(3,Math.floor(d/0.5))},a+2.0);
const ck=checkM();ck.scale.setScalar(0.9);ck.position.set(2.6,-0.4,0.8);g.add(ck);popIn(ck,a+2.4,0.4);
tl.to(z.inner.position,{y:0.15,duration:0.3,yoyo:true,repeat:Math.max(4,Math.floor(d/0.3)),ease:'sine.inOut'},a+1.0);"""))

# --- CVI ---
SC["v_0"] = S_("""const g=newScene(a,d,-0.1);const v=vesselM(false,6);v.position.set(0,1.0,0);g.add(v);popIn(v,a+0.2,0.5);
[-0.9,0.9].forEach(x=>{const f=B(0.7,0.12,0.3,0xB9C7D4,0.05);f.position.set(x*0.5,1.0,0.2);f.rotation.z=x*0.5;g.add(f)});
for(let i=0;i<8;i++){const c=cellM(0.16);c.position.set(((i%3)-1)*0.3,-1.5,0.3);g.add(c);tl.fromTo(c.position,{y:-1.9},{y:3.5,duration:3.0,ease:'none',repeat:Math.max(1,Math.floor(d/3)),delay:i*0.4},a+0.9)}
for(let i=0;i<4;i++){const c=cellM(0.16);c.position.set(((i%2)-0.5)*0.4,0.9,0.3);g.add(c);tl.fromTo(c.position,{y:2.8},{y:-0.3,duration:2.0,ease:'power1.in',repeat:Math.max(1,Math.floor(d/2)),delay:i*0.5},a+2.0)}
const z=zehi('worry');z.scale.setScalar(0.5);z.position.set(-2.4,-2.3,0.5);g.add(z);popIn(z,a+0.5,0.5);bobZ(z,a,d);""")
SC["v_1"] = S_(Z + zbase('worry', 0, 1, """
[[-2.6,-1.2,0.55],[2.6,-1.2,0.55]].forEach((v,i)=>{const w=S(v[2],0x8A8F98,0.07);w.scale.set(1.2,0.8,0.8);w.position.set(v[0],v[1],0.6);g.add(w);popIn(w,a+0.8+i*0.2,0.4)});
[[-1.9,0.0],[2.0,0.3],[-2.3,1.2]].forEach((v,i)=>{const dr=S(0.22,0x5BB8F0,0.08);dr.scale.set(0.8,1.2,0.8);dr.position.set(v[0],v[1],0.8);g.add(dr);popIn(dr,a+1.4+i*0.3,0.3);tl.to(dr.position,{y:v[1]-0.4,duration:1.0,yoyo:true,repeat:Math.max(2,Math.floor(d))},a+1.8+i*0.3)});bobZ(z,a,d);"""))
SC["v_2"] = S_(Z + zbase('happy', 0, 1, """
for(let k=0;k<4;k++){const b=TOR(0.98,0.1,k%2?0x2E6FA3:0x8EC5F0,Math.PI*2,0.05);b.rotation.x=Math.PI/2;b.position.set(0,-1.35+k*0.38,0);b.scale.set(1.0,1.0,1.1);z.inner.add(b);tl.from(b.scale,{x:0.001,y:0.001,z:0.001,duration:0.3},a+1.0+k*0.3)}
const ht=heartM(0.45,0xD8503F);ht.position.set(2.5,1.8,0.8);g.add(ht);popIn(ht,a+2.2,0.4);bobZ(z,a,d);"""))
SC["v_3"] = S_("""const g=newScene(a,d,-0.3);const z=zehi('happy');z.rotation.z=-0.55;z.position.set(-0.4,0.1,0);g.add(z);popIn(z,a+0.1,0.6);
const cu=cushionM();cu.position.set(1.7,-1.4,0.4);g.add(cu);popIn(cu,a+0.5,0.5);
const ar=new THREE.Group();ar.add(CY(0.18,0.18,1.0,0x2E8C7E,0.1));const h=part(new THREE.ConeGeometry(0.45,0.7,24),0x2E8C7E,0.1);h.position.y=0.85;ar.add(h);ar.position.set(2.9,0.5,0.8);g.add(ar);popIn(ar,a+1.4,0.4);tl.to(ar.position,{y:1.0,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6)),ease:'sine.inOut'},a+1.9);
tl.to(z.rotation,{z:-0.7,duration:1.2,yoyo:true,repeat:Math.max(1,Math.floor(d/1.2)),ease:'sine.inOut'},a+1.0);""")

# --- COPD ---
SC["c_0"] = S_("""const g=newScene(a,d,0.3);const lp=[];[-1,1].forEach(x=>{const l=S(1.15,0xF2A0A8,0.06);l.scale.set(0.85,1.35,0.7);l.position.set(x*1.25,0.7,0);g.add(l);lp.push(l)});
const tr=CY(0.2,0.2,1.8,0xB9C7D4,0.1);tr.position.set(0,2.0,0);g.add(tr);[-1,1].forEach(x=>{const br=CY(0.12,0.12,1.2,0xB9C7D4,0.1);br.position.set(x*0.55,1.3,0.1);br.rotation.z=x*0.9;g.add(br)});
lp.forEach(l=>tl.to(l.scale,{x:0.95,y:1.5,z:0.8,duration:1.3,yoyo:true,repeat:Math.max(3,Math.floor(d/1.3)),ease:'sine.inOut'},a+0.8));
popIn(tr,a+0.2,0.4);lp.forEach((l,i)=>popIn(l,a+0.3+i*0.1,0.5));
const z=zehi('smile');z.scale.setScalar(0.45);z.position.set(0,-2.4,0.5);g.add(z);popIn(z,a+0.6,0.5);bobZ(z,a,d);""")
SC["c_1"] = S_(Z + zbase('worry', 0, 1, """
[[-2.6,0.8],[-2.2,1.6],[2.5,1.0],[2.9,1.9]].forEach((v,i)=>{const p=steamM();p.scale.setScalar(0.8+i*0.1);p.position.set(v[0],v[1],0.8);g.add(p);popIn(p,a+1.0+i*0.3,0.3);tl.to(p.position,{x:v[0]+(i<2?-0.4:0.4),y:v[1]+0.4,duration:1.2,yoyo:true,repeat:Math.max(2,Math.floor(d/1.2)),ease:'sine.inOut'},a+1.3+i*0.3)});
tl.to(z.scale,{x:1.04,y:1.04,duration:0.8,yoyo:true,repeat:Math.max(4,Math.floor(d/0.8)),ease:'sine.inOut'},a+1.0);"""))
SC["c_2"] = S_("""const g=newScene(a,d,-0.1);const ch=chairM();ch.position.set(0,-1.0,0);g.add(ch);popIn(ch,a+0.2,0.5);
const z=zehi('smile');z.scale.setScalar(0.75);z.position.set(0,-0.2,0.5);g.add(z);popIn(z,a+0.5,0.5);
const ar=new THREE.Group();ar.add(CY(0.18,0.18,1.0,0x2E8C7E,0.1));const h=part(new THREE.ConeGeometry(0.45,0.7,24),0x2E8C7E,0.1);h.position.y=0.85;ar.add(h);ar.position.set(2.8,0.0,0.8);g.add(ar);popIn(ar,a+1.5,0.4);tl.to(ar.position,{y:0.5,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6)),ease:'sine.inOut'},a+2.0);bobZ(z,a,d);""")
SC["c_3"] = S_(Z + zbase('happy', -1.2, 0.8, """
const ck=clockM();ck.position.set(2.2,1.3,0.8);ck.scale.setScalar(1.1);g.add(ck);popIn(ck,a+0.9,0.5);
const hd=ck.children[2];tl.to(ck.children[2].rotation,{z:-6.28,duration:Math.max(3,d),ease:'none'},a+1.2);
const c1=checkM();c1.scale.setScalar(0.8);c1.position.set(2.2,-0.7,0.8);g.add(c1);popIn(c1,a+2.6,0.4);
const ht=heartM(0.4,0xD8503F);ht.position.set(0.9,2.9,0.6);g.add(ht);popIn(ht,a+3.0,0.4);bobZ(z,a,d);"""))

# --- Arthrose ---
SC["a_0"] = S_("""const g=newScene(a,d,0.2);
const b1=CAP(0.55,1.6,0xF1E6D0,0.06);b1.position.set(0,2.3,0);g.add(b1);const b2=CAP(0.55,1.6,0xF1E6D0,0.06);b2.position.set(0,-0.2,0);g.add(b2);
const k1=S(0.75,0xA9D6E8,0.07);k1.scale.set(1,0.35,0.8);k1.position.set(0,1.35,0.1);g.add(k1);const k2=S(0.75,0xA9D6E8,0.07);k2.scale.set(1,0.35,0.8);k2.position.set(0,0.75,0.1);g.add(k2);
[b1,b2,k1,k2].forEach((o,i)=>popIn(o,a+0.2+i*0.15,0.5));
tl.to(k1.scale,{y:0.12,duration:1.2,ease:'sine.inOut'},a+2.0);tl.to(k2.scale,{y:0.12,duration:1.2,ease:'sine.inOut'},a+2.0);
tl.to(b1.position,{y:1.8,duration:1.2,ease:'sine.inOut'},a+2.0);tl.to(b2.position,{y:0.3,duration:1.2,ease:'sine.inOut'},a+2.0);
const z=zehi('worry');z.scale.setScalar(0.45);z.position.set(2.4,-2.2,0.5);g.add(z);popIn(z,a+0.6,0.5);bobZ(z,a,d);""")
SC["a_1"] = S_(Z + zbase('ouch', 0, 1, """
const st=starM(0.4,0xD8503F);st.position.set(-1.2,-1.4,1.4);g.add(st);popIn(st,a+0.9,0.4);tl.to(st.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+1.0);
const st2=starM(0.28,0xF4B942);st2.position.set(-2.6,-0.6,0.8);g.add(st2);popIn(st2,a+1.2,0.4);tl.to(st2.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+1.2);
tl.to(z.inner.rotation,{z:0.05,duration:0.5,yoyo:true,repeat:Math.max(2,Math.floor(d*2)),ease:'sine.inOut'},a+1.0);"""))
SC["a_2"] = S_(Z + zbase('smile', 0.8, 1, """
const sh=shoeM();sh.position.set(-2.4,-1.5,1.0);sh.scale.setScalar(0.85);g.add(sh);slideIn(sh,a+0.5,-3,0,0.6);
tl.to(sh.rotation,{z:-0.12,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6)),ease:'sine.inOut'},a+1.8);
const ck=checkM();ck.scale.setScalar(0.8);ck.position.set(-2.4,0.4,1.0);g.add(ck);popIn(ck,a+2.4,0.4);bobZ(z,a,d);"""))
SC["a_3"] = S_(Z + zbase('happy', 0, 1, """
tl.to(z.inner.rotation,{z:0.12,duration:0.7,yoyo:true,repeat:Math.max(3,Math.floor(d/0.7)),ease:'sine.inOut'},a+1.0);
tl.to(z.armL.rotation,{z:-2.5,duration:0.5,yoyo:true,repeat:Math.max(3,Math.floor(d/0.5))},a+1.0);tl.to(z.armR.rotation,{z:2.5,duration:0.5,yoyo:true,repeat:Math.max(3,Math.floor(d/0.5))},a+1.0);
const ht=heartM(0.45,0xD8503F);ht.position.set(2.5,2.0,0.8);g.add(ht);popIn(ht,a+2.0,0.4);
const cs=crossM(0x2E8C7E);cs.scale.setScalar(0.7);cs.position.set(-2.6,2.2,0.6);g.add(cs);popIn(cs,a+2.6,0.5);"""))

# --- Gicht ---
SC["g_0"] = S_("""const g=newScene(a,d,0.3);const j=S(1.5,0xF1E6D0,0.06);j.position.set(0,1.0,0);g.add(j);popIn(j,a+0.2,0.5);
[[-0.7,0.5],[0.6,1.1],[0.1,1.7],[-0.5,1.5],[0.7,0.4]].forEach((v,i)=>{const c=crystalM(0xFFFFFF);c.scale.setScalar(0.8);c.position.set(v[0],v[1],1.3);g.add(c);popIn(c,a+1.0+i*0.3,0.3);tl.to(c.rotation,{z:0.4,duration:0.8,yoyo:true,repeat:Math.max(2,Math.floor(d/0.8)),ease:'sine.inOut'},a+2.0)});
const z=zehi('smile');z.scale.setScalar(0.45);z.position.set(0,-2.3,0.5);g.add(z);popIn(z,a+0.6,0.5);bobZ(z,a,d);""")
SC["g_1"] = S_(Z + zbase('ouch', 0, 1, """
z.nail.visible=true;[[ -2.7,0.9],[2.7,1.2],[-2.5,-0.3],[2.6,-0.2]].forEach((v,i)=>{const f=flameM();f.position.set(v[0],v[1],0.8);g.add(f);popIn(f,a+0.9+i*0.25,0.3);tl.to(f.scale,{y:1.25,duration:0.3,yoyo:true,repeat:Math.max(5,Math.floor(d*3))},a+1.2+i*0.2)});
const rb=S(0.55,0xD8503F,0.07);rb.position.set(-0.55,-1.6,1.3);rb.scale.set(1.1,0.9,0.7);z.inner.add(rb);tl.to(rb.scale,{x:1.35,y:1.15,duration:0.5,yoyo:true,repeat:Math.max(3,Math.floor(d*2))},a+1.0);"""))
SC["g_2"] = S_(Z + zbase('smile', 0.6, 1, """
const no=new THREE.Group();no.add(TOR(0.8,0.14,0xD8503F,Math.PI*2,0.06));const br=B(1.6,0.28,0.2,0xD8503F,0.06);br.rotation.z=-Math.PI/4;no.add(br);no.position.set(-2.5,-1.2,1.2);g.add(no);popIn(no,a+0.9,0.5);
const hm=S(0.35,0xF0B58D,0.07);hm.position.set(-2.5,-1.2,0.9);g.add(hm);
const cs=crossM(0x2E8C7E);cs.position.set(-2.5,1.6,0.6);g.add(cs);popIn(cs,a+d*0.55,0.5);bobZ(z,a,d);"""))
SC["g_3"] = S_(Z + zbase('happy', 0.3, 0.95, """
const gl=glassM();gl.position.set(-2.6,-1.0,0.9);gl.scale.setScalar(1.2);g.add(gl);popIn(gl,a+0.8,0.4);
[[2.4,-1.4,0.4,0x7BB450],[2.9,-0.7,0.35,0x8CC95E],[2.2,-0.6,0.33,0x7BB450]].forEach((v,i)=>{const l=S(v[2],v[3],0.08);l.position.set(v[0],v[1],0.9);g.add(l);popIn(l,a+1.4+i*0.25,0.3)});
const ht=heartM(0.4,0xD8503F);ht.position.set(2.5,1.3,0.8);g.add(ht);popIn(ht,a+2.6,0.4);bobZ(z,a,d);"""))

# --- Rheuma ---
SC["r_0"] = S_("""const g=newScene(a,d,0.2);const j=S(1.3,0xF2A0A8,0.06);j.position.set(0,1.0,0);g.add(j);popIn(j,a+0.2,0.5);tl.to(j.scale,{x:1.15,y:1.15,z:1.15,duration:0.8,yoyo:true,repeat:Math.max(3,Math.floor(d/0.8)),ease:'sine.inOut'},a+1.0);
const b1=CAP(0.4,1.2,0xF1E6D0,0.06);b1.position.set(0,2.9,-0.3);g.add(b1);const b2=CAP(0.4,1.2,0xF1E6D0,0.06);b2.position.set(0,-0.9,-0.3);g.add(b2);
[[-2.2,2.0],[2.2,2.4],[2.4,0.2]].forEach((v,i)=>{const f=flameM();f.scale.setScalar(0.8);f.position.set(v[0],v[1],0.8);g.add(f);popIn(f,a+1.0+i*0.3,0.3)});
const z=zehi('worry');z.scale.setScalar(0.45);z.position.set(0,-2.4,0.5);g.add(z);popIn(z,a+0.6,0.5);bobZ(z,a,d);""")
SC["r_1"] = S_("""const g=newScene(a,d,-0.2);
[[-2.3,0],[0,0],[2.3,0]].forEach((v,i)=>{const z=zehi(i==1?'worry':'smile');z.scale.setScalar(0.6);z.position.set(v[0],-0.4,0.4);z.rotation.z=(i-1)*-0.28;g.add(z);popIn(z,a+0.2+i*0.25,0.5);bobZ(z,a+i*0.2,d)});
const st=starM(0.35,0xD8503F);st.position.set(0,2.6,0.8);g.add(st);popIn(st,a+1.6,0.4);tl.to(st.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+1.7);""")
SC["r_2"] = S_(Z + zbase('happy', 0.6, 1, """
const cu=cushionM();cu.position.set(-2.4,-1.6,0.8);cu.scale.setScalar(0.9);g.add(cu);slideIn(cu,a+0.6,-3,0,0.5);
const hd=new THREE.Group();hd.add(S(0.35,0xF0B58D,0.07));const fg=CAP(0.12,0.5,0xF0B58D,0.06);fg.position.y=0.4;hd.add(fg);hd.position.set(-2.4,0.2,1.2);g.add(hd);popIn(hd,a+1.6,0.4);tl.to(hd.position,{x:-1.7,duration:0.8,yoyo:true,repeat:Math.max(3,Math.floor(d/0.8)),ease:'sine.inOut'},a+2.0);
const ht=heartM(0.4,0xD8503F);ht.position.set(2.5,1.8,0.8);g.add(ht);popIn(ht,a+2.6,0.4);bobZ(z,a,d);"""))
SC["r_3"] = S_("""const g=newScene(a,d,-0.4);const z=zehi('happy');z.scale.setScalar(0.85);z.position.y=-0.9;g.add(z);popIn(z,a+0.1,0.6);
function disc(x){const dd=new THREE.Group();const c=CY(1.05,1.05,0.3,0xffffff,0.05);c.rotation.x=Math.PI/2;dd.add(c);dd.position.set(x,2.3,0.4);g.add(dd);return dd}
const d1=disc(-2.4),d2=disc(0),d3=disc(2.4);const c1=crossM(0x2E8C7E);c1.scale.setScalar(0.5);c1.position.z=0.3;d1.add(c1);const sh=shoeM();sh.scale.setScalar(0.38);sh.position.z=0.3;d2.add(sh);const hd=new THREE.Group();hd.add(S(0.3,0xF0B58D,0.07));const fg=CAP(0.1,0.4,0xF0B58D,0.06);fg.position.y=0.35;hd.add(fg);hd.position.z=0.3;d3.add(hd);
[d1,d2,d3].forEach((o,i)=>{popIn(o,a+0.5+i*0.8,0.5);tl.to(o.position,{y:2.45,duration:0.9,yoyo:true,repeat:Math.max(1,Math.floor(d/0.9)),ease:'sine.inOut'},a+1.2+i*0.2)});bobZ(z,a,d);""")

# --- Hygiene ---
SC["h_0"] = S_(Z + zbase('smile', 0, 1, """
const gv=glovesM();gv.position.set(-2.5,0.3,1.0);g.add(gv);popIn(gv,a+0.7,0.5);tl.to(gv.rotation,{z:0.25,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6)),ease:'sine.inOut'},a+1.5);
[[2.4,-0.9,0.3],[2.9,0.1,0.22],[2.3,0.9,0.26],[2.8,1.8,0.18]].forEach((v,i)=>{const b=S(v[2],0xDFF6FF,0.1);b.position.set(v[0],v[1],0.9);g.add(b);popIn(b,a+1.2+i*0.25,0.3);tl.to(b.position,{y:v[1]+0.8,duration:1.6,ease:'sine.inOut'},a+1.6+i*0.25)});
[[2.0,2.6],[-1.6,2.9]].forEach((v,i)=>{const s=starM(0.28,0xFFFFFF);s.position.set(v[0],v[1],1.0);g.add(s);popIn(s,a+2.4+i*0.3,0.4)});bobZ(z,a,d);"""))
SC["h_1"] = S_("""const g=newScene(a,d,0.1);
const tray=rbox(6.4,0.4,2.4,0.15,0xB9C7D4);tray.position.set(0,-0.8,0);tray.rotation.x=-0.5;g.add(tray);popIn(tray,a+0.2,0.5);
[[-2.2,-0.2],[-0.8,-0.1],[0.6,0],[2.0,0.1]].forEach((v,i)=>{const t=tool(i%2?0xE5E9ED:0xB9C7D4);t.position.set(v[0],v[1],0.4);g.add(t);popIn(t,a+0.5+i*0.15,0.3)});
[[-2.2,2.4,'1'],[0,2.4,'2'],[2.2,2.4,'3']].forEach((v,i)=>{const dsc=CY(0.8,0.8,0.25,0xffffff,0.05);dsc.rotation.x=Math.PI/2;dsc.position.set(v[0],v[1],0.6);g.add(dsc);const lb=label(v[2],1,1,'#2E8C7E',180);lb.position.set(v[0],v[1],0.8);g.add(lb);popIn(dsc,a+1.5+i*1.0,0.4);popIn(lb,a+1.5+i*1.0,0.4)});
const z=zehi('smile');z.scale.setScalar(0.45);z.position.set(0,-2.7,0.5);g.add(z);popIn(z,a+0.5,0.5);bobZ(z,a,d);""")
SC["h_2"] = S_("""const g=newScene(a,d,-0.1);const au=rbox(3.8,3.0,2.4,0.4,0xE8ECEF);au.position.set(0,0.6,0);g.add(au);popIn(au,a+0.2,0.5);
const dr=CY(1.0,1.0,0.3,0x8E9AA6,0.05);dr.rotation.x=Math.PI/2;dr.position.set(0,0.6,1.35);g.add(dr);const wd=CY(0.6,0.6,0.1,0x5BB8F0,0.05);wd.rotation.x=Math.PI/2;wd.position.set(0,0.6,1.55);g.add(wd);
const tm=label('134',1.4,0.7,'#2E8C7E',170);tm.position.set(0,-0.55,1.45);g.add(tm);
for(let i=0;i<5;i++){const p=steamM();p.position.set(-1.0+i*0.5,2.6,0.8);g.add(p);tl.fromTo(p.position,{y:2.4},{y:3.8,duration:1.6,ease:'sine.out',repeat:Math.max(1,Math.floor(d/1.6)),delay:i*0.3},a+1.0);tl.fromTo(p.scale,{x:0.5,y:0.5,z:0.5},{x:1.1,y:1.1,z:1.1,duration:1.6,repeat:Math.max(1,Math.floor(d/1.6)),delay:i*0.3},a+1.0)}
const z=zehi('smile');z.scale.setScalar(0.45);z.position.set(2.6,-2.5,0.5);g.add(z);popIn(z,a+0.6,0.5);bobZ(z,a,d);""")
SC["h_3"] = S_(Z + zbase('happy', -1.0, 0.9, """
const bg=bagM();bg.position.set(2.4,0.4,1.0);g.add(bg);popIn(bg,a+0.9,0.5);
[[-2.6,2.2],[0.6,3.0],[2.8,2.5],[-1.4,3.2]].forEach((v,i)=>{const s=starM(0.28+i*0.03,0xFFFFFF);s.position.set(v[0],v[1],1.0);g.add(s);popIn(s,a+1.6+i*0.25,0.4);tl.to(s.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+1.7)});
const gv=glovesM();gv.scale.setScalar(0.7);gv.position.set(2.4,-1.3,1.0);g.add(gv);popIn(gv,a+1.2,0.4);bobZ(z,a,d);"""))

# --- Beratung ---
SC["b_0"] = S_("""const g=newScene(a,d,-0.2);
const z1=zehi('smile');z1.scale.setScalar(0.62);z1.position.set(-2.0,-1.5,0.5);g.add(z1);popIn(z1,a+0.2,0.5);
const z2=zehi('happy');z2.scale.setScalar(0.62);z2.position.set(2.0,-1.5,0.5);g.add(z2);popIn(z2,a+0.5,0.5);
const b1=bubbleM('...');b1.position.set(-1.6,2.0,1.2);g.add(b1);popIn(b1,a+1.4,0.4);const b2=bubbleM('...');b2.position.set(1.6,1.4,1.2);g.add(b2);popIn(b2,a+2.4,0.4);
tl.to(b1.position,{y:2.15,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6))},a+1.9);tl.to(b2.position,{y:1.55,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6))},a+2.9);
bobZ(z1,a,d);bobZ(z2,a+0.3,d);""")
SC["b_1"] = S_(Z + zbase('smile', 0.5, 1, """
const cb=rbox(1.9,2.7,0.2,0.2,0xffffff);cb.position.set(-2.5,0.4,0.9);g.add(cb);popIn(cb,a+0.5,0.5);const cl=rbox(0.8,0.4,0.3,0.12,0xF4B942);cl.position.set(-2.5,1.8,1.0);g.add(cl);
for(let k=0;k<3;k++){const ln=B(1.1,0.12,0.06,0xB9C7D4,0.02);ln.position.set(-2.5,0.9-k*0.6,1.05);g.add(ln)}
[[-0.9,3.0,0.9],[0.9,3.2,1.1],[2.6,2.4,0.8]].forEach((v,i)=>{const q=label('?',1,1,'#2E8C7E',230);q.scale.setScalar(v[2]);q.position.set(v[0],v[1],1.2);g.add(q);popIn(q,a+1.2+i*0.4,0.4);tl.to(q.position,{y:v[1]+0.3,duration:0.6,yoyo:true,repeat:Math.max(3,Math.floor(d/0.6))},a+1.8+i*0.2)});bobZ(z,a,d);"""))
SC["b_2"] = S_(Z + zbase('happy', 0, 1, """
const bb=bubbleM('Aha');bb.position.set(-2.0,2.6,1.2);g.add(bb);popIn(bb,a+1.0,0.4);
const ear=S(0.5,0xF0B58D,0.07);ear.scale.set(0.7,1,0.4);ear.position.set(2.6,0.7,1.0);g.add(ear);popIn(ear,a+0.9,0.4);const inner=S(0.3,0xE8908A,0.05);inner.scale.set(0.6,0.8,0.4);inner.position.set(2.6,0.7,1.25);g.add(inner);
[[3.3,1.6],[3.4,0.7]].forEach((v,i)=>{const w=TOR(0.35+i*0.2,0.05,0x2F9BFF,Math.PI*0.6,0.03);w.position.set(v[0]-0.6,v[1]-0.3,1.0);w.rotation.z=-0.3;g.add(w);popIn(w,a+1.8+i*0.3,0.3)});
tl.to(z.armR.rotation,{z:2.2,duration:0.4,yoyo:true,repeat:5},a+1.5);bobZ(z,a,d);"""))
SC["b_3"] = S_(Z + zbase('happy', 0.8, 0.95, """
const hs=new THREE.Group();const bx=rbox(2.3,1.5,0.8,0.15,0xF2D9B5);hs.add(bx);const rf=part(new THREE.ConeGeometry(1.5,1.0,4),0xD8503F,0.06);rf.position.y=1.2;rf.rotation.y=Math.PI/4;hs.add(rf);hs.position.set(-2.4,-0.8,0.8);hs.scale.setScalar(0.85);g.add(hs);popIn(hs,a+0.7,0.5);
const ht=heartM(0.5,0xD8503F);ht.position.set(-2.4,-0.8,1.4);g.add(ht);popIn(ht,a+1.4,0.4);tl.to(ht.scale,{x:1.2,y:1.2,duration:0.5,yoyo:true,repeat:Math.max(3,Math.floor(d/0.5))},a+1.9);
const ck=clockM();ck.position.set(-2.4,2.3,0.8);ck.scale.setScalar(0.8);g.add(ck);popIn(ck,a+2.2,0.4);bobZ(z,a,d);"""))

HINT = "Allgemeine Information, keine Diagnose und kein Ersatz für ärztlichen Rat · Mit KI erstellt (Stimme und Grafik)"
BASE = dict(endlabel="Podologie Praxis", brand="wohlGefühl", kenn=HINT, glow="#F2C25B")

def R(slug, title, tag, bg, acc, scenes):
    d = dict(BASE); d.update(slug=slug, title=title, tag=tag, bg=bg, acc=acc, scenes=scenes); return d

REELS6 = [
 R("reel-9-pavk", "Was ist eine PAVK?", "Durchblutung der Beine", ("#FBE5E2", "#F3C3BD"), "#B5362B", [
  ("p_0", "Was ist eine PAVK?", [CARD("Die PAVK ist eine Durchblutungsstörung in den Beinen.", "Die Peh Ah Fau Kah ist eine Durchblutungsstörung in den Beinen."), CARD("Die Blutgefäße sind verengt. So kommt weniger Blut in die Füße.")]),
  ("p_1", "Mögliche Anzeichen", [CARD("Kalte Füße, blasse Haut und Schmerzen beim Gehen können Hinweise sein."), CARD("Auch kleine Wunden heilen manchmal schlecht.")]),
  ("p_2", "Was ich bei dir sehe", [CARD("Ich schaue bei jeder Behandlung auf Haut, Nägel und Wärme der Füße."), CARD("Fällt mir etwas auf, schicke ich dich zur Ärztin oder zum Arzt.")]),
  ("p_3", "Was du tun kannst", [CARD("Bewegung, ein gesunder Lebensstil und ein täglicher Blick auf die Füße helfen."), CARD("Eine ärztliche Untersuchung ersetzt das nicht.")]),
  ("end", "", [CARD("Hast du Fragen? Ruf an oder schreib mir.")])]),
 R("reel-10-cvi", "Was ist eine CVI?", "Venen und Beine", ("#E3EEF8", "#BFD6EC"), "#2E6FA3", [
  ("v_0", "Was ist eine CVI?", [CARD("CVI heißt chronisch venöse Insuffizienz.", "Zeh Fau I heißt chronisch venöse Insuffizienz."), CARD("Die Venenklappen schließen nicht richtig. Das Blut staut sich in den Beinen.")]),
  ("v_1", "Mögliche Anzeichen", [CARD("Schwere Beine, Schwellungen am Abend und Hautveränderungen können dazugehören."), CARD("Kleine Verletzungen heilen oft langsamer.")]),
  ("v_2", "Was dabei hilft", [CARD("Ärztinnen und Ärzte verordnen oft Kompressionsstrümpfe."), CARD("Ich pflege die Haut an den Füßen und achte auf Druckstellen.")]),
  ("v_3", "Gut für die Beine", [CARD("Beine zwischendurch hochlegen und sich viel bewegen kann guttun."), CARD("Bei neuen Beschwerden oder einer offenen Stelle bitte ärztlich abklären lassen.")]),
  ("end", "", [CARD("Ich berate dich gern in der Praxis.")])]),
 R("reel-11-copd", "Was ist eine COPD?", "Lunge und Behandlung", ("#E5EEF2", "#C2D7E0"), "#1F6F80", [
  ("c_0", "Was ist eine COPD?", [CARD("COPD ist eine chronische Lungenerkrankung.", "Zeh Oh Peh Deh ist eine chronische Lungenerkrankung."), CARD("Die Atemwege sind dauerhaft verengt. Das Atmen fällt schwerer.")]),
  ("c_1", "Mögliche Anzeichen", [CARD("Husten, Atemnot bei Belastung und schnelles Ermüden sind typisch."), CARD("Das Wissen darüber hilft mir bei der Behandlung.")]),
  ("c_2", "Behandlung im Sitzen", [CARD("Wer schlecht Luft bekommt, behandle ich im Sitzen mit erhöhtem Oberkörper."), CARD("Flach liegen ist oft unangenehm.")]),
  ("c_3", "Mit Zeit und Pausen", [CARD("Sag mir einfach, wenn du eine Pause brauchst."), CARD("Wir arbeiten in deinem Tempo.")]),
  ("end", "", [CARD("Sprich mich gern vorab an. Ich plane die Zeit ein.")])]),
 R("reel-12-arthrose", "Arthrose in den Füßen", "Gelenke und Füße", ("#F5EBD9", "#EAD3A9"), "#9A6A1C", [
  ("a_0", "Arthrose in den Füßen", [CARD("Bei Arthrose nutzt sich der Knorpel im Gelenk ab."), CARD("Die Knochenenden reiben dann mehr aufeinander.")]),
  ("a_1", "Der große Zeh", [CARD("Oft betroffen ist das Gelenk am großen Zeh."), CARD("Es kann steif werden und beim Abrollen wehtun.")]),
  ("a_2", "Was helfen kann", [CARD("Bequeme Schuhe mit genug Platz entlasten die Gelenke."), CARD("Orthopädinnen und Orthopäden verordnen manchmal Einlagen oder Schuhrollen.")]),
  ("a_3", "In Bewegung bleiben", [CARD("Sanfte Bewegung hält die Gelenke beweglich."), CARD("Bei Schmerzen klärt die Ärztin oder der Arzt die Ursache.")]),
  ("end", "", [CARD("Ich schaue mir deine Füße gern genau an.")])]),
 R("reel-13-gicht", "Gicht im Großzeh", "Gelenk am großen Zeh", ("#FBE8E3", "#F2C5BA"), "#B5362B", [
  ("g_0", "Was ist Gicht?", [CARD("Bei Gicht ist zu viel Harnsäure im Blut."), CARD("Daraus können sich kleine Kristalle im Gelenk bilden.")]),
  ("g_1", "Der Gichtanfall", [CARD("Oft trifft es das Gelenk am großen Zeh."), CARD("Es wird plötzlich rot, heiß, geschwollen und sehr schmerzhaft.")]),
  ("g_2", "Was tun?", [CARD("Bitte nicht selbst herumdrücken oder massieren."), CARD("Geh zur Ärztin oder zum Arzt, die Behandlung ist ärztliche Sache.")]),
  ("g_3", "Gut zu wissen", [CARD("Viel trinken und die Ernährung zu beachten, kann vorbeugen."), CARD("Ich pflege deine Füße und achte auf Druckstellen.")]),
  ("end", "", [CARD("Fragen zu deinen Füßen? Komm vorbei.")])]),
 R("reel-14-rheuma", "Rheuma und Füße", "Entzündliche Gelenke", ("#EFE7F5", "#D8C9E8"), "#6A3E94", [
  ("r_0", "Was ist Rheuma?", [CARD("Rheuma ist der Oberbegriff für viele Gelenk- und Entzündungserkrankungen."), CARD("Die Gelenke können schmerzen, anschwellen und steif werden.")]),
  ("r_1", "Auch die Füße", [CARD("An den Füßen können sich Zehen verformen."), CARD("Dadurch entstehen leichter Druckstellen.")]),
  ("r_2", "Sanft behandeln", [CARD("Ich behandle besonders vorsichtig und polstere Druckstellen ab."), CARD("Manche Medikamente machen die Haut empfindlicher. Das sagst du mir bitte.")]),
  ("r_3", "Gemeinsam im Team", [CARD("Ärztin, Orthopädie und Podologie arbeiten zusammen."), CARD("So bekommst du die Hilfe, die zu dir passt.")]),
  ("end", "", [CARD("Ruf an und wir finden einen passenden Termin.")])]),
 R("reel-15-hygiene", "Hygiene in der Praxis", "So arbeite ich sicher", ("#E2F2EE", "#BDE0D7"), "#1F7A6B", [
  ("h_0", "Saubere Hände", [CARD("Vor jeder Behandlung desinfiziere ich meine Hände."), CARD("Ich trage Handschuhe und wechsle sie nach jeder Behandlung.")]),
  ("h_1", "Drei Schritte", [CARD("Benutzte Instrumente werden erst gereinigt."), CARD("Danach werden sie desinfiziert und verpackt.")]),
  ("h_2", "Heißer Dampf", [CARD("Zum Schluss werden sie im Sterilisator mit heißem Dampf keimfrei gemacht."), CARD("Das Gerät wird regelmäßig geprüft.")]),
  ("h_3", "Sauber und sicher", [CARD("Flächen und Liege werden nach jeder Behandlung desinfiziert."), CARD("Das ist mir für dich sehr wichtig.")]),
  ("end", "", [CARD("Komm vorbei. Bei mir bist du in guten Händen.")])]),
 R("reel-16-beratung", "Gute Beratung", "Reden hilft", ("#FBEFD9", "#F4D9A5"), "#9A6A1C", [
  ("b_0", "Reden gehört dazu", [CARD("Für mich gehört Gespräch zu jeder Behandlung."), CARD("Wir sprechen, bevor ich anfange, und währenddessen.")]),
  ("b_1", "Ich frage nach", [CARD("Ich frage nach Beschwerden, Erkrankungen und Medikamenten."), CARD("Dein Befinden ist wichtig für die Behandlung.")]),
  ("b_2", "Ich erkläre", [CARD("Ich sage dir, was ich tue und warum."), CARD("Wenn etwas wehtut, sag es sofort. Ich höre dir zu.")]),
  ("b_3", "Tipps für zu Hause", [CARD("Zum Schluss gebe ich dir einfache Tipps für die Pflege zu Hause."), CARD("Bei Warnzeichen empfehle ich dir die Ärztin oder den Arzt.")]),
  ("end", "", [CARD("Ich freue mich auf dich. Ruf an oder schreib mir.")])]),
]

if __name__ == "__main__":
    c3.LIB = c3.LIB + PROPS
    which = sys.argv[1:] or [r["slug"] for r in REELS6]
    for r in REELS6:
        if r["slug"] in which: print(r["slug"], *c3.build(r), flush=True)
