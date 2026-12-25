// Omni borrows colours and shapes from the source video, so the rough 3D has to look like the painted stills: this dresses a loaded stage. Motion and cameras are not touched.
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { living, cloth as drape } from './life.js';
import { Wave as Old } from '../../e-ink/previs/world.js';
const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const lam = (c, o = {}) => new THREE.MeshLambertMaterial({ color: c, ...o });
function canvas(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }

// rows of overlapping rounded ridges, as carved on Ly dynasty stone
const ridges = () => canvas(512, 512, (g, w, h) => {
  g.fillStyle = '#12333c'; g.fillRect(0, 0, w, h); const R = 64;
  for (let j = -1; j <= 17; j++) for (let i = -1; i <= 5; i++) {
    const x = i * R * 2 + (j % 2 ? R : 0), y = j * 32 + 32;
    g.beginPath(); g.arc(x, y + 34, R, Math.PI, 0); g.fillStyle = j % 2 ? '#173f49' : '#1b4650'; g.fill(); g.lineWidth = 5; g.strokeStyle = '#4d7f86'; g.stroke();
    g.lineWidth = 2; g.strokeStyle = '#0a2028'; for (const r of [54, 44, 34]) { g.beginPath(); g.arc(x, y + 34, r, Math.PI, 0); g.stroke(); }
  }
});
// the same keys and options as the old wave, but an upright wall with no overhanging lip
const S = [[7, 0], [4.2, 0.35], [2.4, 0.7], [1.0, 0.93], [0.3, 1], [-0.2, 1.0], [-0.5, 0.94], [-0.66, 0.82], [-0.78, 0.66], [-0.88, 0.5], [-1.0, 0.34], [-1.2, 0.18], [-1.6, 0.06], [-2.2, 0]];
export class Wave extends Old {
  constructor(stage, keys, o = {}) {
    super(stage, keys, o); this.s = S; const n = S.length, nz = this.nz, P = [], U = [], C = [], I = [], h = keys[keys.length - 1][2];
    for (let i = 0; i <= nz; i++) S.forEach((q, j) => { P.push(0, 0, 0); U.push((i / nz) * this.o.depth / h * 1.6, q[1] * 2.2); const k = j === 5 || j === 4 ? 1.7 : j < 4 ? 0.7 : 0.75 + 0.35 * rnd(i * 3 + j); C.push(k, k, k); if (i < nz && j < n - 1) { const u = i * n + j; I.push(u, u + 1, u + n, u + 1, u + n + 1, u + n); } });
    const g = this.g; g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I);
    this.m.material = lam('#ffffff', { map: ridges(), vertexColors: true, side: THREE.DoubleSide });
  }
}

const clouds = () => canvas(1024, 512, (g, w, h) => {
  const b = g.createLinearGradient(0, 0, 0, h); b.addColorStop(0, '#06090c'); b.addColorStop(0.42, '#141d24'); b.addColorStop(0.52, '#26343d'); b.addColorStop(1, '#182329'); g.fillStyle = b; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 420; i++) { const x = rnd(i) * w, y = h * (0.12 + rnd(i + 900) * 0.4), r = 24 + rnd(i + 50) * 60, q = i % 3 ? '10,15,20' : '58,72,82'; for (const dx of [-w, 0, w]) { g.save(); g.translate(x + dx, y); g.scale(2.6, 0.55); g.rotate(-0.2); const f = g.createRadialGradient(0, 0, 0, 0, 0, r); f.addColorStop(0, `rgba(${q},0.30)`); f.addColorStop(1, `rgba(${q},0)`); g.fillStyle = f; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.restore(); } }
});
const saddle = {}; // thatched roof like an upturned boat
function boatRoof(geo) { const o = geo.parameters.options, d = o.depth; if (!saddle[d]) { const g = new THREE.ExtrudeGeometry(geo.parameters.shapes, { depth: d * 1.24, bevelEnabled: false, steps: 12 }), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const z = p.getZ(i), u = (z / (d * 1.24) - 0.5) * 2, y = p.getY(i); p.setXYZ(i, p.getX(i) * (1 - 0.35 * u * u), y + (y > 0.5 ? 0.95 : 0.25) * u * u * d / 5, z - d * 0.12); } g.computeVertexNormals(); saddle[d] = g; } return saddle[d]; }

function body(f, slow) { // bare skin, loincloth, and for Son Tinh plate and cape
  const son = f.o.tunic === '#c8782f', thuy = f.o.tunic === '#2f4a5c'; if (!son && !thuy) return;
  const sk = lam(son ? '#a9704a' : '#a87450'), cloth = lam(son ? '#7d3524' : '#1d3a45', { side: THREE.DoubleSide }), tu = f.pel.children[0].material, tr = f.L.lth.g.material, old = f.L.lha.material;
  f.root.traverse((m) => { if (m.isMesh && (m.material === tr || m.material === old || (m.material === tu && m.parent === f.che))) m.material = sk; });
  f.root.traverse((m) => { if (m.isMesh && m.material === tu) m.material = cloth; });
  const w = f.o.hipW, skirt = new THREE.Mesh(new THREE.CylinderGeometry(w * 0.56, w * 0.8, 0.34, 18, 1, true), cloth); skirt.scale.z = f.o.dep / w * 1.15; skirt.position.y = -0.2; f.pel.add(skirt);
  drape(f, { mat: lam(son ? '#a8552c' : '#16303a', { side: THREE.DoubleSide }), part: 'pel', at: [0, 0.02, f.o.dep * 0.6], back: -1, w0: 0.17, w1: 0.2, len: 0.5, slow });
  if (!son) { const band = new THREE.Mesh(new THREE.CylinderGeometry(f.o.headR * 1.1, f.o.headR * 1.1, 0.035, 18, 1, true), lam('#6a5a44', { side: THREE.DoubleSide })); band.position.y = 0.16 + f.o.headR; f.head.add(band); return; }
  const plate = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.24, 0.03), lam('#a07c34')); plate.position.set(0, f.o.torso * 0.62, f.o.dep * 0.53); f.che.add(plate);
  drape(f, { mat: lam('#6b4a2c', { side: THREE.DoubleSide }), part: 'che', at: [0, f.o.torso + 0.02, -f.o.dep * 0.5], back: 1, w0: f.o.shW * 0.9, w1: f.o.shW * 1.35, len: 0.95, slow });
}

export function dress(stage, seg) {
  const night = !seg.calm, gone = [], done = new Set(), dark = new THREE.Color();
  const slow = seg.life ?? 1; stage.fighters.forEach((f, i) => { living(f, i, slow); body(f, slow); });
  stage.scene.traverse((m) => {
    if (!m.isMesh || m.isInstancedMesh && !m.material.color) return; const k = m.material, g = m.geometry;
    if (k.isMeshBasicMaterial && k.fog === false && g.type === 'SphereGeometry') { if (k.side === THREE.BackSide) { if (night) m.material = new THREE.MeshBasicMaterial({ map: clouds(), side: THREE.BackSide, fog: false }); } else gone.push(m); return; }
    if (k.isMeshBasicMaterial && g.type === 'SphereGeometry' && k.color.getHexString() === 'ffffff') { m.material = k.clone(); m.material.color.set('#c7861f'); m.scale.multiplyScalar(0.7); }
    if (k.isMeshBasicMaterial && g.type === 'TorusGeometry') k.color.set('#5d7f86');
    if (night && g.type.startsWith('Plane') && k.color && k.color.getHexString() === '4b8f96') { const w = ridges(); w.repeat.set(g.parameters.width / 9, g.parameters.height / 5); m.material = lam('#8fa3a6', { map: w }); }
    if (g.type === 'ExtrudeGeometry' && [5, 9].includes(g.parameters.options.depth)) m.geometry = boatRoof(g);
    if (k.isMeshLambertMaterial && k.flatShading && !m.isInstancedMesh && g.attributes.position.count > 200) { const q = g.clone(); q.deleteAttribute('normal'); q.deleteAttribute('uv'); m.geometry = mergeVertices(q, 0.01); m.geometry.computeVertexNormals(); k.flatShading = false; k.needsUpdate = true; if (night && !done.has(k)) { done.add(k); k.color.lerp(dark.set('#2b3133'), 0.55); } }
  });
  gone.forEach((m) => m.removeFromParent());
  if (stage.inst.rock) stage.inst.rock.material = lam('#7d8a96', { flatShading: true });
  if (stage.inst.drop) stage.inst.drop.material = lam('#8fb4ba');
}
