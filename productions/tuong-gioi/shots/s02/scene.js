// Shot 02 "Màn Chống Muỗi Bà Kể / Grandmother's Mosquito-Net Tale" — Tưởng Giới papercraft.
// Paper spec: BRIEF childhood-memory bedroom in Dương Gian at night, inside a mosquito net; grandmother
// lifts/parts the side net telling Mỵ Châu–Trọng Thuỷ, 5-year-old Linh looks up asking why the king
// struck the princess. SUBJECT centre: the two seated figures at the bed's head end, grandma left
// holding the net bunch high, Linh right with hand rising to ask. STOCK cardstock warm.
// PALETTE (research row 2): net white #e9ead9, warm lamp gold #d9a441/bronze, wood browns #7a5636/#54381f,
// night blue #26356a outside the window, incense red #a83a2e accents; Linh plain cream checked cotton đồ bộ + blue-grey trousers, short bob; grandma dark bà ba.
// LIGHT night preset (cool moon key) + strong warm oil-lamp practical inside the net + altar glow.
// LENS fov 30 (interior fly-through), camera flies bedroom doorway partition net layer -> foot net ->
// along the bed length to a close two-shot. GROUND wooden plank floor + big woven chiếu mat with
// Đông Sơn border. LAYOUT partition wall with parted doorway nets z=11, bed along z (head at back wall),
// back wall with moon window + tale pictures + altar shelf, props both sides of the bed.
// MOTION autoOpen (already risen); side net swings open, grandma storytelling gestures, Linh's hand
// rises + face tilts up at the question beat (~4.3s), lamp flame flicker, incense smoke, curtain sway.
// LIFE dust motes in lamp light, mosquitoes outside the net, fireflies at the window, incense wisps.
// TYPES seated T-cross figures (local-pieces); net panels = printed grid cards on posts; bed = shell +
// horizontal mat card; walls = interior cards with window hole; partition = wall segments + net curtains.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, sunStar, bird, flamePiece, jarPiece, drumPiece } from '../../shared/pieces.js';
import { cardMesh, netPanelPiece, netBundlePiece, makeSeatedFigure, oilLampPiece, fanPiece, talePanelPiece, smokeWispPiece, interiorWallPiece, nightWindowPiece, pillowPiece, basketPiece, chestPiece } from './local-pieces.js';

const BED_TOP = 1.02;
const H = createHarness({
  ground: '#5d4630', stock: '#f3ead6', mood: 'night',
  bounds: { x0: -34, x1: 34, z0: -20, z1: 30 },
  view: { pitch: 42, dist: 38, fov: 30, target: [0, 2, -2] },
  testView: { dist: 12, target: [0, 2.0, -0.5] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 24, subject: [0, -3],
});
const { flags } = H;
let seedN = 1400; const ns = () => (seedN += 13);
// "Open already risen" (quality bar 6): autoOpen:true still springs every hinge from flat on restart
// (staggered ~0.1-1.8 s), so snap every popup handle to its open rest pose on the t=0 cue.
const popupHandles = [];
{ const origPopup = H.popup.bind(H); H.popup = (...a) => { const r = origPopup(...a); if (r && typeof r.reset === 'function') popupHandles.push(r); return r; }; }

// ---- printed floor: wood planks + woven chiếu mat with Đông Sơn border ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes }) => {
    const W = (H.bounds.x1 - H.bounds.x0) * ppu, Hh = (H.bounds.z1 - H.bounds.z0) * ppu;
    g.fillStyle = '#6b4f34'; g.fillRect(0, 0, W, Hh);
    // planks running along z
    for (let gx = H.bounds.x0, i = 0; gx < H.bounds.x1; gx += 3.4, i++) {
      g.fillStyle = P2.rgba(['#77593a', '#634832', '#705036'][i % 3], 0.55);
      g.fillRect(X(gx), 0, 3.4 * ppu, Hh);
    }
    washes(['#7d6244', '#5d4630'], {});
    // plank gaps + staggered joints + grain + knots
    g.strokeStyle = P2.rgba('#3a2814', 0.65); g.lineWidth = 0.09 * ppu;
    for (let gx = H.bounds.x0; gx <= H.bounds.x1; gx += 3.4) { g.beginPath(); g.moveTo(X(gx), 0); g.lineTo(X(gx), Hh); g.stroke(); }
    for (let gx = H.bounds.x0, i = 0; gx < H.bounds.x1; gx += 3.4, i++) for (let gz = H.bounds.z0 + (i % 3) * 3; gz < H.bounds.z1; gz += 9.5) { g.beginPath(); g.moveTo(X(gx), Z(gz)); g.lineTo(X(gx + 3.4), Z(gz)); g.stroke(); }
    for (let k = 0; k < 800; k++) {
      const x = H.bounds.x0 + rnd() * (H.bounds.x1 - H.bounds.x0), z = H.bounds.z0 + rnd() * (H.bounds.z1 - H.bounds.z0);
      g.strokeStyle = P2.rgba(rnd() < 0.6 ? '#4c3822' : '#96754e', 0.4); g.lineWidth = 0.06 * ppu;
      g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 0.3), Z(z + 1 + rnd() * 1.8)); g.stroke();
    }
    for (let k = 0; k < 70; k++) {
      const x = H.bounds.x0 + rnd() * 60, z = H.bounds.z0 + rnd() * 44;
      g.fillStyle = P2.rgba('#4c3822', 0.55); g.beginPath(); g.ellipse(X(x), Z(z), 0.22 * ppu, 0.3 * ppu, rnd() * 3, 0, 7); g.fill();
      g.fillStyle = P2.rgba('#8a6a44', 0.5); g.beginPath(); g.ellipse(X(x), Z(z), 0.1 * ppu, 0.14 * ppu, 0, 0, 7); g.fill();
    }
    // woven mat (chiếu) under and around the bed: checker weave + Đông Sơn border
    const mx0 = -7.6, mx1 = 7.6, mz0 = -8.2, mz1 = 6.4;
    g.fillStyle = '#b99a62'; g.fillRect(X(mx0), Z(mz0), (mx1 - mx0) * ppu, (mz1 - mz0) * ppu);
    const cell = 0.85;
    for (let gz = mz0; gz < mz1; gz += cell) for (let gx = mx0, i = 0; gx < mx1; gx += cell, i++) {
      g.fillStyle = P2.rgba(((Math.round((gz - mz0) / cell) + i) % 2) ? '#cdb27e' : '#a98c58', 0.5);
      g.fillRect(X(gx), Z(gz), cell * ppu, cell * ppu);
    }
    g.strokeStyle = '#7a4a3a'; g.lineWidth = 0.5 * ppu; g.strokeRect(X(mx0 + 0.45), Z(mz0 + 0.45), (mx1 - mx0 - 0.9) * ppu, (mz1 - mz0 - 0.9) * ppu);
    g.strokeStyle = '#e8d9ae'; g.lineWidth = 0.16 * ppu; g.strokeRect(X(mx0 + 0.95), Z(mz0 + 0.95), (mx1 - mx0 - 1.9) * ppu, (mz1 - mz0 - 1.9) * ppu);
    g.fillStyle = P2.rgba('#7a4a3a', 0.85);
    for (const [cx, cz] of [[mx0 + 1.5, mz0 + 1.5], [mx1 - 1.5, mz0 + 1.5], [mx0 + 1.5, mz1 - 1.5], [mx1 - 1.5, mz1 - 1.5]]) {
      sunStar(g, X(cx), Z(cz), 0.72 * ppu, 14);
      g.strokeStyle = P2.rgba('#7a4a3a', 0.8); g.lineWidth = 0.1 * ppu; g.beginPath(); g.arc(X(cx), Z(cz), 0.95 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + 0.4; g.save(); g.translate(X(cx) + Math.cos(a) * 1.25 * ppu, Z(cz) + Math.sin(a) * 1.25 * ppu); g.rotate(a + 1.9); g.scale(ppu, ppu); g.fillStyle = P2.rgba('#7a4a3a', 0.8); bird(g, 0, 0, 0.2, 0); g.restore(); }
      g.fillStyle = P2.rgba('#7a4a3a', 0.85);
    }
    // worn sheen on the mat + tiny flower sprigs outside the bed footprint
    washes(['#cdb27e'], { region: { x0: mx0, z0: mz0, x1: mx1, z1: mz1 } });
    for (let k = 0; k < 260; k++) {
      const x = mx0 + 0.3 + rnd() * (mx1 - mx0 - 0.6), z = mz0 + 0.3 + rnd() * (mz1 - mz0 - 0.6);
      if (Math.abs(x) < 3.7 && z > -6.6 && z < 3.4) continue; // under the bed
      g.fillStyle = P2.rgba(rnd() < 0.5 ? '#e8b7c2' : '#f2e6c8', 0.55);
      g.beginPath(); g.arc(X(x), Z(z), 0.07 * ppu, 0, 7); g.fill();
    }
    for (let k = 0; k < 700; k++) { const x = H.bounds.x0 + rnd() * 62, z = H.bounds.z0 + rnd() * 46; g.fillStyle = P2.rgba('#e8dcc2', 0.22); g.fillRect(X(x), Z(z), 2, 2); }
  });
}
printGround();

// ---- helpers ----
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
function cardIn(piece, seed, o = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: 56, seed, back: o.back || 'mirror', folds: [] });
  if (o.x !== undefined || o.y !== undefined || o.z !== undefined) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  m.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0);
  if (o.parent) o.parent.add(m);
  return m;
}
const woodPaint = (c1 = C.wood, c2 = C.woodDark) => (P) => { P.gradient(c1, c2, 0.45); P.felt(0.7); P.marks('tick', { color: P2.shade(c2, -0.3), alpha: 0.4, size: 0.08, angle: 1.35 }); P.draw((g) => { g.fillStyle = P2.rgba('#3a2814', 0.5); g.fillRect(-0.0, 0, 0.001, 0.001); }); };
const flames = [], smokePivots = [];
let grandmaFig, linhFig, sideNetPivot, grandmaParts, linhParts;

// bed-top mat print (horizontal card)
function bedMatPiece() {
  const paint = (P) => {
    P.gradient('#c9ae76', '#a98c58', 0.35); P.felt(0.8);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#8a6f42', 0.5); g.lineWidth = 0.045;
      for (let x = -3.1; x < 3.2; x += 0.42) { g.beginPath(); g.moveTo(x, 0.15); g.lineTo(x, 8.9); g.stroke(); }
      for (let y = 0.3; y < 9; y += 0.42) { g.beginPath(); g.moveTo(-3.15, y); g.lineTo(3.15, y); g.stroke(); }
      g.fillStyle = '#7a4a3a'; g.fillRect(-3.3, 0, 6.6, 0.3); g.fillRect(-3.3, 8.75, 6.6, 0.3); g.fillRect(-3.3, 0, 0.3, 9.05); g.fillRect(3.0, 0, 0.3, 9.05);
      g.fillStyle = '#5d6e46'; sunStar(g, 0, 4.5, 0.8, 14);
      g.strokeStyle = '#5d6e46'; g.lineWidth = 0.09; g.beginPath(); g.arc(0, 4.5, 1.15, 0, 7); g.stroke();
      g.fillStyle = '#7a4a3a'; for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; bird(g, Math.cos(a) * 1.45, 4.5 + Math.sin(a) * 1.45, 0.26, a + 1.85); }
    });
  };
  return [rectPts(6.6, 9.05), paint];
}
function quiltPiece(colA, colB) {
  const paint = (P) => {
    P.gradient(colA, colB, 0.35); P.felt(0.75);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#f2e6c8', 0.65); g.lineWidth = 0.06;
      for (let x = -1.5; x < 1.7; x += 0.55) { g.beginPath(); g.moveTo(x, 0.1); g.lineTo(x, 2.0); g.stroke(); }
      g.fillStyle = P2.rgba('#fdf6e8', 0.85);
      for (const [fx, fy] of [[-1.0, 1.4], [0.2, 1.1], [1.1, 1.5], [-0.4, 0.5], [0.8, 0.45]]) { g.beginPath(); g.arc(fx, fy, 0.09, 0, 7); g.fill(); g.fillStyle = '#e9b13c'; g.beginPath(); g.arc(fx, fy, 0.04, 0, 7); g.fill(); g.fillStyle = P2.rgba('#fdf6e8', 0.85); }
      g.fillStyle = P2.rgba(P2.shade(colB, -0.3), 0.8); g.fillRect(-1.65, 0, 3.3, 0.18);
    });
  };
  return [rectPts(3.3, 2.1), paint];
}
function bookPagePiece(tone) {
  const paint = (P) => {
    P.gradient(tone, P2.shade(tone, -0.12), 0.3); P.felt(0.7);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#54401f', 0.55); g.lineWidth = 0.045;
      for (let y = 0.35; y < 1.7; y += 0.24) { g.beginPath(); g.moveTo(0.15, y); g.lineTo(1.25 - ((y * 10) % 3) * 0.12, y); g.stroke(); }
      g.fillStyle = '#b83a4e'; g.beginPath(); g.arc(0.7, 1.62, 0.16, 0, 7); g.fill(); g.fillStyle = '#e9b13c'; sunStar(g, 0.7, 1.62, 0.1, 10);
    });
  };
  return [rectPts(1.4, 1.9), paint];
}
// areca palm in a pot (compact local builder, s01 recipe)
function arecaPot(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  cardIn([[[-0.55, 0], [0.55, 0], [0.42, 0.85], [0.5, 1.05], [-0.5, 1.05], [-0.42, 0.85]], (P) => { P.gradient('#8a5a44', '#65402e', 0.4); P.felt(0.7); P.draw((gg) => { gg.fillStyle = '#3f6d4e'; gg.fillRect(-0.5, 0.88, 1.0, 0.14); gg.fillStyle = '#e8dcc2'; for (let xx = -0.35; xx < 0.4; xx += 0.2) { gg.beginPath(); gg.arc(xx, 0.5, 0.045, 0, 7); gg.fill(); } }); }], ns(), { parent: g, back: 'kraft' });
  cardIn([[[-0.55, 0], [0.55, 0], [0.42, 0.85], [0.5, 1.05], [-0.5, 1.05], [-0.42, 0.85]], (P) => { P.gradient('#7d5240', '#5a3a2c', 0.4); }], ns(), { ry: -Math.PI / 2, parent: g, back: 'kraft' });
  const trunk = new H.THREE.Group(); trunk.position.y = 0.95; trunk.rotation.z = 0.07; g.add(trunk);
  const trunkPaint = (P) => { P.gradient('#8a7350', '#66522f', 0.5); P.felt(0.7); P.draw((gg) => { gg.fillStyle = '#4c3a20'; for (let yy = 0.3; yy < 2.6; yy += 0.45) gg.fillRect(-0.2, yy, 0.4, 0.08); }); };
  cardIn([trap(0.42, 0.24, 0, 2.7), trunkPaint], ns(), { parent: trunk, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.set(-0.18, 2.65, 0); trunk.add(crown);
  const frond = [[0, 0], [0.2, 0.6], [0.12, 1.7], [0, 2.4], [-0.12, 1.7], [-0.2, 0.6]];
  const frondPaint = (P) => { P.gradient('#5f7f43', '#3e582c', 0.4); P.felt(0.65); P.draw((gg) => { gg.strokeStyle = '#33491f'; gg.lineWidth = 0.06; gg.beginPath(); gg.moveTo(0, 0.08); gg.lineTo(0, 2.3); gg.stroke(); }); P.marks('tick', { color: P2.shade('#5f7f43', 0.35), alpha: 0.45, size: 0.08, angle: 0.85 }); };
  for (let i = 0; i < 7; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 7 * Math.PI * 2 + 0.3; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.8 - (i % 3) * 0.22; piv.add(tilt);
    cardIn([frond, frondPaint], ns(), { parent: tilt });
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 4.6 * s, { yaw, sway: 0.3, solid: 0.7 * s });
}
function bambooVase(x, z, s = 1) {
  const g = new H.THREE.Group();
  cardIn(jarPiece(1.1, 1.5), ns(), { parent: g, back: 'kraft' });
  const stalkPaint = (P) => { P.gradient('#6d8a4e', '#4c6636', 0.5); P.felt(0.65); P.draw((gg) => { gg.fillStyle = '#c9bd8a'; for (let yy = 0.5; yy < 3.4; yy += 0.85) gg.fillRect(-0.13, yy, 0.26, 0.08); }); };
  const leafPaint = (P) => { P.gradient('#8aa862', '#68854c', 0.4); P.felt(0.6); P.draw((gg) => { gg.strokeStyle = P2.rgba('#46603a', 0.65); gg.lineWidth = 0.04; for (const lx of [-0.42, -0.2, 0, 0.2, 0.42]) { gg.beginPath(); gg.moveTo(0, 0.04); gg.quadraticCurveTo(lx * 0.5, 0.3, lx, 0.58); gg.stroke(); } }); P.marks('dot', { color: P2.shade('#8aa862', 0.3), alpha: 0.4, size: 0.06, density: 0.35 }); };
  const leafTuft = [[-0.58, 0], [-0.54, 0.3], [-0.34, 0.5], [0, 0.62], [0.34, 0.5], [0.54, 0.3], [0.58, 0]]; // smooth leafy dome, no zigzag
  [[-0.3, 3.6, 0.14], [0.08, 4.2, -0.05], [0.4, 3.2, -0.18]].forEach(([ox, hh, lean], i) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 1.25, i * 0.14 - 0.14); piv.rotation.z = lean; g.add(piv);
    cardIn([trap(0.36, 0.2, 0, hh), stalkPaint], ns(), { parent: piv, back: 'kraft' });
    cardIn([leafTuft, leafPaint], ns(), { y: hh - 0.25, parent: piv });
    cardIn([leafTuft, leafPaint], ns(), { y: hh * 0.62, z: 0.08, ry: 0.7, parent: piv });
  });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 4.4 * s, { sway: 0.4, solid: 0.6 * s });
}

// ---- build the world (or the ?test cards) ----
if (flags.TEST) {
  grandmaFig = makeSeatedFigure(H, { kind: 'grandma', seed: 11, scaleF: 1.45 }); grandmaParts = grandmaFig.userData.parts;
  grandmaParts.armL.rotation.z = -2.15; grandmaParts.armR.rotation.z = 0.5; grandmaParts.armR.rotation.x = -0.35; grandmaParts.body.rotation.y = 0.25;
  grandmaParts.headG.rotation.y = 0.3;
  nodePopup(grandmaFig, -1.7, -0.6, 4.4, { yaw: 0.25, solid: 0.9 });
  linhFig = makeSeatedFigure(H, { kind: 'linh', seed: 12, scaleF: 1.45 }); linhParts = linhFig.userData.parts;
  linhParts.armR.rotation.z = 2.0; linhParts.headG.rotation.y = -0.18; linhParts.headG.rotation.x = -0.2;
  nodePopup(linhFig, 1.9, -0.4, 3.6, { yaw: -0.22, solid: 0.8 });
  const np = new H.THREE.Group(); cardIn(netPanelPiece(5, 4.4), ns(), { y: 0.3, parent: np }); nodePopup(np, -4.6, -3.2, 4.8, { yaw: 0.35, sway: 0.2 });
  const lp = new H.THREE.Group(); cardIn(oilLampPiece(1.15), ns(), { parent: lp, back: 'kraft' });
  const lf = new H.THREE.Group(); lf.position.y = 1.08; lp.add(lf); cardIn(flamePiece(0.5, 1.05), ns(), { parent: lf }); flames.push(lf);
  nodePopup(lp, 4.4, 1.2, 2.4, { yaw: -0.3, solid: 0.5 }); H.lamp(4.4, 2.2, 1.2, 1.2, 12); H.glowing(lp);
  const fp = new H.THREE.Group(); cardIn(fanPiece(), ns(), { y: 0.25, parent: fp }); nodePopup(fp, 3.4, -2.6, 1.8, { yaw: 0.5 });
  H.popup(...talePanelPiece('citadel', 2.6, 3.2), { x: 0.4, z: -6.4 });
  H.popup(...drumPiece(1.0), { x: -4.2, z: 2.0, scale: 1.4 });
} else {
  // ===== back wall with moon window, night backdrop, tale pictures, altar =====
  const winHole = [[2.5, 3.1], [8.6, 3.1], [8.6, 8.3], [2.5, 8.3]];
  H.popup(...interiorWallPiece(36, 15), { x: 0, z: -9.5, holes: [winHole], res: 0.8 });
  { // night garden behind the window
    const g = new H.THREE.Group(); cardIn(nightWindowPiece(8.4, 7.6), ns(), { y: 1.6, parent: g });
    nodePopup(g, 5.55, -11.6, 9.2, {});
  }
  { // window frame + mullions + open shutters
    const framePaint = woodPaint('#6d4a2c', '#4c3018');
    const mk = (pts, x, y, z, ry = 0, rz = 0) => { const gg = new H.THREE.Group(); cardIn([pts, framePaint], ns(), { parent: gg, back: 'kraft' }); gg.position.set(x, y, z); gg.rotation.set(0, ry, rz); H.scene.add(gg); return gg; };
    mk(rectPts(6.5, 0.34), 5.55, 8.3, -9.32); mk(rectPts(6.5, 0.34), 5.55, 2.78, -9.32);
    mk(rectPts(0.34, 5.5), 2.33, 3.05, -9.32); mk(rectPts(0.34, 5.5), 8.77, 3.05, -9.32);
    mk(rectPts(0.2, 5.2), 5.55, 3.1, -9.36); mk(rectPts(6.1, 0.2), 5.55, 5.45, -9.36);
    mk(rectPts(1.5, 5.1), 1.55, 3.15, -9.0, 0.85); mk(rectPts(1.5, 5.1), 9.55, 3.15, -9.0, -0.85);
  }
  // tale pictures hanging centre-left above the headboard
  for (const [kind, x, y] of [['citadel', -1.6, 4.6], ['feather', 1.35, 4.6], ['pearl', -4.55, 4.6]]) {
    const g = new H.THREE.Group(); cardIn(talePanelPiece(kind, 2.5, 3.1), ns(), { parent: g });
    g.position.set(x, y, -9.28); H.scene.add(g);
  }
  { // ancestor altar shelf (left) with incense bowl, sticks, fruit, candle, framed picture above
    const g = new H.THREE.Group(); g.position.set(-8.2, 3.5, -9.1); H.scene.add(g);
    cardIn([rectPts(4.4, 0.16), woodPaint()], ns(), { y: 0.55, parent: g, back: 'kraft' });
    for (const lx of [-1.9, 1.9]) cardIn([rectPts(0.16, 0.6), woodPaint(C.woodDark, '#3a2814')], ns(), { x: lx, parent: g, back: 'kraft' });
    cardIn([[[-0.62, 0], [0.62, 0], [0.5, 0.42], [0.3, 0.55], [-0.3, 0.55], [-0.5, 0.42]], (P) => { P.gradient('#9c7a3a', '#6e5226', 0.4); P.draw((gg) => { gg.fillStyle = '#3d2c14'; gg.fillRect(-0.3, 0.42, 0.6, 0.1); }); }], ns(), { x: -1.2, y: 0.71, parent: g, back: 'kraft' });
    for (let i = 0; i < 5; i++) { // incense sticks with red tips
      const a = (i - 2) * 0.1;
      const st = new H.THREE.Group(); st.position.set(-1.2 + (i - 2) * 0.11, 1.05, 0.05); st.rotation.z = a; g.add(st);
      cardIn([rectPts(0.045, 0.85), (P) => { P.gradient('#8a6a44', '#6d5136', 0.3); P.draw((gg) => { gg.fillStyle = '#c73a30'; gg.fillRect(-0.023, 0.72, 0.046, 0.13); }); }], ns(), { parent: st });
    }
    for (let i = 0; i < 3; i++) { // smoke wisps above the bowl (animated)
      const piv = new H.THREE.Group(); piv.position.set(-1.2 + (i - 1) * 0.35, 1.75, 0.05); piv.rotation.y = i * 0.9; g.add(piv);
      cardIn(smokeWispPiece(0.4 + (i % 2) * 0.12), ns(), { parent: piv });
      smokePivots.push({ piv, phase: i * 1.7, baseY: piv.position.y });
    }
    cardIn([ell(0, 0.3, 0.55, 0.16, 18), (P) => { P.gradient('#c9a45c', '#9c7a3a', 0.4); P.draw((gg) => { gg.fillStyle = '#e8762a'; gg.beginPath(); gg.arc(-0.22, 0.42, 0.14, 0, 7); gg.arc(0.05, 0.5, 0.15, 0, 7); gg.arc(0.3, 0.4, 0.13, 0, 7); gg.fill(); gg.fillStyle = '#d9b13c'; gg.beginPath(); gg.arc(-0.08, 0.55, 0.11, 0, 7); gg.fill(); }); }], ns(), { x: 0.7, y: 0.71, parent: g, back: 'kraft' }); // fruit plate
    const cf = new H.THREE.Group(); cf.position.set(1.7, 1.15, 0.05); g.add(cf); cardIn(flamePiece(0.3, 0.65), ns(), { parent: cf }); flames.push(cf); H.glowing(g);
    cardIn([rectPts(0.22, 0.45), woodPaint()], ns(), { x: 1.7, y: 0.71, parent: g, back: 'kraft' }); // candle holder
    cardIn([rectPts(2.2, 2.7), (P) => { P.gradient('#6d4a2c', '#4c3018', 0.4); P.felt(0.6); P.draw((gg) => { gg.fillStyle = '#e8dcc2'; gg.fillRect(-0.82, 0.3, 1.64, 2.1); gg.fillStyle = '#54401f'; gg.beginPath(); gg.ellipse(0, 1.55, 0.34, 0.42, 0, 0, 7); gg.fill(); gg.fillStyle = '#ead9a8'; sunStar(gg, 0, 1.05, 0.3, 12); }); }], ns(), { x: -0.4, y: 2.0, parent: g }); // framed ancestor picture
    H.lamp(-8.2, 4.8, -8.4, 0.75, 11);
  }
  // side walls (dollhouse room box)
  { const wp = interiorWallPiece(21, 12); const wm = H.printed(wp[0], wp[1], { cross: true, res: 0.8 }); H.popup(wp[0], null, { x: -11.4, z: 0.5, yaw: Math.PI / 2 + 0.06, materials: wm, res: 0.8 }); }
  { const wp = interiorWallPiece(21, 12); const wm = H.printed(wp[0], wp[1], { cross: true, res: 0.8 }); H.popup(wp[0], null, { x: 11.4, z: 0.5, yaw: -Math.PI / 2 - 0.06, materials: wm, res: 0.8 }); }

  // ===== partition with doorway at z=11 (first fly-through layer) =====
  H.popup(...interiorWallPiece(9, 12.5), { x: -9.3, z: 11, res: 0.8 });
  H.popup(...interiorWallPiece(9, 12.5), { x: 9.3, z: 11, res: 0.8 });
  { // doorway lintel + parted doorway net curtains (second layer reads through the gap)
    const g = new H.THREE.Group(); H.scene.add(g);
    cardIn([rectPts(8.2, 0.7), woodPaint('#6d4a2c', '#4c3018')], ns(), { y: 9.3, z: 11, parent: g, back: 'kraft' });
    for (const sx of [-1, 1]) { // rolled bundle along the top of each curtain
      cardIn(netBundlePiece(2.6), ns(), { x: sx * 3.55, y: 7.4, z: 11, rz: sx * Math.PI / 2 - 0.12, parent: g });
    }
  }
  for (const sx of [-1, 1]) {
    const g = new H.THREE.Group(); cardIn(netPanelPiece(3.1, 6.4, '#e3e6d2'), ns(), { y: 0.4, parent: g });
    nodePopup(g, sx * 3.15, 11.15, 7.0, { yaw: sx * -0.62, sway: 0.14 }); // curtains parted, angled toward the room
  }

  // ===== the wooden bed (head at back wall, foot toward camera) =====
  {
    const bed = new H.THREE.Group(); H.scene.add(bed);
    const bedWood = woodPaint('#7a5636', '#54381f');
    cardIn([rectPts(6.6, BED_TOP), bedWood], ns(), { z: 3.0, parent: bed, back: 'kraft' }); // foot face
    for (const sx of [-1, 1]) cardIn([rectPts(9.2, BED_TOP), bedWood], ns(), { x: sx * 3.3, z: -1.6, ry: sx * Math.PI / 2, parent: bed, back: 'kraft' }); // side faces
    cardIn([rectPts(6.6, BED_TOP), bedWood], ns(), { z: -6.2, ry: Math.PI, parent: bed, back: 'kraft' }); // head face
    cardIn(bedMatPiece(), ns(), { y: BED_TOP, z: 3.0, rx: -Math.PI / 2, parent: bed, back: 'kraft' }); // woven mat top
    for (const [lx, lz] of [[-3.0, 2.6], [3.0, 2.6], [-3.0, -5.8], [3.0, -5.8]]) cardIn([rectPts(0.34, 0.62), woodPaint(C.woodDark, '#3a2814')], ns(), { x: lx, y: -0.5, z: lz, parent: bed, back: 'kraft' });
    // headboard with sun-star medallion
    cardIn([rectPts(6.6, 3.3), (P) => { P.gradient('#7a5636', '#54381f', 0.35); P.felt(0.7); P.draw((gg) => { gg.fillStyle = '#3a2814'; for (const px of [-2.2, -0.75, 0.75, 2.2]) gg.fillRect(px, 0.15, 0.14, 3.0); gg.fillStyle = '#c9a45c'; gg.fillRect(-3.3, 3.02, 6.6, 0.16); gg.fillStyle = '#9c7a3a'; gg.beginPath(); gg.arc(0, 2.55, 0.44, 0, 7); gg.fill(); gg.fillStyle = '#d9a441'; sunStar(gg, 0, 2.55, 0.3, 14); gg.fillStyle = '#6e5226'; for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + 0.4; bird(gg, Math.cos(a) * 0.72, 2.55 + Math.sin(a) * 0.72, 0.15, a + 1.85); } }); }], ns(), { y: 0.5, z: -6.15, parent: bed, back: 'kraft' });
    // low footboard rail
    cardIn([rectPts(6.6, 0.5), woodPaint()], ns(), { y: 1.45, z: 3.12, parent: bed, back: 'kraft' });
    // pillows leaning at the head
    for (const sx of [-1, 1]) cardIn(pillowPiece(1.9, 1.15), ns(), { x: sx * 1.75, y: BED_TOP + 0.12, z: -5.35, rx: -0.22, parent: bed });
    // folded quilt stack at the foot (foreground layer inside the net)
    cardIn(quiltPiece('#7a9a8a', '#55705f'), ns(), { x: -1.35, y: BED_TOP + 0.06, z: 2.35, rx: -Math.PI / 2, parent: bed, back: 'mirror' });
    cardIn(quiltPiece('#c46a5a', '#9a4a3e'), ns(), { x: -1.3, y: BED_TOP + 0.24, z: 2.3, rx: -Math.PI / 2, parent: bed, back: 'mirror' });
    cardIn(quiltPiece('#e0b96a', '#b8934a'), ns(), { x: -1.4, y: BED_TOP + 0.42, z: 2.4, rx: -Math.PI / 2, parent: bed, back: 'mirror' });
    // open story book on the mat between the figures
    const bk = new H.THREE.Group(); bk.position.set(0.25, BED_TOP + 0.1, -1.55); bk.rotation.y = 0.35; bed.add(bk);
    cardIn(bookPagePiece('#f2e6c8'), ns(), { x: -0.72, rx: -Math.PI / 2, parent: bk });
    cardIn(bookPagePiece('#ead9ae'), ns(), { x: 0.72, rx: -Math.PI / 2, parent: bk });
    // palm-leaf fan leaning on the bed's right edge
    cardIn(fanPiece(0.95, 1.5), ns(), { x: 3.05, y: BED_TOP + 0.02, z: 0.9, ry: -0.45, rz: 0.22, parent: bed });
    // quilt draped over the camera side of the bed (fills the end frame's right edge)
    cardIn(quiltPiece('#9a7fc4', '#6a4a9c'), ns(), { x: 3.38, y: 0.3, z: -1.1, ry: Math.PI / 2, parent: bed, back: 'kraft' });
  }

  // ===== mosquito net: posts, rails, head panel, side panels, parted foot panels =====
  {
    const netG = new H.THREE.Group(); netG.position.set(0, 0, -1.6); H.scene.add(netG);
    const postPaint = woodPaint('#6d4a2c', '#4c3018');
    for (const [px, pz] of [[-3.15, -4.3], [3.15, -4.3], [-3.15, 4.35], [3.15, 4.35]]) {
      cardIn([rectPts(0.24, 6.9), postPaint], ns(), { x: px, y: 0, z: pz, parent: netG, back: 'kraft' });
      cardIn([rectPts(0.24, 6.9), postPaint], ns(), { x: px, y: 0, z: pz, ry: Math.PI / 2, parent: netG, back: 'kraft' });
      cardIn([ell(0, 0.16, 0.2, 0.16, 14), (P) => { P.fill(C.bronze); }], ns(), { x: px, y: 6.9, z: pz, parent: netG });
    }
    for (const sx of [-1, 1]) cardIn([rectPts(8.8, 0.2), postPaint], ns(), { x: sx * 3.15, y: 6.55, z: 0, ry: Math.PI / 2, parent: netG, back: 'kraft' }); // side rails
    cardIn([rectPts(6.5, 0.2), postPaint], ns(), { y: 6.55, z: -4.3, parent: netG, back: 'kraft' }); // head rail
    cardIn([rectPts(6.5, 0.2), postPaint], ns(), { y: 6.55, z: 4.35, parent: netG, back: 'kraft' }); // foot rail
    // rolled top net bundle along the head rail
    cardIn(netBundlePiece(3.2), ns(), { x: -3.0, y: 6.3, z: -4.3, rz: Math.PI / 2 - 0.06, parent: netG });
  }
  { // head net panel behind the figures (pale backdrop layer)
    const g = new H.THREE.Group(); cardIn(netPanelPiece(6.2, 5.3, '#dfe3d2'), ns(), { y: BED_TOP - 0.05, parent: g });
    nodePopup(g, 0, -5.85, 6.3, { yaw: 0, sway: 0.05 });
    // small feather-tale card pinned on the head net between the two heads (fills end-frame centre-top)
    const tp = new H.THREE.Group(); tp.position.set(0.1, 4.55, -5.72); H.scene.add(tp);
    cardIn(talePanelPiece('feather', 1.5, 1.75), ns(), { parent: tp });
  }
  { // right side panel (static, tucked)
    const g = new H.THREE.Group(); cardIn(netPanelPiece(4.6, 5.2, '#e3e6d2'), ns(), { y: BED_TOP - 0.02, parent: g });
    nodePopup(g, 3.18, -3.5, 6.2, { yaw: Math.PI / 2, sway: 0.06 });
  }
  { // left side panel on a pivot by grandma's raised hand — swings open as she lifts it
    const holder = new H.THREE.Group(); holder.position.set(-3.18, 0, -3.5); holder.rotation.y = -Math.PI / 2; H.scene.add(holder);
    sideNetPivot = new H.THREE.Group(); sideNetPivot.position.set(-2.25, BED_TOP, 0.06); holder.add(sideNetPivot);
    cardIn(netPanelPiece(4.6, 5.2, '#e9ead9'), ns(), { x: 2.3, parent: sideNetPivot });
    // gathered bunch of net at her raised hand (reads as bunched cloth, not a shard)
    const bunch = new H.THREE.Group(); bunch.position.set(-3.34, 3.35, -3.52); bunch.rotation.z = 0.28; H.scene.add(bunch);
    cardIn(netPanelPiece(1.2, 2.1, '#e9ead9'), ns(), { parent: bunch });
  }
  for (const sx of [-1, 1]) { // foot net panels tied open at the foot posts (camera passes between; wide opening so grandma's raised arm shows at mid)
    const g = new H.THREE.Group(); cardIn(netPanelPiece(2.4, 5.1, '#e9ead9'), ns(), { y: BED_TOP - 0.02, parent: g });
    nodePopup(g, sx * 2.72, 2.95, 6.1, { yaw: sx * 1.18, sway: 0.12 });
  }

  // ===== the tale-telling: grandmother + little Linh seated at the head end =====
  grandmaFig = makeSeatedFigure(H, { kind: 'grandma', seed: 21, scaleF: 1.48 }); grandmaParts = grandmaFig.userData.parts;
  { const p = grandmaParts; p.armL.rotation.z = -2.15; p.armL.rotation.x = -0.12; p.armR.rotation.x = -0.35; p.armR.rotation.z = 0.5; p.headG.rotation.y = 0.3; p.headG.rotation.x = 0.03; p.body.rotation.x = 0.03; }
  { const wrap = new H.THREE.Group(); grandmaFig.position.y = BED_TOP + 0.04; wrap.add(grandmaFig); nodePopup(wrap, -1.75, -3.55, 5.2, { yaw: 0.3, solid: 0.95 }); }
  linhFig = makeSeatedFigure(H, { kind: 'linh', seed: 22, scaleF: 1.48 }); linhParts = linhFig.userData.parts;
  { const p = linhParts; p.armR.rotation.z = 1.25; p.armR.rotation.x = -0.25; p.armL.rotation.x = -0.4; p.armL.rotation.z = 0.3; p.headG.rotation.y = -0.18; p.headG.rotation.x = -0.1; }
  { const wrap = new H.THREE.Group(); linhFig.position.y = BED_TOP + 0.04; wrap.add(linhFig); nodePopup(wrap, 1.65, -3.35, 4.4, { yaw: -0.18, solid: 0.85 }); }

  // ===== dressing both sides of the bed (sharp-band density) =====
  { // side table right with oil lamp + teapot tray
    const g = new H.THREE.Group(); g.position.set(5.1, 0, -2.1); g.rotation.y = -0.18; H.scene.add(g);
    cardIn([rectPts(2.3, 0.14), woodPaint()], ns(), { y: 1.5, parent: g, back: 'kraft' });
    cardIn([[rectPts(2.3, 1.5)[0]], woodPaint()], ns(), { y: 0, parent: g, back: 'kraft' });
    for (const lx of [-0.95, 0.95]) cardIn([rectPts(0.16, 1.5), woodPaint(C.woodDark, '#3a2814')], ns(), { x: lx, parent: g, back: 'kraft' });
    cardIn([rectPts(1.5, 0.1), woodPaint()], ns(), { x: -0.2, y: 1.66, rx: -Math.PI / 2, parent: g }); // tray
    cardIn(oilLampPiece(1.05), ns(), { x: 0.55, y: 1.72, parent: g, back: 'kraft' });
    const fl = new H.THREE.Group(); fl.position.set(0.55, 2.72, 0.04); g.add(fl); cardIn(flamePiece(0.46, 0.95), ns(), { parent: fl }); flames.push(fl);
    cardIn([[[-0.3, 0], [0.05, 0.42], [0.3, 0.3], [0.42, 0.1], [0.18, 0], [-0.1, -0.05]], (P) => { P.gradient('#8a6a58', '#654a3e', 0.4); P.draw((gg) => { gg.fillStyle = '#3a2820'; gg.fillRect(-0.28, -0.02, 0.55, 0.1); gg.strokeStyle = '#3a2820'; gg.lineWidth = 0.05; gg.beginPath(); gg.arc(0.38, 0.16, 0.13, -1.2, 1.2); gg.stroke(); }); }], ns(), { x: -0.55, y: 1.72, parent: g }); // teapot
    for (const cx of [-0.15, 0.18]) cardIn([[[-0.13, 0], [0.13, 0], [0.1, 0.2], [-0.1, 0.2]], (P) => { P.gradient('#e8dcc2', '#c4b088', 0.35); P.draw((gg) => { gg.fillStyle = '#7a5636'; gg.fillRect(-0.1, 0.14, 0.2, 0.045); }); }], ns(), { x: cx, y: 1.72, parent: g }); // teacups
    H.lamp(5.1, 3.0, -2.1, 1.6, 17); H.glowing(g);
  }
  { // bronze drum as a book stool, left of the bed
    H.popup(...drumPiece(1.05), { x: -5.3, z: -0.6, yaw: 0.35, scale: 1.55 });
    const g = new H.THREE.Group(); g.position.set(-5.3, 2.85, -0.6); g.rotation.y = 0.3; H.scene.add(g);
    const bookCols = [['#a83a2e', '#7d2a20'], ['#3f6d4e', '#2d5238'], ['#d9a441', '#b07f2a']];
    bookCols.forEach(([a, b], i) => cardIn([rectPts(1.5 - i * 0.12, 1.05 - i * 0.06), (P) => { P.gradient(a, b, 0.35); P.felt(0.6); P.draw((gg) => { gg.strokeStyle = P2.rgba('#f2e6c8', 0.8); gg.lineWidth = 0.05; gg.strokeRect(-0.55, 0.14, 1.1, 0.75); }); }], ns(), { y: i * 0.16, rx: -Math.PI / 2, parent: g }));
  }
  bambooVase(-6.2, 0.4, 0.95);
  arecaPot(7.0, -6.9, 1.25, -0.5);
  arecaPot(-8.6, -5.2, 1.05, 0.7);
  { // laundry basket + chest at the foot sides
    const g = new H.THREE.Group(); cardIn(basketPiece(1.7, 1.3), ns(), { parent: g }); cardIn(basketPiece(1.7, 1.3), ns(), { ry: Math.PI / 2, parent: g, back: 'kraft' });
    g.scale.setScalar(1.35); nodePopup(g, 5.4, 2.4, 2.0, { yaw: -0.4, solid: 0.8 });
    const c = new H.THREE.Group(); cardIn(chestPiece(2.7, 1.45), ns(), { parent: c }); cardIn([rectPts(2.7, 0.3), woodPaint()], ns(), { y: 1.42, parent: c, back: 'kraft' });
    const cw = new H.THREE.Group(); cw.position.set(-4.9, 0, 4.3); cw.rotation.y = 0.35; cw.add(c); H.scene.add(cw);
  }
  { // water jar + ladle right of the headboard
    H.popup(...jarPiece(1.35, 1.9), { x: 5.6, z: -6.4, yaw: 0.4, scale: 1.5 });
    const g = new H.THREE.Group(); g.position.set(5.6, 2.6, -6.4); H.scene.add(g);
    cardIn([[[-0.09, 0], [0.09, 0], [0.06, 0.75], [-0.06, 0.75]], (P) => { P.fill('#7a5636'); }], ns(), { rz: 0.5, parent: g });
    cardIn([ell(0, 0.13, 0.17, 0.11, 14), (P) => { P.gradient('#9c7a3a', '#6e5226', 0.4); }], ns(), { x: 0.42, y: 0.62, parent: g });
  }
  { // slippers + small mat tray with cups on the floor at the bed foot
    const shoePaint = (P) => { P.gradient('#8a2e3a', '#651f2a', 0.4); P.felt(0.6); P.draw((gg) => { gg.fillStyle = '#f2d8c8'; gg.beginPath(); gg.ellipse(0, 0.16, 0.12, 0.07, 0, 0, 7); gg.fill(); }); };
    for (const [sx, sz, ry] of [[1.1, 4.1, 0.2], [1.7, 4.25, -0.3]]) {
      const g = new H.THREE.Group(); g.position.set(sx, 0.03, sz); g.rotation.y = ry; H.scene.add(g);
      cardIn([rectPts(0.42, 0.95), shoePaint], ns(), { rx: -Math.PI / 2, parent: g });
    }
    const tray = new H.THREE.Group(); tray.position.set(-5.6, 0.04, 1.6); tray.rotation.y = 0.4; H.scene.add(tray);
    cardIn([rectPts(1.7, 1.1), woodPaint()], ns(), { rx: -Math.PI / 2, parent: tray });
    for (const cx of [-0.4, 0.05, 0.5]) cardIn([[[-0.14, 0], [0.14, 0], [0.11, 0.22], [-0.11, 0.22]], (P) => { P.gradient('#e8dcc2', '#c4b088', 0.35); P.draw((gg) => { gg.fillStyle = '#7a5636'; gg.fillRect(-0.11, 0.16, 0.22, 0.05); }); }], ns(), { x: cx, y: 0.02, parent: tray });
  }
  H.lamp(0, 4.6, -3.4, 0.55, 13); // soft warm pool over the bed (lamp spill)
}

// ---- life: lamp dust, mosquitoes outside the net, fireflies at the window ----
{
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 43, wind: [0.5, 0.35] });
  life.motes({ count: 34, colors: ['#ffd98a', '#ffe9b8'], size: [0.04, 0.1], speed: [0.15, 0.4], height: [1.2, 4.6], rise: 0.35, glow: 0.8, night: 0.6 });
  life.flyers({ count: 9, colors: ['#e8e2cc'], size: 0.09, anchors: [[-5.5, 2], [5.5, -4], [-4.5, -7]], roam: 2.4, height: [2, 4.4], night: 0.7 });
  life.flyers({ count: 6, colors: ['#ffd98a'], size: 0.08, glow: 1, anchors: [[5.5, -8]], roam: 3, height: [3, 6.5], night: 1 });
  life.setNight(1); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- film wiring: fly-through camera (doorway net -> foot net -> along the bed), beats ----
const glide = glideSchedule({ duration: 6, fps: 60, holdStart: 0.3, easeIn: 1.2, easeOut: 1.3, holdEnd: 0.4 });
const V3 = (a) => new H.THREE.Vector3(a[0], a[1], a[2]);
const posCurve = new H.THREE.CatmullRomCurve3([V3([-2.5, 15, 28]), V3([-1.5, 11.5, 19]), V3([0, 9, 12.6]), V3([1.8, 7.2, 6.5]), V3([2.0, 6.3, 3.2])], false, 'centripetal');
const tgtCurve = new H.THREE.CatmullRomCurve3([V3([0, 2, -2]), V3([-0.3, 2.6, -3]), V3([-0.4, 3, -3.5]), V3([-0.4, 3.2, -3.6]), V3([-0.3, 3.3, -3.6])], false, 'centripetal');
const camAt = (t) => {
  const u = glide(Math.min(6, Math.max(0, t)));
  const pos = posCurve.getPoint(u), tgt = tgtCurve.getPoint(u);
  pos.x += Math.sin(t * 0.55) * 0.1; pos.y += Math.sin(t * 0.8 + 1) * 0.07;
  return { u, pos: pos.toArray(), tgt: tgt.toArray() };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const p = c.pos, tg = c.tgt; const dx = p[0] - tg[0], dy = p[1] - tg[1], dz = p[2] - tg[2]; const d = Math.hypot(dx, dy, dz); return { pos: p, dist: d, pitchDeg: Math.asin(dy / d) * 180 / Math.PI }; }, { duration: 6, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  const fu = c.u;
  ctx.setFocus(-0.3 * fu, 2.6 + 1.2 * fu, -3 - 0.6 * fu); // focus travels room -> the two faces
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0, () => { for (const h of popupHandles) { try { h.reset(1); } catch (e) { /* handle already settled */ } } }); // already risen: no rise-from-flat
H.cue(0.9, () => H.recordFlap({ size: 0.22, up: true, pan: -0.3, distance: 7, key: 'netlift' }));
H.cue(2.4, () => H.recordFlap({ size: 0.14, up: true, pan: 0.1, distance: 7, key: 'telling' }));
H.cue(4.35, () => H.recordFlap({ size: 0.26, up: true, pan: 0.25, distance: 6, key: 'question' }));

// deterministic beats on the fixed clock
H.onStep((t) => {
  const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
  if (grandmaParts) {
    const p = grandmaParts;
    p.armL.rotation.z = -2.15 + Math.sin(t * 0.85) * 0.045; // raised hand holding the lifted net (out to her left)
    p.armL.rotation.x = -0.12 + Math.sin(t * 0.7 + 1) * 0.04;
    p.armR.rotation.x = -0.35 + Math.sin(t * 1.5) * 0.1; // storytelling gesture toward Linh
    p.armR.rotation.z = 0.5 + Math.sin(t * 1.15 + 0.7) * 0.13;
    p.headG.rotation.x = 0.03 + Math.sin(t * 1.25) * 0.055;
    p.headG.rotation.y = 0.3 + Math.sin(t * 0.6) * 0.05;
    p.body.rotation.x = 0.03 + Math.sin(t * 1.1) * 0.015;
  }
  if (linhParts) {
    const p = linhParts;
    const q = sm((t - 2.9) / 1.1); // the question builds
    const bounce = Math.exp(-Math.pow((t - 4.35) * 3, 2)) * 0.05;
    p.armR.rotation.z = 1.25 + 0.85 * q + Math.sin(t * 2) * 0.03; // hand rises out to her right to ask
    p.armR.rotation.x = -0.25 - 0.25 * q;
    p.headG.rotation.x = -0.1 - 0.16 * q + Math.sin(t * 1.8) * 0.02; // face tilts up to grandma
    p.headG.rotation.y = -0.18 + Math.sin(t * 0.9) * 0.03;
    p.body.rotation.x = 0.02 + 0.05 * q - bounce;
    p.body.rotation.z = 0.06 * q;
  }
  if (sideNetPivot) sideNetPivot.rotation.y = -0.5 * sm((t - 0.4) / 1.8) + Math.sin(t * 0.9) * 0.03; // net parted and held open
  for (const s2 of smokePivots) { s2.piv.rotation.z = Math.sin(t * 0.8 + s2.phase) * 0.13; s2.piv.position.y = s2.baseY + Math.sin(t * 0.5 + s2.phase) * 0.09; }
  flames.forEach((f, i) => { f.rotation.z = Math.sin(t * 7 + i * 1.7) * 0.06; f.rotation.x = Math.sin(t * 5.3 + i) * 0.04; });
});

H.start();
