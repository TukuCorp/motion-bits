// The giant wave and the stone stairs, shared by segments C and D.
import * as THREE from 'three';
import { pchip } from './rig.js';
const lam = (c) => new THREE.MeshLambertMaterial({ color: c, side: THREE.DoubleSide });

export class Wave { // keys: [t, crest x, height]; the wall runs along z and curls toward -x
  constructor(S, keys, z = 0) {
    this.k = keys; this.g = new THREE.Group(); this.g.position.z = z; S.scene.add(this.g);
    const s = new THREE.Shape(); s.moveTo(7, 0); s.bezierCurveTo(4, 0.35, 2.4, 0.95, 0.4, 1); s.bezierCurveTo(-0.9, 1.02, -2.0, 0.92, -2.3, 0.72); s.bezierCurveTo(-1.6, 0.84, -0.7, 0.78, -0.2, 0.55); s.bezierCurveTo(0.2, 0.35, -0.1, 0.12, -1.2, 0);
    const m = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 52, bevelEnabled: false, curveSegments: 18, steps: 1 }), lam('#2b93a0')); m.position.z = -38; this.g.add(m);
    const c = new THREE.Shape(); c.moveTo(1.2, 0.99); c.bezierCurveTo(-0.9, 1.1, -2.2, 0.98, -2.5, 0.66); c.bezierCurveTo(-1.7, 0.86, -0.9, 0.9, 1.2, 0.99);
    const f = new THREE.Mesh(new THREE.ExtrudeGeometry(c, { depth: 52.2, bevelEnabled: false, curveSegments: 14 }), new THREE.MeshBasicMaterial({ color: '#ffffff' })); f.position.z = -38.1; this.g.add(f);
  }
  at(t) { const T = this.k.map((k) => k[0]); return { x: pchip(T, this.k.map((k) => k[1]), t), h: pchip(T, this.k.map((k) => k[2]), t) }; }
  tick(t) { const w = this.at(t); this.g.visible = w.h > 0.05; this.g.position.x = w.x; this.g.scale.y = Math.max(0.01, w.h); }
}

export const STEP = [0, 1, 2, 3, 4, 5].map((i) => ({ x: -4.4 + i * 1.3, h: 0.7 + i * 0.8 }));
export class Pillars { // up(i) and down(i): the times each pillar bursts out and sinks
  constructor(S, up, down) {
    this.up = up; this.down = down; this.m = STEP.map((p, i) => { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.48, 0.62, p.h + 0.6, 7), lam(i % 2 ? '#8d6f7c' : '#9a7a86')); b.position.y = -(p.h + 0.6) / 2; const c = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.07, 7), lam('#d8b7ac')); g.add(b, c); g.position.x = p.x; S.scene.add(g); return g; });
  }
  tick(t) { this.m.forEach((g, i) => { const h = STEP[i].h, a = this.up(i), d = this.down(i); const y = pchip([a, a + 0.12, a + 0.24, d, d + 0.8], [-0.2, h * 1.1, h, h, -0.3], t); g.position.y = y; g.visible = y > -0.15; }); }
}
