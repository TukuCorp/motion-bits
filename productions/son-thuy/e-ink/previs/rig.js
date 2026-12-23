// Previs rig: IK mannequins keyed pose to pose. Feet are keyed in world space, so a planted foot never slides.
import * as THREE from 'three';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const UP = V(0, 1, 0);

// Monotone cubic (PCHIP): flows through keys, no overshoot past an extreme pose.
export function pchip(ts, vs, t) {
  const n = ts.length;
  if (n === 1 || t <= ts[0]) return vs[0];
  if (t >= ts[n - 1]) return vs[n - 1];
  let i = 0; while (t > ts[i + 1]) i++;
  const h = (k) => ts[k + 1] - ts[k], d = (k) => (vs[k + 1] - vs[k]) / h(k);
  const m = (k) => {
    if (k === 0 || k === n - 1) return 0;
    const a = d(k - 1), b = d(k);
    if (a * b <= 0) return 0;
    const w1 = 2 * h(k) + h(k - 1), w2 = h(k) + 2 * h(k - 1);
    return (w1 + w2) / (w1 / a + w2 / b);
  };
  const H = h(i), s = (t - ts[i]) / H, s2 = s * s, s3 = s2 * s;
  return (2 * s3 - 3 * s2 + 1) * vs[i] + (s3 - 2 * s2 + s) * H * m(i) + (-2 * s3 + 3 * s2) * vs[i + 1] + (s3 - s2) * H * m(i + 1);
}
const track = (keys, name) => { const ts = keys.map((k) => k.t); return (t, j) => pchip(ts, keys.map((k) => (j == null ? k[name] : k[name][j])), t); };

const mat = (c) => new THREE.MeshLambertMaterial({ color: c, flatShading: false });
function limb(parent, m, r1, r2) { const g = new THREE.Mesh(new THREE.CylinderGeometry(r2, r1, 1, 14), m); parent.add(g); const j = new THREE.Mesh(new THREE.SphereGeometry(r1, 14, 10), m); parent.add(j); return { g, j }; }
function place(l, a, b) { const d = b.clone().sub(a), L = d.length() || 1e-4; l.g.position.copy(a).addScaledVector(d, 0.5); l.g.scale.set(1, L, 1); l.g.quaternion.setFromUnitVectors(UP, d.divideScalar(L)); l.j.position.copy(a); }

export class Fighter {
  constructor(scene, o) {
    this.o = o; this.keys = []; this.scene = scene;
    this.root = new THREE.Group(); scene.add(this.root);
    const sk = mat(o.skin), tu = mat(o.tunic), tr = mat(o.trousers), ha = mat(o.hair), ac = mat(o.accent);
    this.pel = new THREE.Group(); this.che = new THREE.Group(); this.head = new THREE.Group();
    this.root.add(this.pel, this.che, this.head);
    const box = (g, m, w, h, d, y, wt = 1) => { const b = new THREE.Mesh(new THREE.CylinderGeometry(w * 0.5 * wt, w * 0.5, h, 18), m); b.scale.z = d / w; b.position.y = y; g.add(b); return b; };
    box(this.pel, tu, o.hipW * 1.15, 0.34, o.dep, -0.08, 0.88);
    box(this.pel, ac, o.hipW * 1.04, 0.1, o.dep * 1.03, 0.1);
    box(this.che, tu, o.hipW, o.torso, o.dep, o.torso / 2, o.shW / o.hipW);
    const sh = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 12), tu); sh.scale.set(o.shW * 0.5, 0.13, o.dep * 0.5); sh.position.y = o.torso; this.che.add(sh);
    const nk = new THREE.Mesh(new THREE.CylinderGeometry(o.neck, o.neck * 1.2, 0.2, 12), sk); nk.position.y = 0; this.head.add(nk);
    const hd = new THREE.Mesh(new THREE.SphereGeometry(o.headR, 20, 16), sk); hd.scale.y = 1.2; hd.position.y = 0.1 + o.headR; this.head.add(hd);
    const hc = new THREE.Mesh(new THREE.SphereGeometry(o.headR * 1.07, 20, 16), ha); hc.scale.y = 1.12; hc.position.set(0, 0.14 + o.headR, -o.headR * 0.22); this.head.add(hc);
    const nose = new THREE.Mesh(new THREE.ConeGeometry(0.03, 0.09, 8), sk); nose.rotation.x = Math.PI / 2; nose.position.set(0, 0.08 + o.headR, o.headR + 0.03); this.head.add(nose);
    if (o.beard) { const b = new THREE.Mesh(new THREE.SphereGeometry(o.headR * 0.8, 14, 10), ha); b.position.set(0, 0.02 + o.headR * 0.6, o.headR * 0.38); this.head.add(b); }
    this.bun = new THREE.Mesh(new THREE.SphereGeometry(0.075, 12, 10), ha); this.bun.position.set(0, 0.16 + o.headR * 2.1, -0.06); this.head.add(this.bun);
    if (o.loose) { this.bun.visible = false; this.bun.position.set(0, 0.08 + o.headR, -0.1); }
    if (o.feather) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.045, 0.42, 6), mat('#ffffff')); f.scale.z = 0.3; f.position.set(0, 0.42 + o.headR * 2.1, -0.09); f.rotation.x = -0.25; this.head.add(f); }
    const L = {};
    for (const s of ['l', 'r']) {
      L[s + 'ua'] = limb(this.root, o.sleeve ? tu : sk, o.armR, o.armR * 0.85); L[s + 'fa'] = limb(this.root, o.sleeve ? tu : sk, o.armR * 0.9, o.foreR);
      L[s + 'th'] = limb(this.root, tr, o.legR * 1.15, o.legR * 0.85); L[s + 'sh'] = limb(this.root, o.sleeve ? tr : sk, o.legR * 0.85, o.legR * 0.6);
      const hand = new THREE.Mesh(new THREE.SphereGeometry(o.fist, 14, 10), sk); this.root.add(hand); L[s + 'ha'] = hand;
      const foot = new THREE.Mesh(new THREE.BoxGeometry(o.legR * 1.1, 0.08, 0.27), sk); this.root.add(foot); L[s + 'fo'] = foot;
      if (o.cuff) { const c = new THREE.Mesh(new THREE.CylinderGeometry(o.foreR * 1.2, o.foreR * 1.2, 0.13, 14), mat('#b98a3c')); this.root.add(c); L[s + 'cu'] = c; }
    }
    this.L = L;
    if (o.bare) { // his right shoulder and side of the chest are bare, as on the sheet
      const c = new THREE.Mesh(new THREE.CylinderGeometry(o.shW * 0.505, o.shW * 0.43, o.torso * 0.62, 18, 1, false, Math.PI * 1.02, Math.PI * 0.96), sk); c.scale.z = o.dep / o.hipW * 1.02; c.position.y = o.torso * 0.7; this.che.add(c);
      const d = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), sk); d.scale.set(0.2, 0.15, o.dep * 0.52); d.position.set(-o.shW * 0.33, o.torso + 0.01, 0); this.che.add(d);
    }
    if (o.tail) { this.tail = []; this.tailM = []; for (let i = 0; i <= o.tail; i++) { this.tail.push({ p: V(), q: V() }); if (i) { const r = (o.tailR || 0.062) * (1 - i / (o.tail + 3)); this.tailM.push(limb(this.root, ha, r, r * 0.9)); } } }
    this.last = null;
  }
  frame(k) { // pelvis and chest transforms from one set of channel values
    const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(k.pitch, k.yaw, k.roll, 'YXZ'));
    const cq = q.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(k.cb, k.tw, 0, 'YXZ')));
    const pel = V(k.p[0], k.y, k.p[1]);
    const cb = pel.clone().add(V(0, 0.12, 0).applyQuaternion(q));
    return { q, cq, pel, cb };
  }
  shoulder(f, s) { return V((s === 'l' ? 1 : -1) * this.o.shW * 0.47, this.o.torso - 0.03, 0).applyQuaternion(f.cq).add(f.cb); }
  // Add a key. Channels left out keep their last value. Feet: [out, up, fwd] from p, 'k' = stay planted, {w:[x,y,z]} = world. Hands: [out, up, fwd] from the shoulder, or {w}.
  key(t, c) {
    const prev = this.keys[this.keys.length - 1] || { p: [0, 0], y: this.o.hip, yaw: 0, pitch: 0, roll: 0, tw: 0, cb: 0, hy: 0, hp: 0, lh: [0.1, -0.5, 0.2], rh: [0.1, -0.5, 0.2] };
    const k = { ...prev, ...c, t };
    if (this.keys.length && t <= prev.t) throw new Error('key order at ' + t);
    for (const s of ['l', 'r']) {
      const v = c[s + 'f'], sg = s === 'l' ? 1 : -1;
      if (Array.isArray(v)) { const a = V(sg * v[0], v[1], v[2]).applyAxisAngle(UP, k.yaw); k[s + 'f'] = [k.p[0] + a.x, a.y, k.p[1] + a.z]; }
      else if (v && v.w) k[s + 'f'] = v.w;
      else if (!prev[s + 'f']) { const a = V(sg * 0.18, 0, 0).applyAxisAngle(UP, k.yaw); k[s + 'f'] = [k.p[0] + a.x, 0, k.p[1] + a.z]; }
      else k[s + 'f'] = prev[s + 'f'];
      const h = c[s + 'h'];
      if (h && h.w) { const f = this.frame(k), a = V(...h.w).sub(this.shoulder(f, s)).applyQuaternion(f.cq.clone().invert()); k[s + 'h'] = [sg * a.x, a.y, a.z]; }
    }
    this.keys.push(k); return this;
  }
  // Run from the last key to 'to', alternating footfalls.
  run(t1, to, steps, o = {}) {
    const a = this.keys[this.keys.length - 1], t0 = a.t, dx = to[0] - a.p[0], dz = to[1] - a.p[1];
    const yaw0 = Math.atan2(dx, dz), yaw = yaw0 + Math.PI * 2 * Math.round((a.yaw - yaw0) / (Math.PI * 2));
    const h0 = o.h0 ?? 0, h1 = o.h1 ?? h0, hip = this.o.hip * (o.crouch ?? 0.9), D = Math.hypot(dx, dz) / steps;
    for (let i = 1; i <= steps; i++) for (const half of [0.5, 1]) {
      const u = (i - 1 + half) / steps, s = i % 2 ? 'l' : 'r', w = s === 'l' ? 'r' : 'l', ground = h0 + (h1 - h0) * u;
      const c = { p: [a.p[0] + dx * u, a.p[1] + dz * u], yaw, pitch: o.lean ?? 0.45, tw: (s === 'l' ? -1 : 1) * 0.35 * (half === 1 ? 1 : 0.2), cb: 0.1, y: ground + hip + (half === 0.5 ? 0.07 : -0.04) };
      if (half === 1) { c[s + 'f'] = [0.1, ground, D * 0.42]; c[w + 'f'] = [0.1, ground + 0.22, -D * 0.5]; }
      else { c[s + 'f'] = [0.1, ground + 0.34, 0.25]; c[w + 'f'] = [0.1, ground + 0.03, -D * 0.3]; }
      if (o.arms === 'back') { c.lh = [0.12, -0.25, -0.5]; c.rh = [0.12, -0.25, -0.5]; }
      else { c[s + 'h'] = [0.08, -0.28, half === 1 ? -0.3 : 0]; c[w + 'h'] = [0.02, -0.12, half === 1 ? 0.38 : 0.1]; }
      this.key(t0 + (t1 - t0) * u, c);
    }
    return this;
  }
  build() { this.T = {}; for (const n of ['y', 'yaw', 'pitch', 'roll', 'tw', 'cb', 'hy', 'hp', 'p', 'lh', 'rh', 'lf', 'rf']) this.T[n] = track(this.keys, n); }
  at(t) { const T = this.T, k = {}; for (const n of ['y', 'yaw', 'pitch', 'roll', 'tw', 'cb', 'hy', 'hp']) k[n] = T[n](t); k.p = [T.p(t, 0), T.p(t, 1)]; for (const n of ['lh', 'rh', 'lf', 'rf']) k[n] = [0, 1, 2].map((j) => T[n](t, j)); return k; }
  ik(a, b, l1, l2, pole) {
    const d = b.clone().sub(a); let D = d.length(); const M = (l1 + l2) * 0.998;
    if (D > M) { b = a.clone().addScaledVector(d, M / D); d.copy(b).sub(a); D = M; }
    const n = d.clone().normalize(), x = (l1 * l1 - l2 * l2 + D * D) / (2 * D), h = Math.sqrt(Math.max(0, l1 * l1 - x * x));
    const pp = pole.clone().addScaledVector(n, -pole.dot(n)); if (pp.lengthSq() < 1e-6) pp.set(0, 0, 1); pp.normalize();
    return { mid: a.clone().addScaledVector(n, x).addScaledVector(pp, h), end: b };
  }
  pose(t, dt) {
    const o = this.o, k = this.at(t), f = this.frame(k), L = this.L;
    this.pel.position.copy(f.pel); this.pel.quaternion.copy(f.q); this.che.position.copy(f.cb); this.che.quaternion.copy(f.cq);
    this.head.position.copy(V(0, o.torso + 0.06, 0).applyQuaternion(f.cq).add(f.cb));
    // The head stays more upright than the chest, as a fighter keeps his eyes level.
    const hq = f.cq.clone().slerp(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, k.yaw, 0)), 0.55).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(k.hp, k.hy, 0, 'YXZ')));
    this.head.quaternion.copy(hq);
    this.foot = {};
    for (const s of ['l', 'r']) {
      const sg = s === 'l' ? 1 : -1, sh = this.shoulder(f, s), hand = V(sg * k[s + 'h'][0], k[s + 'h'][1], k[s + 'h'][2]).applyQuaternion(f.cq).add(sh);
      const a = this.ik(sh, hand, o.ua, o.fa, V(sg * 0.75, -0.8, -0.45).applyQuaternion(f.cq));
      place(L[s + 'ua'], sh, a.mid); place(L[s + 'fa'], a.mid, a.end); L[s + 'ha'].position.copy(a.end);
      if (L[s + 'cu']) { L[s + 'cu'].position.copy(a.mid).lerp(a.end, 0.8); L[s + 'cu'].quaternion.copy(L[s + 'fa'].g.quaternion); }
      const hip = V(sg * o.hipW * 0.27, -0.08, 0).applyQuaternion(f.q).add(f.pel), ankle = V(...k[s + 'f']).add(V(0, 0.09, 0));
      const g = this.ik(hip, ankle, o.th, o.sh, V(sg * 0.28, 0.1, 1).applyQuaternion(f.q));
      place(L[s + 'th'], hip, g.mid); place(L[s + 'sh'], g.mid, g.end);
      const fo = L[s + 'fo'], shin = g.end.clone().sub(g.mid).normalize(), up = k[s + 'f'][1];
      const flat = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, k.yaw + sg * 0.25, 0));
      const bent = new THREE.Quaternion().setFromUnitVectors(V(0, -1, 0), shin).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0.7, k.yaw, 0, 'YXZ')));
      const air = Math.min(1, Math.max(0, (up - this.ground(k[s + 'f']) - 0.05) / 0.3));
      fo.quaternion.copy(flat).slerp(bent, air); fo.position.copy(g.end).add(V(0, -0.05, 0.07).applyQuaternion(fo.quaternion));
      this.foot[s] = g.end.clone();
    }
    if (this.tail) {
      const base = this.bun.position.clone().applyQuaternion(hq).add(this.head.position), seg = 0.13, T = this.tail;
      if (this.last == null || t < this.last || dt > 0.2) T.forEach((n, i) => { n.p.copy(base).add(V(0, -seg * i, -0.05 * i).applyQuaternion(f.q)); n.q.copy(n.p); });
      const sub = 6; for (let j = 0; j < sub; j++) {
        T.forEach((n, i) => { if (!i) return; const v = n.p.clone().sub(n.q).multiplyScalar(0.93); n.q.copy(n.p); n.p.add(v); n.p.y -= 22 * (dt / sub) ** 2; });
        T[0].p.copy(base);
        for (let r = 0; r < 4; r++) for (let i = 1; i < T.length; i++) { const d = T[i].p.clone().sub(T[i - 1].p); T[i].p.copy(T[i - 1].p).addScaledVector(d.normalize(), seg); if (T[i].p.y < 0.03) T[i].p.y = 0.03; }
      }
      this.tailM.forEach((m, i) => { place(m, T[i].p, T[i + 1].p); m.g.visible = m.j.visible = base.y > 0; });
    }
    this.last = t;
  }
  ground() { return 0; }
}

export const SON = { skin: '#c98a5a', tunic: '#e4572e', trousers: '#4a2f25', hair: '#17130f', accent: '#3b241b', hipW: 0.46, shW: 0.92, dep: 0.38, torso: 0.56, neck: 0.11, headR: 0.115, armR: 0.125, foreR: 0.135, fist: 0.135, legR: 0.125, ua: 0.36, fa: 0.38, th: 0.42, sh: 0.4, hip: 0.86, feather: true, beard: true, cuff: true, bare: true };
export const THUY = { skin: '#cfd6ec', tunic: '#0e6a7d', trousers: '#0a3a47', hair: '#101a33', accent: '#ffffff', hipW: 0.3, shW: 0.46, dep: 0.23, torso: 0.6, neck: 0.055, headR: 0.1, armR: 0.055, foreR: 0.045, fist: 0.06, legR: 0.075, ua: 0.37, fa: 0.37, th: 0.54, sh: 0.54, hip: 1.1, sleeve: true, tail: 9 };
