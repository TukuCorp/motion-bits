// Secondary motion for the previs men, so the video tool gets living bodies and not sliding dolls: joints follow each other instead of moving at once,
// legs and spine never stop in the air, capes and loincloths trail. Laid over the keyed poses; keyed contacts and cameras stay where they are.
import * as THREE from 'three';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const sin = (t, hz, ph) => Math.sin(6.283 * hz * t + ph);

// amount: 1 = full, seg.life lowers it (0.4 in slow motion, where the same movement would look frantic)
export function living(f, i, amount) {
  const old = f.at.bind(f), ph = i * 2.1;
  f.at = (t) => {
    const k = old(t), late = old(Math.max(0, t - 0.05)), later = old(Math.max(0, t - 0.09)), a = amount, hz = 0.5 + 0.5 * a;
    k.tw = late.tw + 0.09 * a * sin(t, 0.9 * hz, ph); k.cb = late.cb + 0.06 * a * sin(t, 1.1 * hz, ph + 1); k.roll += 0.05 * a * sin(t, 0.7 * hz, ph + 2);
    k.hp = later.hp + 0.05 * a * sin(t, 0.8 * hz, ph + 4); k.hy = later.hy + 0.06 * a * sin(t, 0.6 * hz, ph + 5);
    const low = Math.min(k.lf[1], k.rf[1]), air = Math.min(1, Math.max(0, (low - 0.4) / 0.6)); // both feet off the ground
    if (air) { const c = Math.cos(k.yaw), s = Math.sin(k.yaw); for (const [n, q] of [['lf', 0], ['rf', Math.PI]]) { const d = air * a * 0.16 * sin(t, 1.2 * hz, ph + q), u = air * a * 0.08 * sin(t, 1.2 * hz, ph + q + 1.4); k[n] = [k[n][0] + s * d, k[n][1] + u, k[n][2] + c * d]; } }
    else k.y += 0.012 * a * sin(t, 1.3, ph);
    return k;
  };
}

// a chain of points hanging from a moving anchor, pushed by the air
class Chain {
  constructor(n, len) { this.n = n; this.seg = len / (n - 1); this.p = null; }
  step(top, back, dt, t, slow) {
    if (!this.p || !(dt > 0) || dt > 0.2) { this.p = Array.from({ length: this.n }, (_, i) => top.clone().add(V(0, -this.seg * i * 0.8, 0)).addScaledVector(back, this.seg * i * 0.6)); this.q = this.p.map((v) => v.clone()); }
    const sub = 5, h = dt / sub, w = V(1.5 * sin(t, 1.1 * slow, 0), 0.6 * sin(t, 1.7 * slow, 1), 1.5 * sin(t, 0.8 * slow, 2));
    for (let j = 0; j < sub && dt > 0; j++) {
      this.p.forEach((v, i) => { if (!i) return; const d = v.clone().sub(this.q[i]).multiplyScalar(0.965); this.q[i].copy(v); v.add(d); v.y -= 9 * h * h; v.addScaledVector(back, 7 * h * h).addScaledVector(w, 5 * h * h * i / this.n); });
      this.p[0].copy(top);
      for (let r = 0; r < 5; r++) for (let i = 1; i < this.n; i++) { const d = this.p[i].clone().sub(this.p[i - 1]); if (d.lengthSq() < 1e-9) d.set(0, -1, 0); this.p[i].copy(this.p[i - 1]).addScaledVector(d.normalize(), this.seg); const o = this.p[i].clone().sub(top).dot(back); if (o < 0.02 * i) this.p[i].addScaledVector(back, 0.02 * i - o); }
    }
  }
}
// ribbon mesh over a chain: rows down, columns across
function ribbon(par, m, rows, cols) { const g = new THREE.PlaneGeometry(1, 1, cols, rows), k = new THREE.Mesh(g, m); k.frustumCulled = false; par.add(k); return k; }
export function cloth(f, o) { // o: {mat, part, at, back: +1 behind | -1 front, w0, w1, len, slow}
  const N = 9, C = 8, c = new Chain(N, o.len), m = ribbon(f.root, o.mat, N - 1, C), pose = f.pose.bind(f); let last = null;
  f.pose = (t, dt) => {
    pose(t, dt); const q = f[o.part].quaternion, top = V(...o.at).applyQuaternion(q).add(f[o.part].position), back = V(0, 0, -o.back).applyQuaternion(q), side = V(1, 0, 0).applyQuaternion(q);
    c.step(top, back, last == null || t < last ? 0 : t - last, t, o.slow); last = t; if (!c.p) return;
    const p = m.geometry.attributes.position; for (let i = 0; i < N; i++) for (let j = 0; j <= C; j++) { const u = j / C - 0.5, v = i / (N - 1), w = o.w0 + (o.w1 - o.w0) * v, e = c.p[i], r = 0.05 * v * Math.sin(u * 14 + t * 9 * o.slow) - o.w0 * 0.5 * u * u * (1 - v); p.setXYZ(i * (C + 1) + j, e.x + side.x * u * w + back.x * r, e.y + side.y * u * w + back.y * r, e.z + side.z * u * w + back.z * r); }
    p.needsUpdate = true; m.geometry.computeVertexNormals();
  };
}
