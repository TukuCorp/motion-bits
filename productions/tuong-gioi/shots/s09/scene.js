// Shot 09 "Gặp Cuội Dưới Trăng / Meeting Cuội under the Moon" — Tưởng Giới papercraft.
// Paper spec: BRIEF forest path/clearing under a huge moon in Tưởng Giới; Linh and Cuội sit
// facing each other on a woven mat, Cuội turns and points toward Làng Đa (and the Great Banyan
// beyond it) at back-right; Chị Hằng's silhouette stands on the big moon behind them.
// Palette (row 10): moon silver, indigo night, leaf greens, paper-lantern gold, Linh's white top.
// LENS fov 26, pitch ~43, PULL-BACK dist 17.5 -> 37 (heroes fill the middle third at the start,
// the pull-back reveals moon + silhouette + village + banyan). GROUND printed night dirt path
// curving NE to the village, woven mat, dense leaf litter. MOTION autoOpen (already risen);
// Cuội raises his pointing arm ~0.9-1.8 s and holds it (two emphatic pulses), heads turn to
// follow; lanterns sway/flicker, fireflies, low mist. TYPES seated T-cross figures; moon disc
// backdrop; silhouette cards on the moon; village houses + banyan cross groups; lantern poles.
// SOUND paper flaps on the point gesture. QA stills t=0.8/2.5/4.9 + clip 5 s 60 fps, night measure.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, moonPiece, jarPiece, sunStar, bird } from '../../shared/pieces.js';
import { LC, cardMesh, makeCuoiFigure, linhSeatedBasePiece, moonSilverPiece, hangSilhouettePiece, rabbitSilhouettePiece, paperLanternPiece, villageHousePiece, banyanCanopyPiece, banyanTrunkPiece, bushPiece, fernPiece, mushroomPiece, signpostPiece, bananaLeafPiece, tallGrassPiece, strawStackPiece, shrinePiece } from './local-pieces.js';
import { makeModernFigure } from '../s04/local-pieces.js';

const CUOI = [-2.5, -0.4], LINH = [2.3, 0.55];
const H = createHarness({
  ground: '#2c3a34', stock: '#efe6d2', mood: 'night',
  bounds: { x0: -58, x1: 58, z0: -52, z1: 36 },
  view: { pitch: 37, dist: 21, fov: 26, target: [-0.2, 1.8, 0.2] },
  testView: { dist: 17, target: [0.3, 2.2, 0] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 24, subject: LINH,
});
const { flags } = H;
let seedN = 900; const ns = () => (seedN += 13);
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
function keyLerp(u, keys) {
  for (let i = 1; i < keys.length; i++) if (u <= keys[i][0]) { const [u0, v0] = keys[i - 1], [u1, v1] = keys[i]; return lerp(v0, v1, sm((u - u0) / (u1 - u0))); }
  return keys[keys.length - 1][1];
}

// ---- printed ground: night clearing, woven mat, NE path to Làng Đa, leaf litter ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = '#5d7052'; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#4d6a8c', '#607c7e', '#546e4c', '#6f8762'], {});
    // bold leaf-litter patches everywhere: small, opaque, extreme values (edges in every 32px block)
    for (let k = 0; k < 4700; k++) {
      const x = -38 + rnd() * 76, z = -44 + rnd() * 74, r = (0.16 + rnd() * 0.42) * ppu;
      g.fillStyle = P2.rgba(['#cfe0b8', '#22331a', '#d9b84a', '#5d7d42', '#1e2e18', '#8aa86a'][Math.floor(rnd() * 6)], 0.82 + rnd() * 0.18);
      g.beginPath(); g.ellipse(X(x), Z(z), r, r * (0.45 + rnd() * 0.35), rnd() * 3, 0, 7); g.fill();
    }
    // short cross-hatch strokes, pale and dark, full strength
    for (let k = 0; k < 4000; k++) {
      const x = -38 + rnd() * 76, z = -44 + rnd() * 74, a = rnd() * 3.2, len = (0.4 + rnd() * 0.55) * ppu;
      g.strokeStyle = P2.rgba(rnd() < 0.5 ? '#e6eecf' : '#1e2e18', 0.75 + rnd() * 0.25); g.lineWidth = (0.07 + rnd() * 0.05) * ppu; g.lineCap = 'round';
      g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x) + Math.cos(a) * len, Z(z) + Math.sin(a) * len * 0.7); g.stroke();
    }
    // moonlit pale blotches (torn paper pools of silvered light)
    const blot = (cx, cz, r, col, a) => torn(Array.from({ length: 24 }, (_, i) => { const ang = i / 24 * Math.PI * 2, rr = r * (1 + 0.2 * Math.sin(ang * 3 + cx)); return [cx + Math.cos(ang) * rr, cz + Math.sin(ang) * rr * 0.8]; }), P2.rgba(col, a), 'rgba(0,0,0,0)');
    blot(-3, -6, 7, '#a3b2cc', 0.30); blot(4, 3, 6, '#a3b2cc', 0.24); blot(9, -14, 6, '#a3b2cc', 0.22); blot(-8, 5, 5, '#93a2c0', 0.20); blot(0, -18, 8, '#93a2c0', 0.18); blot(-12, -10, 6, '#93a2c0', 0.18);
    // forest path: pale worn earth curving from foreground through the clearing to Làng Đa (NE)
    const pathPts = [];
    for (let t = 0; t <= 1.001; t += 0.03) { const z = 26 - t * 48, x = Math.sin(t * 4.4) * 3.2 + t * t * 13 - 1; pathPts.push([x, z]); }
    g.strokeStyle = P2.rgba('#8a7a5c', 0.5); g.lineWidth = 3.4 * ppu; g.lineCap = 'round'; g.lineJoin = 'round';
    g.beginPath(); pathPts.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke();
    g.strokeStyle = P2.rgba('#b3a284', 0.35); g.lineWidth = 1.7 * ppu;
    g.beginPath(); pathPts.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke();
    // stepping stones along the path this side of the village
    for (let k = 0; k < 16; k++) {
      const t = 0.08 + k * 0.055, z = 26 - t * 48, x = Math.sin(t * 4.4) * 3.2 + t * t * 13 - 1 + (rnd() - 0.5) * 1.2;
      g.fillStyle = P2.rgba(rnd() < 0.5 ? '#9a9584' : '#7d7a6c', 0.9);
      g.beginPath(); g.ellipse(X(x), Z(z), (0.8 + rnd() * 0.5) * ppu, (0.55 + rnd() * 0.3) * ppu, rnd() * 3, 0, 7); g.fill();
      g.strokeStyle = P2.rgba('#55523f', 0.6); g.lineWidth = 0.06 * ppu; g.stroke();
    }
    // woven chiếu mat under the heroes: bordered rectangle, weave stripes, diamond print
    const mat = { x0: -4.6, x1: 4.6, z0: -1.9, z1: 2.3 };
    g.fillStyle = P2.rgba('#a8843f', 0.95); g.fillRect(X(mat.x0), Z(mat.z0), (mat.x1 - mat.x0) * ppu, (mat.z1 - mat.z0) * ppu);
    g.strokeStyle = P2.rgba('#6e4f22', 0.9); g.lineWidth = 0.18 * ppu; g.strokeRect(X(mat.x0 + 0.3), Z(mat.z0 + 0.3), (mat.x1 - mat.x0 - 0.6) * ppu, (mat.z1 - mat.z0 - 0.6) * ppu);
    g.lineWidth = 0.05 * ppu;
    for (let mx = mat.x0 + 0.5; mx < mat.x1 - 0.4; mx += 0.55) { g.strokeStyle = P2.rgba('#7d5c28', 0.5); g.beginPath(); g.moveTo(X(mx), Z(mat.z0 + 0.3)); g.lineTo(X(mx), Z(mat.z1 - 0.3)); g.stroke(); }
    for (let mz = mat.z0 + 0.5; mz < mat.z1 - 0.4; mz += 0.55) { g.strokeStyle = P2.rgba('#c8a45e', 0.45); g.beginPath(); g.moveTo(X(mat.x0 + 0.3), Z(mz)); g.lineTo(X(mat.x1 - 0.3), Z(mz)); g.stroke(); }
    for (let mx = -3.8; mx <= 3.9; mx += 1.25) for (const mz of [-1.2, 0.2, 1.6]) {
      g.save(); g.translate(X(mx), Z(mz)); g.rotate(Math.PI / 4);
      g.fillStyle = P2.rgba('#7a3b26', 0.7); g.fillRect(-0.26 * ppu, -0.26 * ppu, 0.52 * ppu, 0.52 * ppu);
      g.fillStyle = P2.rgba('#e8d9ae', 0.8); g.fillRect(-0.12 * ppu, -0.12 * ppu, 0.24 * ppu, 0.24 * ppu);
      g.restore();
    }
    // Đông Sơn sun-star medallion printed into the path stones before the mat
    const star = (cx, cz, r, col, a) => {
      g.save(); g.globalAlpha = a; g.fillStyle = col;
      g.beginPath();
      for (let i = 0; i < 28; i++) { const ang = i / 28 * Math.PI * 2, rr = (i % 2 ? r * 0.42 : r) * ppu; const x = X(cx) + Math.cos(ang) * rr, y = Z(cz) + Math.sin(ang) * rr; i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.closePath(); g.fill();
      g.strokeStyle = col; g.lineWidth = r * 0.15 * ppu;
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.4 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 6; i++) { const ang = i / 6 * Math.PI * 2 + 0.5; g.save(); g.translate(X(cx) + Math.cos(ang) * r * 1.4 * ppu, Z(cz) + Math.sin(ang) * r * 1.4 * ppu); g.rotate(ang + 1.9); g.scale(ppu, ppu); bird(g, 0, 0, r * 0.22, 0); g.restore(); }
      g.restore();
    };
    star(0.5, 4.6, 1.0, '#c9a45c', 0.5); star(6.2, -7.5, 0.9, '#a8895e', 0.45); star(-3.4, -5.8, 0.8, '#a8895e', 0.4);
    // dense leaf litter + grass tufts + pebbles everywhere the wide end frame looks
    for (let k = 0; k < 4200; k++) {
      const x = -36 + rnd() * 72, z = -42 + rnd() * 70;
      const kind = rnd();
      if (kind < 0.45) { g.fillStyle = P2.rgba(['#7d9a5c', '#33491f', '#c8a75e', '#8aa86a'][Math.floor(rnd() * 4)], 0.9); g.beginPath(); g.ellipse(X(x), Z(z), (0.12 + rnd() * 0.2) * ppu, (0.07 + rnd() * 0.11) * ppu, rnd() * 3, 0, 7); g.fill(); }
      else if (kind < 0.82) { g.strokeStyle = P2.rgba(rnd() < 0.5 ? '#24381a' : '#b9d29a', 0.85); g.lineWidth = 0.11 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 0.5), Z(z - 0.45 - rnd() * 0.55)); g.stroke(); }
      else { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#c9c6d8' : '#8a9a72', 0.8); g.beginPath(); g.ellipse(X(x), Z(z), (0.12 + rnd() * 0.2) * ppu, (0.08 + rnd() * 0.13) * ppu, rnd() * 3, 0, 7); g.fill(); }
    }
    drifts((x, y) => {
      if (rnd() < 0.6) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#bcc7a8' : '#66755a', 0.75); g.beginPath(); g.ellipse(x, y, 3 + rnd() * 3.4, 1.9 + rnd() * 2.4, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#e9edf4', 0.7); g.lineWidth = 1.8; g.beginPath(); g.moveTo(x - 4, y); g.lineTo(x + 4, y); g.moveTo(x, y - 4); g.lineTo(x, y + 4); g.stroke(); }
    }, { n: 6500 });
  });
}
printGround();

// ---- node-group builders ----
const lanternPivs = [], fernPivs = [];
function bambooClump(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  const stalkPaint = (P) => {
    P.gradient('#6d8a4e', '#415c2c', 0.7); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = '#c9bd8a'; for (let yy = 0.7; yy < 5.4; yy += 1.05) ctx.fillRect(-0.16, yy, 0.32, 0.09); });
  };
  const leafPaint = (P) => { P.gradient('#5d7d42', '#33491f', 0.4); P.felt(0.7); P.marks('tick', { color: P2.shade('#5d7d42', 0.4), alpha: 0.5, size: 0.08, angle: 0.7 }); };
  const leafTuft = [[-1.1, 0], [-1.05, 0.3], [-0.7, 0.52], [-0.45, 0.4], [-0.2, 0.66], [0, 0.5], [0.25, 0.7], [0.5, 0.48], [0.8, 0.55], [1.05, 0.28], [1.1, 0]];
  [[-0.55, 5.2, 0.12, 0], [0.1, 6.1, -0.05, 0.5], [0.65, 4.6, -0.16, 1.0], [-0.15, 5.6, 0.05, 1.35]].forEach(([ox, hh, lean, ry], i) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 0, i * 0.16 - 0.24); piv.rotation.set(0, ry, lean); g.add(piv);
    cardMesh(H, [trap(0.44, 0.26, 0, hh), stalkPaint], ns(), { parent: piv, back: 'kraft' });
    cardMesh(H, [leafTuft, leafPaint], ns(), { y: hh - 0.3, parent: piv });
    cardMesh(H, [leafTuft, leafPaint], ns(), { y: hh * 0.6, z: 0.1, ry: 0.7, parent: piv });
  });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 6.2 * s, { yaw, sway: 0.45, solid: 0.8 * s });
}
function palmTree(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  const trunkPaint = (P) => {
    P.gradient('#8a7350', '#5c4626', 0.7); P.felt(0.8);
    P.draw((ctx) => { ctx.fillStyle = '#4c3a20'; for (let yy = 0.4; yy < 3.6; yy += 0.55) ctx.fillRect(-0.3, yy, 0.6, 0.1); });
  };
  const trunk = new H.THREE.Group(); trunk.rotation.z = 0.09; g.add(trunk);
  cardMesh(H, [trap(0.62, 0.34, 0, 3.7), trunkPaint], ns(), { parent: trunk, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.set(-0.3, 3.65, 0); trunk.add(crown);
  const frond = [[0, 0], [0.24, 0.7], [0.15, 1.9], [0, 2.7], [-0.15, 1.9], [-0.24, 0.7]];
  const frondPaint = (P) => {
    P.gradient('#5f7f43', '#33491f', 0.4); P.felt(0.7);
    P.draw((ctx) => { ctx.strokeStyle = '#223316'; ctx.lineWidth = 0.07; ctx.beginPath(); ctx.moveTo(0, 0.1); ctx.lineTo(0, 2.6); ctx.stroke(); });
    P.marks('tick', { color: P2.shade('#5f7f43', 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  for (let i = 0; i < 7; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 7 * Math.PI * 2 + 0.3; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.85 - (i % 3) * 0.22; piv.add(tilt);
    cardMesh(H, [frond, frondPaint], ns(), { parent: tilt });
  }
  for (const [nx, nz] of [[0.22, 0.1], [-0.18, 0.16], [0.02, -0.22]]) cardMesh(H, [ell(0, 0.17, 0.17, 0.17, 12), (P) => { P.gradient('#7a8a4a', '#556336', 0.4); }], ns(), { x: nx, y: -0.18, z: nz, parent: crown });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 5.6 * s, { yaw, sway: 0.35, solid: 0.7 * s });
}
function bananaPalm(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  const trunkPaint = (P) => {
    P.gradient('#7d9a5c', '#5c7040', 0.5); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = P2.rgba('#3c552c', 0.7); for (let yy = 0.3; yy < 2.4; yy += 0.45) ctx.fillRect(-0.34, yy, 0.68, 0.09); });
  };
  cardMesh(H, [trap(0.72, 0.5, 0, 2.7), trunkPaint], ns(), { parent: g, back: 'kraft' });
  cardMesh(H, [trap(0.72, 0.5, 0, 2.7), trunkPaint], ns(), { z: -0.3, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.y = 2.6; g.add(crown);
  for (let i = 0; i < 6; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 6 * Math.PI * 2 + 0.5; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -1.05 - (i % 3) * 0.28; piv.add(tilt);
    cardMesh(H, bananaLeafPiece(3.1, 1.25), ns(), { parent: tilt });
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 4.6 * s, { yaw, sway: 0.4, solid: 0.7 * s });
}
function tallGrassClump(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  cardMesh(H, tallGrassPiece(2.4, 2.5), ns(), { parent: g });
  cardMesh(H, tallGrassPiece(1.9, 2.0), ns(), { x: 0.8, z: -0.25, ry: 0.7, parent: g });
  cardMesh(H, tallGrassPiece(1.7, 1.8), ns(), { x: -0.8, z: 0.2, ry: -0.5, parent: g });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 2.6 * s, { yaw, sway: 0.55, solid: 0.6 * s });
}
function bushClump(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  cardMesh(H, bushPiece(2.6, 1.6), ns(), { parent: g });
  cardMesh(H, bushPiece(2.0, 1.25), ns(), { x: 0.9, z: -0.3, ry: 0.6, parent: g });
  cardMesh(H, fernPiece(2.0, 1.3), ns(), { x: -0.9, z: 0.25, ry: -0.4, parent: g });
  g.scale.setScalar(s);
  fernPivs.push(g);
  return nodePopup(g, x, z, 1.8 * s, { yaw, sway: 0.3, solid: 0.7 * s });
}
function lanternPole(x, z, s = 1, yaw = 0, withLamp = true) {
  const g = new H.THREE.Group();
  const polePaint = (P) => { P.gradient('#6e4a2a', '#46301c', 0.5); P.felt(0.7); P.draw((c) => { c.fillStyle = '#33241a'; c.fillRect(-0.05, 0.3, 0.1, 2.8); }); };
  cardMesh(H, [rectPts(0.24, 3.4), polePaint], ns(), { parent: g, back: 'kraft' });
  cardMesh(H, [rectPts(1.1, 0.16, 0), polePaint], ns(), { x: 0.45, y: 3.28, parent: g, back: 'kraft' }); // arm reaching +x
  const piv = new H.THREE.Group(); piv.position.set(0.85, 3.3, 0.1); g.add(piv);
  cardMesh(H, [rectPts(0.05, 0.4), (P) => { P.gradient('#33241a', '#1c1610', 0.4); }], ns(), { y: -0.42, parent: piv, back: 'kraft' }); // cord
  const lamp2 = new H.THREE.Group(); lamp2.position.y = -1.75; piv.add(lamp2);
  cardMesh(H, paperLanternPiece(0.52), ns(), { parent: lamp2 });
  cardMesh(H, paperLanternPiece(0.52), ns(), { z: -0.28, ry: -Math.PI / 2, parent: lamp2 });
  g.scale.setScalar(s);
  lanternPivs.push({ piv, phase: lanternPivs.length * 1.6 });
  if (withLamp) { H.lamp(x + Math.cos(yaw) * 0.85 * s, 2.6 * s, z - Math.sin(yaw) * 0.85 * s, 0.85, 10); }
  H.glowing(g);
  return nodePopup(g, x, z, 3.6 * s, { yaw, solid: 0.4 * s });
}
function villageHouse(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  const hp = villageHousePiece(5, 3.4);
  cardMesh(H, hp.body, ns(), { parent: g });
  cardMesh(H, hp.body, ns(), { z: -0.5, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  cardMesh(H, hp.roof, ns(), { parent: g });
  cardMesh(H, hp.roof, ns(), { z: -0.5, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 3.8 * s, { yaw, solid: 1.2 * s });
}
function greatBanyan(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  cardMesh(H, banyanTrunkPiece(1.7, 4.4), ns(), { parent: g, back: 'kraft' });
  cardMesh(H, banyanTrunkPiece(1.7, 4.4), ns(), { z: -0.4, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  const can = new H.THREE.Group(); can.position.y = 3.9; g.add(can);
  cardMesh(H, banyanCanopyPiece(8.4, 3.6), ns(), { parent: can });
  cardMesh(H, banyanCanopyPiece(8.4, 3.6), ns(), { z: -1.2, ry: -Math.PI / 2, parent: can });
  cardMesh(H, banyanCanopyPiece(6.4, 2.8), ns(), { y: 2.2, x: -1.2, parent: can });
  // root feet fanning at the base
  for (const [rx, rz2, lean] of [[-0.9, 0.2, 0.5], [0, 0.3, 0], [0.9, 0.2, -0.5]]) {
    const rp = new H.THREE.Group(); rp.position.set(rx, 0, rz2); rp.rotation.z = lean; g.add(rp);
    cardMesh(H, banyanTrunkPiece(0.5, 1.6), ns(), { parent: rp, back: 'kraft' });
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 9.5 * s, { yaw, sway: 0.12, solid: 1.4 * s });
}

// ---- build the world (or the ?test cards) ----
let cuoiFig, linhFig, linhMover;
const lampPts = [];
if (flags.TEST) {
  cuoiFig = makeCuoiFigure(H, { seed: 9, scaleF: 1.45 });
  { const p = cuoiFig.userData.parts; p.armR.rotation.z = 1.35; p.armR.rotation.x = -0.12; p.armL.rotation.x = -0.5; p.armL.rotation.z = -0.25; p.headG.rotation.y = 0.3; }
  const cuoiMoverT = new H.THREE.Group(); cuoiMoverT.add(cuoiFig); H.scene.add(cuoiMoverT);
  nodePopup(cuoiMoverT, CUOI[0], CUOI[1], 5.0, { yaw: 0.47, solid: 0.9 });
  linhMover = new H.THREE.Group(); H.scene.add(linhMover);
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.5, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'worried' });
  linhMover.add(linhFig);
  seatLinh(linhFig, linhMover);
  nodePopup(linhMover, LINH[0], LINH[1], 4, { yaw: -0.72, solid: 0.9 });
  lanternPole(-4.2, 2.2, 1.1, 0.5);
  bushClump(4.6, -2.5, 1.2, 0.4);
  H.popup(...moonSilverPiece(4), { x: -5, z: -14, scale: 1.1 });
} else {
  // ===== backdrop: huge moon + Chị Hằng silhouette + rabbit, distant treeline hills =====
  H.popup(...moonSilverPiece(6.2), { x: -3, z: -23, scale: 1.0, res: 0.7 });
  { // Chị Hằng + rabbit silhouettes floated on the disc itself (backdrop flats, like the moon)
    const hg = new H.THREE.Group(); hg.position.set(0.9, 1.5, -22.6); hg.rotation.y = 0.08; H.scene.add(hg);
    cardMesh(H, hangSilhouettePiece(1.05), ns(), { px: 72, parent: hg });
    const rg = new H.THREE.Group(); rg.position.set(-2.0, 1.15, -22.9); rg.rotation.y = -0.1; H.scene.add(rg);
    cardMesh(H, rabbitSilhouettePiece(0.9), ns(), { px: 72, parent: rg });
  }
  // layered dark treeline strip under the moon (gap at centre so the silhouette reads on the disc)
  for (const [x, z, s, yaw] of [[-13, -20.5, 1.9, 0.2], [-8.5, -20, 1.7, -0.3], [-4.2, -20.4, 1.6, 0.1], [4.8, -20, 1.7, -0.2], [9, -20.5, 1.9, 0.3], [15, -20.2, 1.8, -0.25]]) bushClump(x, z, s, yaw);
  palmTree(-10.5, -19.5, 1.7, 0.4); palmTree(6.5, -20, 1.6, -0.5); palmTree(-16, -19, 1.9, 0.8);

  // ===== Làng Đa at back-right (the point of Cuội's gesture) + the Great Banyan =====
  villageHouse(6.8, -18.8, 1.25, 0.12);
  villageHouse(9.2, -19.6, 1.35, -0.12);
  villageHouse(15.2, -18.8, 1.05, -0.3);
  greatBanyan(12.3, -19.8, 1.05, 0.25); // Great Banyan silhouette on the horizon, at Cuội's pointing line
  H.lamp(9, 3.0, -17.5, 0.7, 11);
  // a second smaller banyan far left for balance
  greatBanyan(-13.5, -18.5, 1.0, -0.4);

  // ===== forest dressing: bamboo + palms + bushes ringing the clearing (sharp-band density) =====
  bambooClump(-7.2, -3.5, 1.55, 0.4); bambooClump(8.2, -4.2, 1.45, -0.5); bambooClump(-9.8, 5.5, 1.85, 0.9); bambooClump(10.6, 4.6, 1.6, -0.8);
  bambooClump(-6.2, -9.5, 1.5, 0.2); bambooClump(7.4, -10.5, 1.4, -0.3); bambooClump(-12.5, -14, 1.7, 0.6); bambooClump(15.5, -13, 1.6, -0.6);
  palmTree(-8.4, -7.6, 1.5, 0.5); palmTree(9.4, -8.4, 1.4, -0.4); palmTree(-11.8, 0.8, 1.45, 0.8); palmTree(12.4, -0.6, 1.35, -0.7);
  palmTree(-7.6, 8.6, 1.7, 1.0); palmTree(9.8, 9.2, 1.6, -1.0);
  bushClump(-5.6, -5.2, 1.25, 0.3); bushClump(6.0, -6.0, 1.2, -0.4); bushClump(-6.8, 2.8, 1.35, 0.7); bushClump(7.2, 2.2, 1.3, -0.6);
  bushClump(-4.2, -8.8, 1.1, 0.1); bushClump(4.6, -9.6, 1.15, -0.2); bushClump(-10.5, -10.5, 1.4, 0.5); bushClump(12.5, -10, 1.35, -0.5);
  bushClump(-8.8, 10.5, 1.7, 1.1); bushClump(8.6, 11.5, 1.65, -1.1); // soft foreground corners
  bushClump(-9.2, -8.2, 1.3, 0.3); bushClump(10.2, -9.2, 1.25, -0.4); bushClump(-7.4, -13.5, 1.35, -0.2); bushClump(8.2, -14.2, 1.3, 0.2);
  bushClump(-12, -8, 1.4, 0.5); bushClump(12.5, -11, 1.35, -0.5); bushClump(-8, -16, 1.5, -0.2); bushClump(7, -16.5, 1.4, 0.2);
  // banana palms + more areca palms (dense Vietnamese garden ring)
  bananaPalm(-8.6, -11.5, 1.5, 0.4); bananaPalm(9.2, -13, 1.45, -0.5); bananaPalm(-11.5, 2.5, 1.35, 0.9); bananaPalm(11.8, 1.8, 1.3, -0.8);
  palmTree(-13, -3, 1.5, 0.6); palmTree(13.5, -4.5, 1.45, -0.6); palmTree(-10.5, -13, 1.6, 0.3); palmTree(12, -14, 1.5, -0.3);
  // tall grass clumps ringing the clearing
  for (const [x, z, s, yw] of [[-6, -7, 1.3, 0.3], [6.5, -8, 1.25, -0.4], [-8, 1, 1.4, 0.7], [8, 3, 1.35, -0.6], [-5, -12, 1.45, 0.1], [6, -13, 1.4, -0.2], [-11, -6, 1.3, 0.5], [12, -7, 1.25, -0.5]]) tallGrassClump(x, z, s, yw);
  // extra low filler clumps inside the sharp band (mid/end frames) so no ground block is bare
  for (const [x, z, s, yw] of [[-9, -3, 1.15, 0.4], [-3, -10.5, 1.2, -0.2], [3, -6.5, 1.1, 0.5], [10, -4.5, 1.2, -0.4], [-12.5, -11, 1.3, 0.2], [0.5, -13.5, 1.25, -0.3], [-7.5, -14.5, 1.2, 0.6], [13, -9.5, 1.15, -0.2]]) bushClump(x, z, s, yw);
  for (const [x, z, s, yw] of [[-4.5, -4.5, 1.2, 0.3], [5.5, -3.8, 1.15, -0.5], [-1.5, -8.5, 1.3, 0.1], [9.5, -11.5, 1.2, -0.3], [-10, 5.5, 1.35, 0.8], [10.5, 6, 1.3, -0.8]]) tallGrassClump(x, z, s, yw);
  for (const [x, z, s, yw] of [[-5.5, 3.5, 1.2, 0.4], [6.8, 4.2, 1.15, -0.4], [0, -5.5, 1.1, 0.2], [-13, -5, 1.3, -0.3], [14, -2.5, 1.25, 0.3]]) H.popup(...fernPiece(2.2, 1.6), { x, z, yaw: yw, scale: s });
  // rice-straw stacks (đống rơm)
  H.popup(...strawStackPiece(2.6, 3.0), { x: -7.8, z: -4.8, yaw: 0.25, scale: 1.3 });
  H.popup(...strawStackPiece(2.6, 3.0), { x: 7.6, z: -5.2, yaw: -0.3, scale: 1.12 });
  H.popup(...strawStackPiece(2.6, 3.0), { x: -5.5, z: -13.5, yaw: 0.15, scale: 1.45 });
  { // small earthen wayside shrine (miếu) by the path, left of the mat
    const g = new H.THREE.Group();
    const sh = shrinePiece(2.0, 2.3);
    cardMesh(H, sh.body, ns(), { parent: g });
    cardMesh(H, sh.body, ns(), { z: -0.4, ry: -Math.PI / 2, parent: g, back: 'kraft' });
    cardMesh(H, sh.roof, ns(), { parent: g });
    const fl = new H.THREE.Group(); fl.position.set(0, 0.62, 0.3); g.add(fl);
    cardMesh(H, [ell(0, 0.12, 0.1, 0.16, 12), (P) => { P.gradient('#f7b733', '#e8762a', 0.4); P.glow((c) => { c.beginPath(); c.ellipse(0, 0.12, 0.16, 0.24, 0, 0, 7); c.fill(); }); }], ns(), { parent: fl });
    g.scale.setScalar(1.32);
    H.lamp(-5.2, 1.9, -4.9, 0.55, 8); H.glowing(g);
    nodePopup(g, -5.2, -5.6, 3.1, { yaw: 0.42, solid: 0.8 });
  }

  // ===== lantern poles along the path + signpost at the fork =====
  lanternPole(4.9, -4.6, 1.1, 0.7, true); lampPts.push([4.9, -4.6]);
  lanternPole(-6.4, 0.8, 0.95, 2.3, true); lampPts.push([-6.4, 0.8]);
  lanternPole(7.6, -10.2, 1.05, 0.9, true); lampPts.push([7.6, -10.2]);
  lanternPole(-3.6, -6.4, 0.95, 1.8, false);
  lanternPole(10.8, -15.5, 1.0, 0.6, false);
  { // wooden finger signpost pointing NE up the path (arrow board, no text)
    const g = new H.THREE.Group();
    const sp = signpostPiece(2.7);
    cardMesh(H, sp.post, ns(), { parent: g, back: 'kraft' });
    cardMesh(H, sp.board, ns(), { y: 2.0, parent: g });
    nodePopup(g, 4.7, -2.4, 2.9, { yaw: 0.62, solid: 0.3 });
  }

  // ===== mushroom clusters on the forest floor (mid-ground props) =====
  for (const [x, z, s] of [[-4.6, -3.4, 1.1], [-4.1, -3.0, 0.7], [5.2, -5.6, 0.9], [-7.8, 1.8, 1.0], [8.4, -2.2, 0.8]]) H.popup(...mushroomPiece(0.55 * s), { x, z, yaw: x * 0.2, scale: s });
  const rockPiece = (w, h) => [[[-w / 2, 0], [w / 2, 0], [w * 0.4, h * 0.8], [w * 0.28, h], [-w * 0.3, h], [-w * 0.44, h * 0.75]], (P) => {
    P.gradient('#8d8ca3', P2.shade('#8d8ca3', -0.3), 0.4); P.felt(0.7);
    P.marks('brick', { color: P2.shade('#8d8ca3', -0.45), alpha: 0.4, size: 0.09 });
    P.draw((c) => { c.fillStyle = '#4f6d3a'; c.fillRect(-w * 0.3, h * 0.92, w * 0.45, h * 0.1); });
  }];
  for (const [x, z, s, yw] of [[9.5, -6.4, 1.2, 0.35], [-9.2, -6.8, 1.25, -0.2], [3.9, -11.5, 1.1, 0.15], [-4.8, -11, 1.15, -0.35], [7.8, 3.8, 0.9, 0.25]]) H.popup(...rockPiece(2.2, 1.2), { x, z, yaw: yw, scale: s, solid: 0.8 });
  for (const [x, z, s, yw] of [[-6.9, -3.4, 0.95, 0.25], [-7.7, -2.5, 0.72, -0.2], [6.3, 1.2, 1.0, 0.3]]) H.popup(...jarPiece(1.3, 1.7), { x, z, yaw: yw, scale: s });
  { // woven basket with fruit beside Cuội + tea set on the mat between them
    const g = new H.THREE.Group();
    const basketPaint = (P) => {
      P.gradient('#a8834e', '#7c5c30', 0.45); P.felt(0.7);
      P.draw((c) => {
        c.strokeStyle = '#5e4520'; c.lineWidth = 0.06;
        for (let yy = 0.16; yy < 1.15; yy += 0.24) { c.beginPath(); c.moveTo(-0.95, yy); c.lineTo(0.95, yy); c.stroke(); }
        for (let xx = -0.8; xx <= 0.8; xx += 0.4) { c.beginPath(); c.moveTo(xx, 0.05); c.lineTo(xx * 0.72, 1.2); c.stroke(); }
        c.fillStyle = '#e8dcc2'; c.fillRect(-0.68, 1.12, 1.36, 0.16);
      });
    };
    cardMesh(H, [trap(1.9, 1.35, 0, 1.25), basketPaint], ns(), { parent: g });
    cardMesh(H, [ell(0, 0.32, 0.32, 0.3, 18), (P) => { P.gradient('#e8862a', '#c26214', 0.4); P.draw((c) => { c.fillStyle = '#4c6636'; c.beginPath(); c.ellipse(0.08, 0.3, 0.14, 0.06, 0.5, 0, 7); c.fill(); }); }], ns(), { x: -0.3, y: 1.05, parent: g });
    cardMesh(H, [ell(0, 0.3, 0.3, 0.28, 18), (P) => { P.gradient('#d9b84a', '#b08a2a', 0.4); }], ns(), { x: 0.35, y: 1.02, parent: g });
    nodePopup(g, -4.3, 1.5, 1.7, { yaw: 0.4, solid: 0.7 });
    const tea = new H.THREE.Group();
    const potPaint = (P) => {
      P.gradient('#7d6a58', '#54432f', 0.4); P.felt(0.6);
      P.draw((c) => { c.fillStyle = '#3a2c22'; c.fillRect(-0.36, 0.62, 0.72, 0.1); c.fillStyle = '#c9a45c'; c.fillRect(-0.4, 0.34, 0.8, 0.07); c.beginPath(); c.arc(0.42, 0.5, 0.09, 0, 7); c.fill(); c.beginPath(); c.arc(-0.42, 0.55, 0.1, 0, 7); c.fill(); });
    };
    cardMesh(H, [trap(0.85, 0.62, 0, 0.78), potPaint], ns(), { parent: tea });
    for (const cx of [-0.85, 0.9]) cardMesh(H, [trap(0.42, 0.3, 0, 0.3), (P) => { P.gradient('#e3d9bd', '#b8ab8a', 0.4); P.draw((c) => { c.fillStyle = '#8a9a5a'; c.fillRect(-0.15, 0.24, 0.3, 0.05); }); }], ns(), { x: cx, parent: tea });
    tea.scale.setScalar(1.3);
    nodePopup(tea, 0.1, -0.9, 1.0, { yaw: 0.15, solid: 0.4 });
  }

  // ===== THE MEETING: Cuội (left) and Linh (right) seated face to face =====
  cuoiFig = makeCuoiFigure(H, { seed: 9, scaleF: 1.45 });
  const cuoiMover = new H.THREE.Group(); cuoiMover.add(cuoiFig); H.scene.add(cuoiMover);
  nodePopup(cuoiMover, CUOI[0], CUOI[1], 5.0, { yaw: 0.47, solid: 0.9 });
  linhMover = new H.THREE.Group(); H.scene.add(linhMover);
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.5, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'worried' });
  linhMover.add(linhFig);
  seatLinh(linhFig, linhMover);
  nodePopup(linhMover, LINH[0], LINH[1], 4.0, { yaw: -0.72, solid: 0.9 });
}
function seatLinh(fig, mover) {
  const p = fig.userData.parts;
  fig.position.y = -1.28; // sits down onto the mat (hips near ground)
  p.legs[0].rotation.x = 1.5; p.legs[1].rotation.x = 1.5; // shins folded back beneath her (kneeling seat)
  p.armL.rotation.x = -0.14; p.armL.rotation.z = 0.12;
  p.armR.rotation.x = -0.2; p.armR.rotation.z = -0.12;
  p.headG.rotation.z = 0.07;
  // crossed-legs trouser base in front of her (her folded legs), doll shoes at the ends
  const base = cardMesh(H, linhSeatedBasePiece(), 777, { y: 0.02, z: 0.32, parent: mover, name: 'linh crossed legs base' });
  base.scale.setScalar(1.5);
}

// ---- life: fireflies, moths at the lanterns, golden dust, low mist ----
{
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 93, wind: [0.7, 0.4] });
  life.flyers({ count: 20, colors: ['#ffd98a', '#ffe9a8'], size: 0.08, glow: 1, anchors: [[-4, 0], [4, -4], [0, -8], [7, -12], [-7, -6]], roam: 3.6, height: [0.7, 2.4], night: 1 });
  life.flyers({ count: 8, colors: ['#f0e8d4'], size: 0.15, anchors: lampPts.length ? lampPts : [[0, 0]], roam: 1.9, height: [1.8, 3.4], night: 0.9 });
  life.motes({ count: 30, colors: ['#ffb45a', '#ffe0a0'], size: [0.04, 0.09], speed: [0.18, 0.45], height: [0.4, 3.2], rise: 0.3, glow: 1, night: 0.9, area: [[-7, 8], [-11, 4]] });
  life.mist({ count: 6, size: [8, 12], y: 0.5, alpha: 0.09, drift: 0.16, color: '#8a94b8', night: 1.2, area: [[-14, 14], [-20, -6]] });
  life.setNight(1); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}
// lantern + fern idle sway
H.onStep((t) => {
  for (const l2 of lanternPivs) { l2.piv.rotation.z = Math.sin(t * 0.85 + l2.phase) * 0.07; l2.piv.rotation.x = Math.sin(t * 0.63 + l2.phase) * 0.05; }
});

// ---- film wiring: pull-back camera, Cuội's pointing gesture, Linh follows ----
const DUR = 5;
const glide = glideSchedule({ duration: DUR, fps: 60, holdStart: 0.35, easeIn: 1.15, easeOut: 1.25, holdEnd: 0.4 });
const camAt = (t) => {
  const u = glide(Math.min(DUR, Math.max(0, t)));
  const tgt = [
    keyLerp(u, [[0, -0.2], [1, 1.4]]),
    keyLerp(u, [[0, 1.8], [1, 4.0]]),
    keyLerp(u, [[0, 0.2], [1, -3.0]]),
  ];
  const azim = keyLerp(u, [[0, -0.12], [1, 0.16]]);
  const dist = keyLerp(u, [[0, 21], [1, 38]]);
  const pitch = keyLerp(u, [[0, 37], [1, 30]]);
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.1 }), dist, pitch, u };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); return { pos: c.pos, dist: c.dist, pitchDeg: c.pitch }; }, { duration: DUR, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = c.u;
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(lerp(0, 0.8, u), lerp(2.1, 2.6, u), lerp(0, -2.6, u));
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0.95, () => H.recordFlap({ size: 0.32, up: true, pan: 0.12, distance: 6, key: 'point1' }));
H.cue(2.5, () => H.recordFlap({ size: 0.2, up: true, pan: 0.15, distance: 8, key: 'point2' }));

H.onStep((t) => {
  const pointK = sm((t - 0.9) / 0.9); // Cuội raises his arm and turns to the village
  const pulse = pointK * (1 - pointK * 0.4) * 0.14 * Math.sin(Math.max(0, t - 0.9) * 2.6);
  if (cuoiFig) {
    const p = cuoiFig.userData.parts;
    p.armR.rotation.z = lerp(0.18, 1.35, pointK) + pulse; // raised sideways-up, toward Làng Đa
    p.armR.rotation.x = lerp(-0.25, -0.12, pointK) + Math.sin(t * 1.6) * 0.03 * pointK;
    p.armL.rotation.x = -0.5 + Math.sin(t * 1.3) * 0.04; // resting hand on crossed legs
    p.armL.rotation.z = -0.25 - pointK * 0.08;
    p.headG.rotation.y = lerp(0.18, 0.38, pointK); // turns his gaze along his pointing arm (face stays to camera 3/4)
    p.headG.rotation.x = -0.04 + Math.sin(t * 1.1) * 0.025;
    p.body.rotation.x = 0.05 + pointK * 0.07 + Math.sin(t * 1.8) * 0.015; // lean into the gesture
    p.body.rotation.y = pointK * 0.06;
  }
  if (linhFig) {
    const p = linhFig.userData.parts;
    const follow = sm((t - 1.35) / 1.0); // Linh turns to follow his point
    p.headG.rotation.y = lerp(-0.22, 0.72, follow) + Math.sin(t * 0.9) * 0.03 * (1 - follow);
    p.headG.rotation.x = -0.06 - follow * 0.08 + Math.sin(t * 1.7) * 0.02;
    p.body.rotation.x = 0.04 + follow * 0.05 + Math.sin(t * 1.9) * 0.015; // leans in, wondering
    p.body.rotation.y = follow * 0.22;
    p.armR.rotation.x = -0.2 + Math.sin(t * 1.5) * 0.04 - follow * 0.12; // hand lifts slightly as she looks
  }
});

H.start();
