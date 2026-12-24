// Film F pilot: one clash, 12 shots in 4 takes (c1x..c4x), 13 s. Son Tinh comes from screen left (+x), the camera stays on the +z side.
import * as THREE from 'three';
import { V, Dragon, rnd } from '../../e-ink/previs/world.js';
import { Wave } from './dress.js';
import { SON, THUY, E, P, air } from '../../e-ink/previs/cast.js';

export const lam = (c) => new THREE.MeshLambertMaterial({ color: c, flatShading: true });
export const cam = (dur, fn) => Array.from({ length: Math.round(dur * 24) + 1 }, (_, i) => [i / 24, ...fn(i / 24, i / 24 / dur)]); // one key a frame: no easing at the ends
export const mix = (a, b, u) => a.map((x, i) => x + (b[i] - x) * u);
export const out = (u) => 1 - (1 - u) ** 3; // fast start, soft end

export function night(S, near = 25, far = 420) {
  S.scene.fog = new THREE.Fog('#24323a', near, far);
  S.scene.children.forEach((o) => { if (o.isLight) o.intensity *= 0.6; if (o.material && o.material.vertexColors && o.material.side === THREE.BackSide) o.material.color.set('#4a5a62'); });
  const k = new THREE.DirectionalLight('#ffc890', 0.9); k.position.set(-9, 2, 3); S.scene.add(k);
}
// Staff with a boulder clamped on its far end; stones fly in during gather = [t0, t1].
export function hammer(S, f, r = 0.75, gather) { // r is kept for old calls; the head has one size in the whole film
  const g = new THREE.Group(); f.root.add(g);
  const st = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 10), lam('#4a2f1c')); st.position.y = 0.7; g.add(st);
  const head = new THREE.Group(); head.position.y = 2.0; g.add(head);
  const q = new THREE.IcosahedronGeometry(0.75, 4), a = q.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i), y = a.getY(i), z = a.getZ(i), k = 1 + 0.09 * Math.sin(x * 5 + 1) * Math.cos(z * 4.3) + 0.07 * Math.sin(y * 6.1 + x * 3) + 0.04 * Math.sin(z * 11 + y * 9); a.setXYZ(i, x * k * 0.86, y * k, z * k * 0.86); } q.computeVertexNormals();
  head.add(new THREE.Mesh(q, lam('#8794a0')));
  for (const z of [0.72, -0.72]) { const b = new THREE.Mesh(new THREE.TorusGeometry(0.70, 0.05, 8, 40), lam('#7a5630')); b.scale.y = 1.05; b.rotation.set(0, Math.PI / 4, z, 'ZYX'); head.add(b); }
  for (let i = 0; i < 3; i++) { const c = 1.1 + i * 2.1, pts = [-0.35, -0.12, 0.1, 0.36].map((y, n) => { const w = c + 0.16 * (n % 2 ? 1 : -1), R = 0.70 * Math.sqrt(1 - y * y * 1.3); return V(Math.cos(w) * R, y, Math.sin(w) * R); }); head.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 16, 0.022, 5), new THREE.MeshBasicMaterial({ color: '#e09a35' }))); }
  const loose = gather ? Array.from({ length: 11 }, (_, i) => { const m = new THREE.Mesh(new THREE.DodecahedronGeometry(0.22 + 0.2 * rnd(i), 1), lam('#8794a0')), w = rnd(i) * 6.283, b = rnd(i + 9) * 3; g.add(m); return { m, dir: V(Math.cos(w) * Math.sin(b), Math.cos(b), Math.sin(w) * Math.sin(b)), t: gather[0] + (gather[1] - gather[0]) * (0.25 + 0.75 * i / 10) }; }) : [];
  f.late = (t) => {
    const a = f.L.rha.position, b = f.L.lha.position, d = b.clone().sub(a).normalize();
    g.position.copy(a).lerp(b, 0.5); g.quaternion.setFromUnitVectors(V(0, 1, 0), d);
    let n = 0; loose.forEach((o, i) => { const u = Math.min(1, Math.max(0, 1 - (o.t - t) / 0.55)); if (u >= 1) n++; o.m.visible = u < 1; o.m.position.copy(o.dir).multiplyScalar(0.5 + 9 * (1 - u)).add(V(0, 2.0, 0)); o.m.rotation.set(i + u * 5, i * 2 + u * 3, u); });
    head.scale.setScalar(loose.length ? Math.max(0.001, Math.cbrt(n / loose.length)) : 1);
  };
}
export function tube(S, fn, r, c = '#8fd0d6', par = S.scene) { // tapered tube through fn(t) -> points
  const m = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshLambertMaterial({ color: c })); m.frustumCulled = false; par.add(m);
  return (t) => { const p = fn(t); m.visible = !!p; if (!p) return; const N = 24, R = 8, cv = new THREE.CatmullRomCurve3(p.map((q) => (q.isVector3 ? q : V(...q)))); m.geometry.dispose(); m.geometry = new THREE.TubeGeometry(cv, N, 1, R);
    const q = m.geometry.attributes.position; for (let i = 0; i <= N; i++) { const o = cv.getPointAt(i / N), k = r(i / N); for (let j = 0; j <= R; j++) { const n = i * (R + 1) + j; q.setXYZ(n, o.x + (q.getX(n) - o.x) * k, o.y + (q.getY(n) - o.y) * k, o.z + (q.getZ(n) - o.z) * k); } } m.geometry.computeVertexNormals(); };
}
export function blade(S, f, dir, L = 1.9) { // one crescent sabre of water in the whole film, growing out of his right fist; dir(t) = unit vector
  const N = 20, sh = (u) => 0.035 + 0.15 * Math.pow(Math.sin(Math.PI * Math.min(1, 0.1 + 0.9 * u)), 0.8), g = new THREE.BufferGeometry(), I = []; for (let i = 0; i < N; i++) for (let k = 0; k < 4; k++) { const a = i * 4 + k, b = i * 4 + (k + 1) % 4; I.push(a, b, a + 4, b, b + 4, a + 4); }
  g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array((N + 1) * 12), 3)); g.setIndex(I); const m = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ color: '#8fd3d6', emissive: '#1d4a50', side: THREE.DoubleSide })); m.frustumCulled = false; f.root.add(m);
  f.late = (t) => {
    const h = f.L.rha.position, d = V(...dir(t)).normalize(), s = V(-d.y, d.x, 0).normalize(), z = d.clone().cross(s).normalize(), p = g.attributes.position;
    for (let i = 0; i <= N; i++) { const u = i / N, w = u > 0.97 ? 0.004 : sh(u), c = h.clone().addScaledVector(d, L * u).addScaledVector(s, -0.42 * u * u * L * 0.5); [[s, w], [z, 0.035], [s, -w], [z, -0.035]].forEach(([e, q], k) => { const v = c.clone().addScaledVector(e, q); p.setXYZ(i * 4 + k, v.x, v.y, v.z); }); }
    p.needsUpdate = true; g.computeVertexNormals();
  };
}
export function column(S, f, par, base, r = 0.9) { // sea spout that carries him; base = [x, y, z] in the same space as the fighter
  S.ticks.push(tube(S, (t) => { const k = f.at(t), p = V(k.p[0], k.y - 1.0, k.p[1]); return [V(...base), V(base[0] + 1.2, base[1] + (p.y - base[1]) * 0.35, base[2] - 0.8), V(p.x + 0.7, base[1] + (p.y - base[1]) * 0.72, p.z + 0.5), p]; }, (u) => r * (1.7 - u * 1.25), '#6fb3bd', par));
}
export const coast = (S) => { S.delta(-70, -90, 1, 0, 9); S.sea(0.6, 150, 0, 300); S.range([[-60, -140, 90, 28], [-110, -110, 130, 42], [20, -210, 80, 26]]); };
export const summit = (S, r = 5) => { coast(S); S.ledge(0, 60, 0, r, 70, 6); return S.group(0, 60, 0); };
const K = [0, 30, 0]; // where stone meets water

export default {
  // 1. Eyes, foot, scale.
  c11: { dur: 1.25, cam: cam(1.25, (t, u) => [mix([-1.2, 1.78, 0.85], [-0.98, 1.84, 0.62], u), [0.02, 1.95, 0], 16, -0.05]), build(S) {
    night(S); S.sea(-0.1, 0, 0, 200); new Wave(S, [[0, 78, 34], [1.25, 62, 48]], { z: -40, depth: 260 });
    const t = S.fighter(THUY); t.key(0, { ...P.stand, y: 0.98, p: [0, 0], yaw: -E, hp: 0.42 }); t.key(0.5, { hp: 0.4 }); t.key(0.85, { hp: 0.02 }); t.key(1.25, { hp: -0.02 }); } },
  c12: { dur: 0.75, shakes: [[0.3, 0.05]], cam: cam(0.75, (t, u) => [mix([1.35, 0.2, 1.25], [1.15, 0.14, 1.05], u), [0.2, 0.22, 0], 46, 0.08]), build(S) {
    night(S); S.ledge(0, 0, 0, 5, 40); S.range([[-60, -90, 70, 24], [10, -120, 90, 28]]);
    const f = S.fighter(SON); f.key(0, { ...P.wide, p: [0, 0], yaw: E, y: 0.84, rf: [0.2, 0.55, 0.25] }); f.key(0.3, { y: 0.62, rf: [0.24, 0, 0.42] }); f.key(0.75, { y: 0.58 }); S.staff(f, () => null);
    S.burst('rock', 0.3, [0.45, 0.02, 0.2], { n: 70, v: 2.4, up: 3.2, size: 0.07, spread: 0.4, floor: 0 }); } },
  c13: { dur: 1, cam: cam(1, (t, u) => [mix([-8, 61.6, 3.2], [-4.6, 60.7, 2.2], out(u)), mix([20, 66, -4], [20, 69.5, -4], u), 66, -0.09]), build(S) {
    night(S, 60, 700); const g = summit(S, 4), f = S.fighter(SON, g); f.key(0, { ...P.wide, p: [0, 0], yaw: E }); f.key(1, { y: 0.6, pitch: 0.3 }); S.staff(f, () => null);
    const w = new Wave(S, [[0, 190, 92], [1, 165, 104]], { z: 0, depth: 500 }), c = S.group(0, 0, 0), t = S.fighter(THUY, c); c.scale.setScalar(6); t.key(0, { ...P.wide, p: [0, 0], yaw: -E, lh: [0.6, 0.2, 0.1], rh: [0.6, 0.2, 0.1] }); S.ticks.push((q) => { const a = w.at(q); c.position.set(a.x - a.h * 0.95, a.h * 0.93, -22); });
    S.tree(-2.6, 60, -2.2, 1); } },
  // 2. Run, fall, rise.
  c21: { dur: 1, shakes: [[0.25, 0.04], [0.5, 0.04], [0.75, 0.04]], cam: cam(1, (t, u) => [[-4.6 + 10.2 * u, 60.3, 1.35 - 0.35 * u], [-7.2 + 10.4 * u, 61.05, 0], 58, 0.12]), build(S) {
    night(S); const g = summit(S, 10), f = S.fighter(SON, g); f.key(0, { p: [-7.4, 0], yaw: E, y: 0.76, pitch: 0.45 }); f.run(1, [3, 0], 4, { lean: 0.6 }); S.staff(f, () => [-0.8, 0.35, 0.3]);
    for (let i = 0; i < 14; i++) S.peak(-8 + i * 1.3, 2.7 + rnd(i) * 0.8, 0.5 + rnd(i + 3) * 0.5, 0.3, i, 60 - 0.1); for (let i = 1; i < 5; i++) S.burst('rock', i * 0.22, [-7.4 + i * 2.4, 60, 0], { n: 26, v: 1.6, up: 2.6, size: 0.09, dir: [-4, 0, 0], floor: 60 }); } },
  c22: { dur: 1, cam: cam(1, (t, u) => { const y = 63 - 20 * u * u, x = 4 + 7 * u; return [[x - 2.2 + u, y + 3.6, 1.3], [x + 1.4, y - 3, 0], 58, 0.25 - 0.5 * u]; }), build(S) {
    night(S, 60, 600); S.delta(20, -10, 0.8, 0, 9); S.sea(0.6, 130, 0, 260); S.ledge(-2, 60, 0, 6, 70, 6); S.crowd(18, (i) => ({ from: [10 + rnd(i) * 30, 0, -20 + rnd(i + 5) * 40], to: [-6 + rnd(i) * 30, 0, -20 + rnd(i + 5) * 40] }));
    const g = S.group(0, 0, 0), f = S.fighter(SON, g); const at = (q) => ({ p: [4 + 7 * q, 0], ...air(63 - 20 * q * q, 0.2, -0.5) }); f.key(0, { ...at(0), yaw: E, pitch: 0.2, lh: [0, 0.5, 0.2], rh: [0.1, 0.3, 0] }); for (const q of [0.25, 0.5, 0.75, 1]) f.key(q, { ...at(q), pitch: 0.2 + q * 0.4, cb: -0.25, lh: [-0.02, 0.62, -0.1], rh: [0.1, 0.45, 0.25] }); hammer(S, f, 0.8, [0.05, 0.8]); } },
  c23: { dur: 1, cam: cam(1, (t, u) => { const y = 8 + 13 * out(u); return [[8.6 - 1.2 * u, y - 0.75, 1.5 - 0.3 * u], [0.5, y + 4.6 - 1.2 * u, -0.6], 60, 0.12]; }), build(S) {
    night(S, 40, 500); coast(S); const g = S.group(0, 0, 0), t = S.fighter(THUY, g), s = S.fighter(SON, g);
    for (const q of [0, 0.2, 0.4, 0.6, 0.8, 1]) t.key(q || 0, { p: [7 - 1.2 * q, 0], yaw: -E, ...air(8 + 13 * out(q), 0.25, -0.35), pitch: 0.1, tw: 0.5 * q, lh: [0.5, 0.2, 0.3], rh: [0.45, -0.1, -0.35] }); column(S, t, g, [9, 0, -1]); blade(S, t, (q) => [0.5 + 0.2 * q, 0.2 + 0.5 * q, 0.4]);
    for (const q of [0, 0.5, 1]) s.key(q, { p: [-3.4 + 2.6 * q, 0], yaw: E, ...air(19.5 + 9.5 * out(q) - 2 * q, 0.2, -0.5), pitch: 0.4, cb: -0.2, lh: [-0.02, 0.62, -0.1], rh: [0.1, 0.5, 0.2] }); hammer(S, s, 0.95); } },
  // 3. Contact.
  c31: { dur: 0.75, cam: cam(0.75, (t, u) => [mix([1.2, 27.0, 6.0], [0.3, 28.3, 4.4], u), [K[0], K[1] + 0.5, 0], 66, 0.22]), build(S) {
    night(S, 40, 500); coast(S); new Wave(S, [[0, 95, 60], [0.75, 90, 64]], { z: -40, depth: 320 }); const g = S.group(0, 0, 0), s = S.fighter(SON, g), t = S.fighter(THUY, g);
    const at = (u) => ({ s: [-4.2 + 2.5 * u, 33.4 - 2.6 * u], t: [4 - 2.3 * u, 27 + 2.2 * u] });
    [[0, 0.55, -0.35, 0.45, 0.35, -0.35, [0.05, 0.1, 0.5], [0.2, -0.15, 0.4]], [0.22, 0.4, -0.05, 0.05, 0.45, -0.3, [0.02, 0.42, 0.35], [0.14, 0.18, 0.4]], [0.46, 0.2, 0.35, -0.35, 0.2, -0.6, [-0.02, 0.62, -0.12], [0.1, 0.42, 0.2]], [0.75, 0.32, 0.5, -0.42, 0.45, -0.7, [-0.02, 0.58, -0.28], [0.1, 0.46, 0.08]]].forEach(([q, pitch, tw, cb, l, r, lh, rh]) => { const [x, y] = at(q / 0.75).s; s.key(q, { p: [x, 0], yaw: E, ...air(y, l, r), pitch, tw, cb, lh, rh }); });
    [[0, 0.4, -0.2, 0.35, 0.05, -0.1, [0.2, -0.3, 0.35], [0.2, -0.45, 0.1]], [0.25, 0.2, 0.3, 0.1, 0.45, -0.25, [0.45, 0.0, 0.4], [0.4, -0.35, -0.25]], [0.5, 0.02, 0.85, -0.2, 0.3, -0.5, [0.5, 0.25, 0.3], [0.45, -0.1, -0.42]], [0.75, -0.05, 0.95, -0.3, 0.1, -0.62, [0.42, 0.32, 0.35], [0.45, 0.12, -0.4]]].forEach(([q, pitch, tw, cb, l, r, lh, rh]) => { const [x, y] = at(q / 0.75).t; t.key(q, { p: [x, 0], yaw: -E, ...air(y, l, r), pitch, tw, cb, lh, rh }); }); hammer(S, s, 0.8); blade(S, t, (q) => { const u = Math.min(1, q / 0.7), k = u * u * (3 - 2 * u); return [0.8 - 0.35 * k, -0.45 + 1.35 * k, 0.4 - 0.2 * k]; }); column(S, t, g, [9, 0, -2]); } },
  c32: { dur: 2, cam: cam(2, (t, u) => { const a = -1.05 + 2.1 * (u * u * (3 - 2 * u)), r = 6.2 - 2.3 * u; return [[Math.sin(a) * r, K[1] - 1.7 + 2.0 * u, Math.cos(a) * r], [0, K[1] + 0.35, 0], 44, 0.16 - 0.26 * u]; }), build(S) {
    night(S, 40, 500); coast(S); new Wave(S, [[0, 90, 64], [2, 88, 65]], { z: -40, depth: 320 }); const g = S.group(0, 0, 0), s = S.fighter(SON, g), t = S.fighter(THUY, g);
    s.key(0, { p: [-1.75, 0], yaw: E, ...air(30.7, 0.2, -0.55), pitch: 0.2, cb: -0.3, tw: 0.35, lh: [-0.02, 0.6, -0.1], rh: [0.1, 0.42, 0.2] }); s.key(1.15, { p: [-1.55, 0], ...air(30.5, 0.25, -0.55), pitch: 0.45, cb: 0.2, tw: -0.1, lh: [-0.02, 0.22, 0.62], rh: [0.08, 0.02, 0.38] }); s.key(2, { p: [-1.5, 0], ...air(30.45, 0.25, -0.55), pitch: 0.55, cb: 0.25, lh: [-0.02, 0.16, 0.64], rh: [0.08, 0, 0.4] });
    t.key(0, { p: [1.8, 0], yaw: -E, ...air(29.2, 0.3, -0.4), pitch: 0, tw: 0.7, lh: [0.5, 0.1, 0.3], rh: [0.4, -0.15, -0.3] }); t.key(1.15, { p: [1.6, 0], ...air(29.3, 0.35, -0.4), pitch: 0.1, tw: -0.4, rh: [0.05, 0.25, 0.5] }); t.key(2, { p: [1.65, 0], pitch: -0.05, rh: [0.05, 0.2, 0.42] });
    hammer(S, s, 0.8); blade(S, t, (q) => { const u = Math.min(1, q / 1.15); return [0.5 - 1.15 * u, -0.1 + 0.95 * u, 0.6 * (1 - u)]; }); column(S, t, g, [9, 0, -2]);
    S.burst('drop', 1.15, [0.1, 30.6, 0], { n: 260, v: 1.7, up: 1.2, size: 0.05, g: 0.4 }); S.burst('rock', 1.15, [0, 30.7, 0], { n: 90, v: 1.2, up: 1.0, size: 0.07, g: 0.4 }); for (let i = 0; i < 40; i++) S.burst('drop', 0, [(rnd(i) - 0.5) * 7, 28 + rnd(i + 2) * 5, (rnd(i + 4) - 0.5) * 6], { n: 2, v: 0.05, up: 0.05, size: 0.04, g: 0.05 }); } },
  // Bullet time as its own take: the camera sweeps from behind Son Tinh, across the front, to behind Thuy Tinh. Hit at 1.5 s.
  c34: { dur: 3, life: 0.45, cam: cam(3, (t, u) => { const a = -1.3 + 2.55 * u, r = 5.6 - 1.5 * Math.sin(u * Math.PI); return [[Math.sin(a) * r, K[1] + 2.6 - 3.3 * u, Math.cos(a) * r], [0.1, K[1] + 0.55, 0], 48, 0.14 - 0.24 * u]; }), build(S) {
    night(S, 40, 500); coast(S); new Wave(S, [[0, 90, 64], [3, 88, 65]], { z: -40, depth: 320 }); const g = S.group(0, 0, 0), s = S.fighter(SON, g), t = S.fighter(THUY, g);
    s.key(0, { p: [-1.9, 0], yaw: E, ...air(30.6, 0.2, -0.55), pitch: 0.3, cb: -0.2, tw: 0.35, lh: [0.05, 0.55, 0.15], rh: [0.1, 0.3, 0.25] }); s.key(0.6, { p: [-1.85, 0], ...air(30.72, 0.45, -0.7), pitch: 0.1, cb: -0.42, tw: 0.5, lh: [0, 0.62, -0.1], rh: [0.1, 0.45, 0.12] }); s.key(1.15, { p: [-1.66, 0], ...air(30.6, 0.05, -0.45), pitch: 0.35, cb: -0.05, tw: 0.15, lh: [-0.02, 0.5, 0.42], rh: [0.08, 0.28, 0.4] }); s.key(1.5, { p: [-1.55, 0], ...air(30.5, 0.25, -0.55), pitch: 0.45, cb: 0.2, tw: -0.1, lh: [-0.02, 0.22, 0.62], rh: [0.08, 0.02, 0.38] }); s.key(1.85, { p: [-1.6, 0], ...air(30.4, 0.5, -0.25), pitch: 0.52, cb: 0.3, tw: -0.12, lh: [0, 0.27, 0.52], rh: [0.1, 0.06, 0.27] }); s.key(3, { p: [-1.35, 0], ...air(30.5, 0.15, -0.75), pitch: 0.42, cb: 0.12, tw: -0.25, lh: [-0.02, 0.27, 0.68], rh: [0.08, 0.07, 0.42] });
    t.key(0, { p: [1.9, 0], yaw: -E, ...air(29.5, 0.3, -0.4), pitch: 0, tw: 0.7, lh: [0.5, 0.1, 0.3], rh: [0.4, -0.15, -0.3] }); t.key(0.6, { p: [1.85, 0], ...air(29.4, 0.45, -0.2), pitch: 0.2, tw: 0.95, cb: 0.15, lh: [0.4, 0.2, 0.4], rh: [0.42, -0.35, -0.38] }); t.key(1.15, { p: [1.68, 0], ...air(29.55, 0.2, -0.5), pitch: 0.05, tw: 0.2, cb: -0.1, rh: [0.25, 0.05, 0.3] }); t.key(1.5, { p: [1.6, 0], ...air(29.6, 0.35, -0.4), pitch: 0.1, tw: -0.4, rh: [0.05, 0.25, 0.5] }); t.key(1.85, { p: [1.72, 0], ...air(29.45, 0.55, -0.3), pitch: -0.15, cb: 0.25, tw: -0.25, rh: [0.08, 0.15, 0.3] }); t.key(3, { p: [1.62, 0], ...air(29.62, 0.25, -0.6), pitch: 0.12, cb: 0.05, tw: -0.5, rh: [0.05, 0.28, 0.5] });
    hammer(S, s, 0.8); blade(S, t, (q) => { const u = Math.min(1, q / 1.5); return [0.5 - 1.15 * u, -0.1 + 0.95 * u, 0.6 * (1 - u)]; }); column(S, t, g, [9, 0, -2]);
    S.burst('drop', 1.5, [0.1, 30.6, 0], { n: 110, v: 1.5, up: 1.1, size: 0.035, g: 0.3 }); S.burst('rock', 1.5, [0, 30.7, 0], { n: 70, v: 1.2, up: 1.0, size: 0.07, g: 0.3 }); } },
  c33: { dur: 1.25, shakes: [[0, 0.3], [0.25, 0.15]], cam: cam(1.25, (t, u) => [mix([0.6, 30.0, 5.2], [2, 33, 17], out(u)), mix([0, 30.4, 0], [0, 27.5, 0], u), 62, -0.1]), build(S) {
    night(S, 60, 600); coast(S); new Wave(S, [[0, 88, 65], [1.25, 96, 58]], { z: -40, depth: 320 }); const g = S.group(0, 0, 0), s = S.fighter(SON, g), t = S.fighter(THUY, g);
    s.key(0, { p: [-1.5, 0], yaw: E, ...air(30.45, 0.25, -0.55), pitch: 0.5, lh: [0, 0.16, 0.64], rh: [0.08, 0, 0.4] }); t.key(0, { p: [1.6, 0], yaw: -E, ...air(29.3, 0.35, -0.4), pitch: 0 }); for (const q of [0.3, 0.6, 0.9, 1.25]) { s.key(q, { p: [-1.5 - 8 * out(q), 0], ...air(30.4 - 5 * q * q, 0.75, 0.55), pitch: -0.6, lh: [0.5, 0.2, 0.3], rh: [0.5, 0.2, 0.3] }); t.key(q, { p: [1.6 + 8 * out(q), 0], ...air(29.3 - 5 * q * q, 0.8, 0.6), pitch: -0.7, lh: [0.6, 0.2, 0.3], rh: [0.6, 0.2, 0.3] }); } S.staff(s, () => [0.2, 1, 0.2]);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(1, 0.006, 6, 60), new THREE.MeshBasicMaterial({ color: '#eef7f5' })); ring.position.set(0, 30.4, 0); ring.rotation.y = 0.5; // left out of the scene: the video tool turned it into a spiky star ring
    S.burst('drop', 0, [0, 30.4, 0], { n: 260, v: 15, up: 7, size: 0.1 }); S.burst('rock', 0, [0, 30.4, 0], { n: 180, v: 13, up: 8, size: 0.32 }); } },
  // 4. Skid, face, answer.
  c41: { dur: 1, shakes: [[0.1, 0.05]], cam: cam(1, (t, u) => [[0.6 - 2.4 * out(u), 0.42, 4.3 - 0.8 * u], [2.2 - 4.6 * out(u), 0.75, 0], 48, -0.1]), build(S) {
    night(S); S.sea(0, 0, 0, 120); new Wave(S, [[0, 60, 30], [1, 58, 32]], { z: -30, depth: 200 }); S.house(-9, -1.4, -14, 0.4, 1.3); S.house(3, -1.8, -20, -0.3, 1.3); S.boat(-4, 0, -9, 0.5, 1.3);
    const s = S.fighter(SON); for (const q of [0, 0.25, 0.5, 0.75, 1]) { const x = 3.2 - 5.2 * out(q); s.key(q, { p: [x, 0], yaw: E, y: 0.72 - 0.26 * Math.sin(Math.PI * Math.min(1, q * 1.15)), pitch: -0.15 + 0.8 * out(Math.min(1, q * 1.6)), tw: 0.5 - 0.7 * q, roll: 0.18 * (1 - q), cb: 0.25 * q, hp: -0.45, lf: { w: [x + 0.75, 0, 0.4] }, rf: { w: [x - 0.65, 0, -0.35] }, lh: { w: [x + 0.35, 0.08, 0.55] }, rh: [0.45 + 0.1 * q, 0.05 + 0.4 * out(q), -0.45 + 0.25 * q] }); S.burst('drop', q * 0.8, [x + 0.7, 0.05, 0.3], { n: 50, v: 1.4, up: 3.4, size: 0.06, dir: [5, 0, 0.6], floor: 0 }); } S.staff(s, () => [-0.7, 0.5, -0.3]); } },
  c42: { dur: 0.75, cam: cam(0.75, (t, u) => [mix([1.25, 1.6, 0.8], [1.0, 1.64, 0.6], u), [0.03, 1.8, 0], 17, 0.05]), build(S) {
    night(S); S.sea(0, 0, 0, 120); S.range([[-60, -90, 70, 24], [-20, -120, 90, 28]]); const s = S.fighter(SON); s.key(0, { ...P.stand, p: [0, 0], yaw: E, hp: 0.4 }); s.key(0.35, { hp: 0.05 }); s.key(0.75, { hp: -0.05 }); } },
  c43: { dur: 1.25, shakes: [[0.5, 0.05], [0.8, 0.06]], cam: cam(1.25, (t, u) => [mix([-2.6, 0.8, 2.2], [-3.4, 0.55, 2.9], u), mix([10, 4.5, -2], [14, 9.5, -4], out(u)), 64, 0.06]), build(S) {
    night(S, 40, 420); S.sea(0, 20, 0, 160); new Wave(S, [[0, 62, 34], [1.25, 56, 46]], { z: -20, depth: 240 }); const s = S.fighter(SON), g = S.group(0, 0, 0), t = S.fighter(THUY, g);
    s.key(0, { ...P.wide, p: [0, 0], yaw: E, y: 0.6, pitch: 0.35 }); s.key(1.25, { y: 0.66, pitch: 0.2, hp: -0.3 }); S.staff(s, () => [-0.6, 0.6, 0.2]); for (const q of [0, 0.6, 1.25]) t.key(q, { p: [17, -1], yaw: -E, ...air(3 + 4 * out(q / 1.25), 0.15, -0.1), lh: [0.45, 0.1 + 0.4 * q, 0.2], rh: [0.45, 0.1 + 0.4 * q, 0.2] }); column(S, t, g, [18, 0, -2], 1.3);
    new Dragon(S, { len: 40, r: 2.7, pts: [[30, -14, -26], [36, 4, -22], [33, 18, -13], [25, 22, -8], [18, 18, -5], [12, 13, -3]], head: [[0, 0.42], [0.8, 0.9], [1.25, 0.97]], jaw: [[0, 0.2], [0.7, 0.3], [1.25, 1]], look: () => [-2, 2, 1] }); g.visible = false; // the painted still has no Thuy Tinh here
    S.burst('drop', 0.2, [32, 1, -16], { n: 200, v: 6, up: 14, size: 0.25, spread: 6, floor: 0 }); } },
};
