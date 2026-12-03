// ---- 3D-Cartoon-Bibliothek (three.js r160, Toon-Shading + Tusche-Kontur) ----
const PXU = 149;
const renderer = new THREE.WebGLRenderer({antialias: true, alpha: true, preserveDrawingBuffer: true});
renderer.setSize(1080, 1920); renderer.setPixelRatio(1);
document.getElementById('gl').appendChild(renderer.domElement);
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(30, 1080/1920, 0.1, 100);
cam.position.set(0, -0.2, 24); cam.lookAt(0, -0.2, 0);
scene.add(new THREE.HemisphereLight(0xffffff, 0xf6d9bd, 1.35));
const dl = new THREE.DirectionalLight(0xffffff, 1.5); dl.position.set(4, 7, 9); scene.add(dl);
const grad = (() => { const c = document.createElement('canvas'); c.width = 3; c.height = 1; const x = c.getContext('2d');
  ['#bdbdbd', '#e9e9e9', '#ffffff'].forEach((col, i) => { x.fillStyle = col; x.fillRect(i, 0, 1, 1); });
  const t = new THREE.CanvasTexture(c); t.minFilter = t.magFilter = THREE.NearestFilter; return t; })();
const INKC = 0x4a2f22;
const toon = (c, o) => new THREE.MeshToonMaterial(Object.assign({color: c, gradientMap: grad}, o || {}));
const inkMat = new THREE.MeshBasicMaterial({color: INKC, side: THREE.BackSide});
function part(geo, col, th, o) {
  const g = new THREE.Group(); g.add(new THREE.Mesh(geo, toon(col, o)));
  const h = new THREE.Mesh(geo, inkMat); h.scale.setScalar(1 + (th || 0.05)); g.add(h); return g;
}
const basic = (c, o) => new THREE.MeshBasicMaterial(Object.assign({color: c}, o || {}));
const S = (r, col, th) => part(new THREE.SphereGeometry(r, 28, 20), col, th);
const B = (w, h, d, col, th) => part(new THREE.BoxGeometry(w, h, d, 1, 1, 1), col, th);
const CY = (rt, rb, h, col, th) => part(new THREE.CylinderGeometry(rt, rb, h, 28), col, th);
const CAP = (r, l, col, th) => part(new THREE.CapsuleGeometry(r, l, 8, 20), col, th);
const TOR = (R, r, col, arc, th) => part(new THREE.TorusGeometry(R, r, 12, 32, arc || Math.PI * 2), col, th);
function rbox(w, h, d, rad, col, th) {
  const s = new THREE.Shape(); const x = -w/2, y = -h/2;
  s.moveTo(x + rad, y); s.lineTo(x + w - rad, y); s.quadraticCurveTo(x + w, y, x + w, y + rad);
  s.lineTo(x + w, y + h - rad); s.quadraticCurveTo(x + w, y + h, x + w - rad, y + h);
  s.lineTo(x + rad, y + h); s.quadraticCurveTo(x, y + h, x, y + h - rad);
  s.lineTo(x, y + rad); s.quadraticCurveTo(x, y, x + rad, y);
  const geo = new THREE.ExtrudeGeometry(s, {depth: d, bevelEnabled: true, bevelSize: 0.06, bevelThickness: 0.06, bevelSegments: 3});
  geo.translate(0, 0, -d/2); return part(geo, col, th || 0.03);
}
function starM(r, col) {
  const s = new THREE.Shape();
  for (let k = 0; k < 10; k++) { const rr = k % 2 ? r * 0.45 : r, a = Math.PI/2 + k * Math.PI/5;
    const x = rr * Math.cos(a), y = rr * Math.sin(a); k ? s.lineTo(x, y) : s.moveTo(x, y); }
  s.closePath();
  const geo = new THREE.ExtrudeGeometry(s, {depth: 0.16, bevelEnabled: true, bevelSize: 0.05, bevelThickness: 0.05, bevelSegments: 2});
  geo.center(); return part(geo, col, 0.06);
}
function heartM(sz, col) {
  const s = new THREE.Shape();
  s.moveTo(0, -1); s.bezierCurveTo(-1.6, 0.1, -1.1, 1.3, 0, 0.55); s.bezierCurveTo(1.1, 1.3, 1.6, 0.1, 0, -1);
  const geo = new THREE.ExtrudeGeometry(s, {depth: 0.5, bevelEnabled: true, bevelSize: 0.12, bevelThickness: 0.12, bevelSegments: 4});
  geo.center(); const m = part(geo, col, 0.04); m.scale.setScalar(sz); return m;
}
function zigzag(col, n, w, h, rad) {
  const pts = []; for (let k = 0; k <= n; k++) pts.push(new THREE.Vector3(k * w, (k % 2 ? h : 0), 0));
  const geo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0.05), 40, rad, 8, false);
  geo.center(); return part(geo, col, 0.2);
}
function checkM() {
  const g = new THREE.Group(); const d = CY(0.5, 0.5, 0.2, 0x2E8C7E, 0.06); d.rotation.x = Math.PI/2; g.add(d);
  const a = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, 0.28, 4, 8), basic(0xffffff)); a.rotation.z = 0.8; a.position.set(-0.14, -0.03, 0.14); g.add(a);
  const b = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, 0.5, 4, 8), basic(0xffffff)); b.rotation.z = -0.75; b.position.set(0.1, 0.04, 0.14); g.add(b); return g;
}
function shadowBlob(r) {
  const m = new THREE.Mesh(new THREE.CircleGeometry(r, 32), basic(0x000000, {transparent: true, opacity: 0.13}));
  m.rotation.x = -Math.PI/2; m.position.y = -2.3; m.scale.set(1, 1, 0.45); return m;
}
// ---- Maskottchen Zehi ----
function zehi(mood, nailCol) {
  const z = new THREE.Group(); const inner = new THREE.Group(); z.add(inner); z.inner = inner;
  const SK = 0xF7C9A4;
  inner.add(CAP(1.2, 1.5, SK, 0.045));
  const nail = S(0.8, nailCol || 0xFFF1E4, 0.07); nail.scale.set(1, 0.68, 0.38); nail.position.set(0, 1.5, 0.93); nail.rotation.x = -0.45; inner.add(nail); z.nail = nail;
  const eyes = new THREE.Group(); eyes.position.set(0, 0.55, 1.08); inner.add(eyes); z.eyes = eyes;
  const dark = basic(INKC);
  function bar(x, y, rz, len) { const b = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, len, 4, 8), dark); b.position.set(x, y, 0); b.rotation.z = rz; return b; }
  if (mood === 'ouch') {
    eyes.add(bar(-0.5, 0.1, 0.9, 0.3), bar(-0.5, -0.1, -0.9, 0.3), bar(0.5, 0.1, -0.9, 0.3), bar(0.5, -0.1, 0.9, 0.3));
  } else if (mood === 'happy') {
    [-0.5, 0.5].forEach(x => { const t = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.06, 8, 16, Math.PI), dark); t.position.set(x, -0.05, 0.02); eyes.add(t); });
  } else {
    [-0.5, 0.5].forEach(x => {
      const w = new THREE.Mesh(new THREE.SphereGeometry(0.3, 24, 18), basic(0xffffff)); w.scale.set(0.95, 1.2, 0.45); eyes.add(w); w.position.x = x;
      const wo = new THREE.Mesh(new THREE.SphereGeometry(0.3, 24, 18), inkMat); wo.scale.set(1.0, 1.26, 0.5); wo.position.x = x; wo.scale.multiplyScalar(1.06); eyes.add(wo);
      const p = new THREE.Mesh(new THREE.SphereGeometry(0.13, 16, 12), dark); p.position.set(x + 0.05, 0, 0.16); eyes.add(p);
      const hl = new THREE.Mesh(new THREE.SphereGeometry(0.045, 8, 6), basic(0xffffff)); hl.position.set(x + 0.09, 0.06, 0.26); eyes.add(hl);
    });
    if (mood === 'worry') { eyes.add(bar(-0.5, 0.52, 0.35, 0.3), bar(0.5, 0.52, -0.35, 0.3)); }
  }
  const mouth = new THREE.Group(); mouth.position.set(0, 0.12, 1.16); inner.add(mouth);
  if (mood === 'ouch') { const m = new THREE.Mesh(new THREE.SphereGeometry(0.27, 20, 14), basic(0x7A2E2E)); m.scale.set(0.9, 1.15, 0.3); m.position.y = -0.1; mouth.add(m); }
  else if (mood === 'happy') {
    const m = new THREE.Mesh(new THREE.CircleGeometry(0.42, 28, Math.PI, Math.PI), basic(0x7A2E2E)); mouth.add(m);
    const t = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 8), basic(0xE7777A)); t.scale.set(1, 0.6, 0.2); t.position.set(0, -0.26, 0.02); mouth.add(t);
    const lip = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.045, 8, 28, Math.PI), dark); lip.rotation.z = Math.PI; lip.position.z = 0.01; mouth.add(lip);
  } else if (mood === 'worry') { const m = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.055, 8, 20, Math.PI), dark); m.position.y = -0.1; mouth.add(m); }
  else if (mood === 'flat') { const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.05, 0.5, 4, 8), dark); m.rotation.z = Math.PI/2; m.position.y = -0.1; mouth.add(m); }
  else { const m = new THREE.Mesh(new THREE.TorusGeometry(0.36, 0.06, 8, 24, Math.PI), dark); m.rotation.z = Math.PI; m.position.y = 0.12; mouth.add(m); }
  [-0.82, 0.82].forEach(x => { const c = new THREE.Mesh(new THREE.SphereGeometry(0.2, 16, 12), basic(0xF29B8C, {transparent: true, opacity: 0.8})); c.scale.set(1, 0.8, 0.3); c.position.set(x, 0.18, 0.86); c.rotation.y = x * 0.5; inner.add(c); });
  function arm(sx) { const p = new THREE.Group(); p.position.set(sx * 1.25, 0.25, 0.05);
    const a = CAP(0.17, 0.75, SK, 0.07); a.position.y = -0.62; p.add(a);
    const h = S(0.26, SK, 0.1); h.position.y = -1.18; p.add(h); p.rotation.z = sx * 0.55; inner.add(p); return p; }
  z.armL = arm(-1); z.armR = arm(1);
  [-0.62, 0.62].forEach(x => { const s = S(0.62, 0x2E6FA3, 0.06); s.scale.set(1, 0.55, 1.3); s.position.set(x, -1.95, 0.35); inner.add(s); });
  z.mood = mood; return z;
}
const blink = (z, t) => { tl.to(z.eyes.scale, {y: 0.08, duration: 0.07, yoyo: true, repeat: 1}, t); };
const bobZ = (z, a, d) => { tl.to(z.inner.position, {y: 0.14, duration: 1.0, yoyo: true, repeat: Math.max(1, Math.floor(d)), ease: 'sine.inOut'}, a + 0.7); blink(z, a + 2.1); blink(z, a + 4.6);
  tl.to(z.inner.rotation, {y: 0.18, duration: 1.7, yoyo: true, repeat: Math.max(1, Math.floor(d / 1.7)), ease: 'sine.inOut'}, a + 0.5); };
const popIn = (obj, t, dur) => { tl.from(obj.scale, {x: 0.001, y: 0.001, z: 0.001, duration: dur || 0.5, ease: 'back.out(2)'}, t); };
const slideIn = (obj, t, dx, dy, dur) => { tl.from(obj.position, {x: obj.position.x + dx, y: obj.position.y + dy, duration: dur || 0.6, ease: 'power3.out'}, t); };
const spin = (obj, t, d, speed) => { tl.to(obj.rotation, {y: (speed || 6), duration: d, ease: 'none'}, t); };
const scenes = []; // {g, a, d}
function newScene(a, d, y) { const g = new THREE.Group(); g.position.y = y || 0; scene.add(g); scenes.push({g, a, d}); return g; }
function HP(id, t, dur) { tl.from('#' + id, {scale: 0, opacity: 0, duration: dur || 0.45, ease: 'back.out(2)'}, t); }
function render() {
  const t = tl.time();
  scenes.forEach(s => { s.g.visible = t >= s.a - 0.001 && t < s.a + s.d; });
  renderer.render(scene, cam);
}
