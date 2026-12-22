// Previs stage: world, water, shots, effects, deterministic clock. A segment module supplies {dur, fighters, shots, fx, build}.
import * as THREE from 'three';
import { pchip } from './rig.js';
export const W = 1280, H = 720, FPS = 24;
const rnd = (s) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const flat = (c, o = {}) => new THREE.MeshBasicMaterial({ color: c, ...o });

export class Stage {
  constructor(canvas) {
    this.r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
    this.r.setSize(W, H, false); this.r.setClearColor('#f6e7c8');
    this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(40, W / H, 0.05, 900);
    this.scene.add(new THREE.HemisphereLight('#fff4dd', '#c98f78', 2.1));
    const sun = new THREE.DirectionalLight('#ffffff', 1.7); sun.position.set(5, 8, 6); this.scene.add(sun);
    this.world(); this.fighters = []; this.events = []; this.t = -1;
    this.drops = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), flat('#ffffff'), 1600); this.drops.frustumCulled = false; this.scene.add(this.drops);
    this.rings = []; for (let i = 0; i < 60; i++) { const m = new THREE.Mesh(new THREE.RingGeometry(0.93, 1, 48), flat('#ffffff', { transparent: true })); m.rotation.x = -Math.PI / 2; m.visible = false; this.scene.add(m); this.rings.push(m); }
  }
  world() {
    const g = new THREE.Mesh(new THREE.PlaneGeometry(1600, 1600), flat('#86b9bd')); g.rotation.x = -Math.PI / 2; this.scene.add(g);
    for (let i = 0; i < 420; i++) { // thin ripple dashes give the camera move something to read against
      const m = new THREE.Mesh(new THREE.PlaneGeometry(0.7 + rnd(i) * 2.4, 0.025), flat(rnd(i + 9) > 0.5 ? '#d6ecea' : '#6fa5ab')); m.rotation.x = -Math.PI / 2;
      m.position.set((rnd(i + 1) - 0.5) * 60, 0.004, (rnd(i + 2) - 0.5) * 60); this.scene.add(m);
    }
    // Sun and karst sit on a ring, sun at -z (behind the fight for a camera at +z).
    const sun = new THREE.Mesh(new THREE.CircleGeometry(62, 64), flat('#f0503c')); sun.position.set(70, 40, -480); this.scene.add(sun);
    const refl = new THREE.Mesh(new THREE.PlaneGeometry(70, 330), flat('#f58a6c')); refl.rotation.x = -Math.PI / 2; refl.position.set(50, 0.002, -310); this.scene.add(refl);
    for (let i = 0; i < 46; i++) { const a = (i / 46) * Math.PI * 2, d = 400 + rnd(i) * 40, h = 28 + rnd(i + 5) * 75, w = 16 + rnd(i + 7) * 24;
      if (Math.abs(Math.atan2(Math.sin(a - Math.PI - (-0.14)), Math.cos(a - Math.PI - (-0.14)))) < 0.17) continue;
      const m = new THREE.Mesh(new THREE.CylinderGeometry(w * 0.55, w, h, 7), flat(i % 2 ? '#b58f9b' : '#cfaeb0')); m.position.set(Math.sin(a) * d, h / 2, Math.cos(a) * d); this.scene.add(m); }
  }
  splash(t, x, z, size = 1, dir = [0, 0], n = 40, y = 0) { this.events.push({ t, x, z, size, dir, n, y, s: this.events.length * 17.3 }); }
  // Feet that move fast at the surface throw water by themselves.
  wakes(dur) {
    for (const f of this.fighters) for (const s of ['l', 'r']) { let cool = 0;
      for (let t = 1 / 24; t < dur; t += 1 / 24) { const a = f.at(t - 1 / 24)[s + 'f'], b = f.at(t)[s + 'f'], v = [(b[0] - a[0]) * 24, (b[2] - a[2]) * 24], sp = Math.hypot(...v);
        const land = a[1] > 0.05 && b[1] <= 0.05; cool -= 1 / 24;
        if (b[1] < 0.06 && a[1] < 0.3 && cool <= 0 && (sp > 2.2 || land)) { this.splash(t, b[0], b[2], land ? 0.45 : 0.3 + sp * 0.04, [v[0] * 0.3, v[1] * 0.3], 10); cool = 0.08; } } }
  }
  load(seg) { this.seg = seg; seg.build(this); this.fighters.forEach((f) => f.build()); if (seg.wakes !== false) this.wakes(seg.dur + (seg.from || 0)); }
  seek(t) {
    t += this.seg.from || 0; // a segment can be a window of a longer one
    const dt = this.t < 0 || t < this.t ? 1 / FPS : t - this.t; this.t = t;
    this.fighters.forEach((f) => f.pose(t, dt)); if (this.seg.tick) this.seg.tick(t, this);
    const M = new THREE.Matrix4(); let n = 0, ri = 0; this.rings.forEach((r) => (r.visible = false));
    for (const e of this.events) { const u = t - e.t; if (u < 0 || u > 1.3) continue;
      if (e.y < 0.2 && u < 0.7 && ri < 60) { const r = this.rings[ri++]; r.visible = true; r.position.set(e.x, 0.012, e.z); const s = e.size * (0.25 + u * 2.4); r.scale.set(s, s, 1); r.material.opacity = 1 - u / 0.7; }
      for (let i = 0; i < e.n && n < 1600; i++) { const a = rnd(e.s + i) * 6.283, v = (0.6 + rnd(e.s + i + 50) * 1.8) * Math.sqrt(e.size), up = (1.6 + rnd(e.s + i + 90) * 2.8) * Math.sqrt(e.size);
        const y = e.y + 0.05 + up * u - 4.9 * u * u; if (y < 0) continue; const r = (0.014 + rnd(e.s + i + 130) * 0.03) * Math.sqrt(e.size);
        M.makeScale(r, r * 1.5, r); M.setPosition(e.x + (Math.cos(a) * v + e.dir[0]) * u, y, e.z + (Math.sin(a) * v + e.dir[1]) * u); this.drops.setMatrixAt(n++, M); } }
    this.drops.count = n; this.drops.instanceMatrix.needsUpdate = true;
    const sh = [...this.seg.shots].reverse().find((s) => t >= s.t0 - 1e-6), ks = sh.cam, ts = ks.map((k) => k.t), g = (n, j) => pchip(ts, ks.map((k) => k[n][j]), t);
    const pos = new THREE.Vector3(g('pos', 0), g('pos', 1), g('pos', 2)), look = new THREE.Vector3(g('look', 0), g('look', 1), g('look', 2));
    for (const q of this.seg.shakes || []) { const u = t - q.t; if (u >= 0 && u < 0.4) { const a = q.a * (1 - u / 0.4) ** 2, f = Math.round(u * 24); pos.y += a * (f % 2 ? 1 : -1); look.x += a * (f % 3 ? 0.7 : -1); } }
    this.cam.position.copy(pos); this.cam.fov = pchip(ts, ks.map((k) => k.fov ?? 40), t); this.cam.updateProjectionMatrix(); this.cam.up.set(0, 1, 0); this.cam.lookAt(look);
    const roll = pchip(ts, ks.map((k) => k.roll ?? 0), t); if (roll) this.cam.rotateZ(roll);
    this.r.render(this.scene, this.cam);
  }
}
