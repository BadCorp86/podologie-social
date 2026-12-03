import sys
sys.path.insert(0, "/home/claude/om")
import c3d_build as c3
from c3d_build import bub, SC

DEV = r"""
function screenTex(mode){const cv=document.createElement('canvas');cv.width=768;cv.height=288;const x=cv.getContext('2d');
 x.fillStyle='#0d0d10';x.fillRect(0,0,768,288);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';
 if(mode==='num'){x.font='700 150px sans-serif';x.fillText('10',384,130);x.font='700 90px sans-serif';x.fillText('–',90,130);x.fillText('+',678,130);x.fillRect(80,235,420,10);}
 else{for(let i=0;i<4;i++){const px=24+i*180;x.fillStyle=i==2?'#fff':'#26262c';x.fillRect(px,36,164,190);x.fillStyle=i==2?'#0d0d10':'#fff';x.font='700 78px sans-serif';x.fillText(i==2?'10':'29',px+82,140);x.fillStyle='#7BC4B8';x.fillRect(px+22,66,120,10);}
  x.fillStyle='#fff';x.font='700 90px sans-serif';x.fillText('+',736-10,130);}
 const t=new THREE.CanvasTexture(cv);return t;}
function device(){const d=new THREE.Group();
 const body=rbox(4.4,1.45,3.0,0.38,0xFFFFFF);body.position.y=-0.35;d.add(body);
 const base=rbox(4.0,0.5,2.7,0.25,0x3A3A40);base.position.y=-1.2;d.add(base);
 const top=rbox(4.5,0.45,3.1,0.3,0x2A2A30);top.position.y=0.55;d.add(top);
 const sc=rbox(3.3,1.15,0.16,0.18,0x15151A);sc.position.set(0,-0.45,1.55);d.add(sc);
 const mk=m=>{const p=new THREE.Mesh(new THREE.PlaneGeometry(3.0,1.0),new THREE.MeshBasicMaterial({map:screenTex(m)}));p.position.set(0,-0.45,1.82);return p};
 d.sNum=mk('num');d.sProf=mk('prof');d.sProf.visible=false;d.add(d.sNum,d.sProf);
 const hp=new THREE.Group();const pen=CAP(0.13,2.6,0xFFFFFF,0.05);pen.rotation.z=Math.PI/2;hp.add(pen);
 const ring=CY(0.15,0.15,0.18,0x2F9BFF,0.05);ring.rotation.z=Math.PI/2;ring.position.x=-0.2;hp.add(ring);
 const bit=CY(0.045,0.045,0.35,0xB9C7D4,0.04);bit.rotation.z=Math.PI/2;bit.position.x=-1.55;hp.add(bit);d.bit=bit;
 hp.position.set(-1.4,-1.7,2.2);hp.rotation.z=0.12;d.add(hp);d.hp=hp;
 const hose=part(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0.4,-1.0,1.7),new THREE.Vector3(1.4,-1.5,2.6),new THREE.Vector3(0.6,-1.95,3.0),new THREE.Vector3(-0.4,-1.8,2.6),new THREE.Vector3(-0.5,-1.72,2.3)]),60,0.13,10,false),0xFFFFFF,0.05);d.add(hose);
 return d;}
"""

SC["r5_0"] = (DEV + """
const g=newScene(a,d,-0.1);const dv=device();dv.scale.setScalar(0.85);dv.position.set(1.2,-0.6,0);dv.rotation.y=-0.3;g.add(dv);popIn(dv,a+0.2,0.6);
const z=zehi('smile');z.scale.setScalar(0.55);z.position.set(-2.4,-1.6,0.5);g.add(z);popIn(z,a+0.4,0.5);
tl.to(dv.position,{x:1.26,duration:0.05,yoyo:true,repeat:Math.max(20,Math.floor(d*12))},a+1.0);
[0,1,2].forEach(i=>{const w=TOR(0.9+i*0.45,0.05,0x2F9BFF,Math.PI*0.7,0.03);w.position.set(1.2,1.0,1.0);w.rotation.z=Math.PI*0.15;g.add(w);popIn(w,a+1.2+i*0.35,0.3);tl.to(w.scale,{x:1.15,y:1.15,duration:0.5,yoyo:true,repeat:Math.max(3,Math.floor(d/0.5))},a+1.6+i*0.2)});
tl.to(z.armR.rotation,{z:2.4,duration:0.3,yoyo:true,repeat:5},a+2.0);bobZ(z,a,d);
""", "", "")
SC["r5_1"] = (DEV + """
const g=newScene(a,d,0.0);const dv=device();dv.position.set(0.3,0.2,0);dv.rotation.set(0.12,-0.35,0);g.add(dv);popIn(dv,a+0.2,0.7);
const z=zehi('happy');z.scale.setScalar(0.5);z.position.set(-2.6,-1.9,1.2);g.add(z);popIn(z,a+0.6,0.5);
tl.to(dv.rotation,{y:0.2,duration:2.5,ease:'sine.inOut',yoyo:true,repeat:Math.max(1,Math.floor(d/2.5))},a+1.0);
[[2.5,2.2,0.34],[-2.3,2.6,0.26]].forEach((v,i)=>{const s=starM(v[2],0xF4B942);s.position.set(v[0],v[1],1.0);g.add(s);popIn(s,a+1.2+i*0.2,0.4);tl.to(s.rotation,{y:6.28,duration:Math.max(2,d),ease:'none'},a+1.2)});
tl.to(z.armR.rotation,{z:2.5,duration:0.35,yoyo:true,repeat:7},a+1.5);bobZ(z,a,d);
""", "", "")
SC["r5_2"] = (DEV + """
const g=newScene(a,d,-0.1);const z=zehi('smile');z.position.x=0.5;g.add(z);g.add(shadowBlob(1.8));popIn(z,a+0.1,0.6);
const bumps=[];[[-0.5,-1.15],[0.0,-1.3],[0.5,-1.15],[-0.25,-0.95],[0.3,-0.95]].forEach((v,i)=>{const b=S(0.17,0xC9A07A,0.06);b.position.set(v[0],v[1],1.25);z.inner.add(b);bumps.push(b)});
const hp=new THREE.Group();const pen=CAP(0.2,3.0,0xFFFFFF,0.06);pen.rotation.z=Math.PI/2;hp.add(pen);const ring=CY(0.22,0.22,0.22,0x2F9BFF,0.05);ring.rotation.z=Math.PI/2;ring.position.x=-0.3;hp.add(ring);
const bit=CY(0.08,0.08,0.45,0xB9C7D4,0.05);bit.rotation.z=Math.PI/2;bit.position.x=-1.75;hp.add(bit);hp.position.set(-3.8,-2.2,2.2);hp.rotation.z=-0.35;g.add(hp);
slideIn(hp,a+0.5,-1,0,0.5);tl.to(hp.position,{x:-1.3,y:-1.75,duration:0.9,ease:'power2.out'},a+1.2);
tl.to(hp.position,{x:-1.0,duration:0.28,yoyo:true,repeat:Math.max(6,Math.floor(d*3)),ease:'sine.inOut'},a+2.3);
tl.to(bit.rotation,{x:60,duration:Math.max(4,d),ease:'none'},a+1.2);
bumps.forEach((b,i)=>tl.to(b.scale,{x:0.001,y:0.001,z:0.001,duration:0.5},a+3.0+i*0.5));
[[-1.8,-0.6],[-1.5,-1.4]].forEach((v,i)=>{const sp=starM(0.18,0xFFFFFF);sp.position.set(v[0],v[1],1.6);g.add(sp);popIn(sp,a+2.6+i*0.3,0.3)});
bobZ(z,a,d);
""", "", "")
SC["r5_3"] = (DEV + """
const g=newScene(a,d,-0.2);const dv=device();dv.scale.setScalar(1.0);dv.position.set(0,0.3,0);dv.rotation.set(0.05,-0.12,0);g.add(dv);popIn(dv,a+0.2,0.6);
dv.sNum.visible=true;tl.set(dv.sNum,{visible:false},a+d*0.5);tl.set(dv.sProf,{visible:true},a+d*0.5);
const hand=new THREE.Group();hand.add(S(0.3,0xF0B58D,0.07));const fg=CAP(0.12,0.5,0xF0B58D,0.06);fg.position.y=0.4;hand.add(fg);hand.position.set(2.8,-1.6,3.9);hand.rotation.z=0.4;dv.add(hand);
slideIn(hand,a+1.0,1.5,-1.5,0.5);tl.to(hand.position,{x:1.35,y:-0.45,duration:0.6,ease:'power2.out'},a+1.6);
tl.to(hand.position,{y:-0.5,duration:0.2,yoyo:true,repeat:3},a+2.4);
const rp=TOR(0.2,0.03,0x2F9BFF,Math.PI*2,0.02);rp.position.set(1.35,-0.45,1.95);dv.add(rp);popIn(rp,a+2.4,0.2);tl.to(rp.scale,{x:2.2,y:2.2,duration:0.6,repeat:Math.max(2,Math.floor(d/0.8))},a+2.5);
""", "", "")
SC["r5_4"] = (DEV + """
const g=newScene(a,d,-0.2);const dv=device();dv.scale.setScalar(0.75);dv.position.set(1.4,-0.7,0);dv.rotation.y=-0.3;g.add(dv);popIn(dv,a+0.2,0.6);
const z=zehi('happy');z.scale.setScalar(0.62);z.position.set(-2.1,-1.5,0.5);g.add(z);g.add(shadowBlob(1.2));popIn(z,a+0.1,0.6);
[[0.5,2.2,0.34],[1.9,2.9,0.28],[-0.3,3.3,0.24],[2.9,2.3,0.22]].forEach((v,i)=>{const h=heartM(v[2],0xE0573F);h.position.set(v[0],v[1],1.0);g.add(h);popIn(h,a+1.0+i*0.3,0.4);tl.to(h.position,{y:v[1]+0.5,duration:1.6,yoyo:true,repeat:Math.max(1,Math.floor(d/1.6)),ease:'sine.inOut'},a+1.4+i*0.3)});
tl.to(z.armL.rotation,{z:-2.5,duration:0.4,yoyo:true,repeat:7},a+2.0);bobZ(z,a,d);
""", "", "")

R = dict(slug="reel-5-nova-pro", title="Mein Lieblingsgerät", tag="RUCK Nova Pro", bg=("#E3F1EE", "#BFE0D8"), acc="#1F7A6B", glow="#F2C25B", brand="RUCK Nova Pro",
 scenes=[("r5_0","Was brummt denn da?",[("Hörst du das Brummen?",)*2,("Das ist mein Lieblingsgerät in der Praxis.",)*2]),
         ("r5_1","Das RUCK Nova Pro",[("Es heißt Nova Pro, von der Firma Ruck.",)*2,("Und es ist ganz leicht zu bedienen.",)*2]),
         ("r5_2","Sanft statt kratzen",[("Am Gerät hängt ein Handstück mit einem kleinen Aufsatz.",)*2,("Der dreht sich und trägt Hornhaut ab. Schicht für Schicht, ganz sanft.",)*2]),
         ("r5_3","Alles auf dem Touchscreen",[("Hier stelle ich das Tempo ein.",)*2,("Und ich kann Profile speichern.",)*2]),
         ("r5_4","Leise und gut zu führen",[("Das Gerät ist leise und gut zu führen.",)*2,("Darum arbeite ich so gern damit.",)*2]),
         ("end","",[("Komm vorbei und spür den Unterschied.",)*2])])
print(c3.build(R))
