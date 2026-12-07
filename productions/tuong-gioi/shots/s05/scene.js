// Shot 05 "Xứ Thanh Giang Tộc Rùa / Thanh Giang, Land of the Turtle Clan" — Tưởng Giới papercraft.
// Paper spec: BRIEF (research.md row 5) Linh tiny before a colossal elder turtle in the Turtle Clan hall
// of Thanh Giang (underwater/near-water, form NOT FOUND in source -> designed here), the mai rùa map
// glowing on a stone table; push-in, 6 s, 1920x1080 60fps, no narration/captions.
// SUBJECT centre: elder turtle head (back-centre) bending over Linh (front-centre-right) and the glowing
// shell-map table beside her. STOCK cardstock. PALETTE jade water, moss shell, belly cream, bronze/gold
// accents, foam white (see local-pieces LC + shared C). LIGHT jade day-through-water key from the side,
// teal fill, warm-gold glow only at the shell map and pearl lamps.
// LENS fov 26, pitch 43->37 push-in dist 48->23, tilt-shift band on Linh/turtle-head/map.
// GROUND printed jade water + stone dais with a Đông Sơn sun-star medallion, ripple rings, foam.
// LAYOUT arch hall + surface-light disc back, pillars/banners, elder turtles flanking, clam/lotus/reed
// dressing on the dais and water edge, foreground lotus at the bottom corners.
// MOTION opens already risen (autoOpen; only the map glow pulses): elder nods, Linh reaches to the map,
// fish circle, banners/reeds sway. LIFE rising bubbles (motes), butterflies at the lotus (flyers).
// TYPES turtles/Linh T-cross models; arch = holed wall card; table = leg cards + flat top disc + tilted
// shell-map card; lotus = tilted leaves + upright flowers; pillars = crossed cards.
// SOUND sparse paper flaps on the elder's nods. QA stills start/mid/end + clip 6s60fps, measure vs mood.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, wallPiece, moonPiece, drumPiece, jarPiece, bannerPiece, bird, sunStar, drumMedallion } from '../../shared/pieces.js';
import { LC, cardMesh, makeElderTurtle, shellMapPiece, lotusLeafPiece, lotusFlowerPiece, clamPiece, reedTuftPiece, fishPiece, makeBambooClump, makeArecaPalm } from './local-pieces.js';
import { makeModernFigure } from '../s04/local-pieces.js'; // canonical teen Linh (same builder/outfit as shot 4)

const DAIS = [-0.5, -2];
const H = createHarness({
  ground: LC.jadeDeep, stock: '#eef3e4', mood: 'jade',
  moods: { jade: { key: '#dff2e2', ki: 2.7, dir: [-0.82, 0.6, 0.5], fill: '#7fc4b8', fi: 1.05, sky: '#cfeeda', skyG: '#2e6b63', si: 0.5, leak: '#1f5a52', wrap: 0.35, glow: 1.0, lamp: 3,
    post: { exposure: 1.02, tint: [0.99, 1.02, 1.0], saturation: 1.06, haze: '#9fd8c8', hazeStart: 30, hazeEnd: 95, hazeAmount: 0.22, vignette: 0.08, vignetteColor: '#0d2a26', shadowTint: '#14423c' } } },
  bounds: { x0: -62, x1: 62, z0: -58, z1: 48 },
  view: { pitch: 43, dist: 48, fov: 26, target: [-0.5, 3, -3] },
  testView: { dist: 24, target: [0.5, 3, -1] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 32, subject: [1.8, 2.6],
});
const { flags } = H;
let seedN = 1300; const ns = () => (seedN += 13);

// ---- printed ground: jade water, stone dais, Đông Sơn medallion, ripples, dense centre detail ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = LC.jadeDeep; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#2e6b63', '#245a54', '#377a6e', '#1f4d4a'], {});
    // dark lotus-pond blotches at the corners (torn paper edges)
    const blobAt = (cx, cz, r, col, alpha) => {
      const pts = Array.from({ length: 26 }, (_, i) => { const a = i / 26 * Math.PI * 2, rr = r * (1 + 0.25 * Math.sin(a * 3 + cx) + 0.12 * Math.sin(a * 7)); return [cx + Math.cos(a) * rr, cz + Math.sin(a) * rr * 0.7]; });
      torn(pts, P2.rgba(col, alpha), P2.rgba('#9fd8c8', 0.25));
    };
    blobAt(-26, 16, 13, '#17403c', 0.5); blobAt(27, 18, 12, '#17403c', 0.5); blobAt(-30, -18, 11, '#1c4d46', 0.45); blobAt(30, -14, 10, '#1c4d46', 0.45);
    // ripple rings spreading over the water from the dais
    for (let k = 0; k < 9; k++) {
      g.strokeStyle = P2.rgba(k % 2 ? '#9fd8c8' : '#5da894', 0.34 - k * 0.022); g.lineWidth = (0.22 - k * 0.012) * ppu;
      g.beginPath(); g.ellipse(X(DAIS[0]), Z(DAIS[1]), (20 + k * 3.4) * ppu, (20 + k * 3.4) * 0.72 * ppu, 0, 0.2 * k, 5.4 - 0.25 * k); g.stroke();
    }
    // stone dais: nested ellipses stepping in value, radial slab ticks on the outer ring
    const ringCols = ['#6d8a74', '#7fa08a', '#93b39c', '#a3c2ab'];
    ringCols.forEach((col, k) => {
      const r = (19.5 - k * 2.1) * ppu;
      g.fillStyle = P2.rgba(col, 0.92 - k * 0.05);
      g.beginPath(); g.ellipse(X(DAIS[0]), Z(DAIS[1]), r, r * 0.72, 0, 0, 7); g.fill();
      g.strokeStyle = P2.rgba('#33503f', 0.55); g.lineWidth = 0.11 * ppu; g.stroke();
    });
    g.strokeStyle = P2.rgba('#33503f', 0.55); g.lineWidth = 0.09 * ppu;
    for (let i = 0; i < 44; i++) {
      const a = i / 44 * Math.PI * 2, r0 = 13.2, r1 = 18.6;
      g.beginPath(); g.moveTo(X(DAIS[0] + Math.cos(a) * r0), Z(DAIS[1] + Math.sin(a) * r0 * 0.72)); g.lineTo(X(DAIS[0] + Math.cos(a) * r1), Z(DAIS[1] + Math.sin(a) * r1 * 0.72)); g.stroke();
    }
    washes(['#8fb49a'], { alpha: 0.16 });
    // Đông Sơn sun-star + bird medallion printed into the dais centre-front
    const groundStar = (cx, cz, r, col, alpha) => {
      g.save(); g.globalAlpha = alpha; g.fillStyle = col;
      g.beginPath();
      for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, rr = (i % 2 ? r * 0.42 : r) * ppu; const x = X(cx) + Math.cos(a) * rr, y = Z(cz) + Math.sin(a) * rr; i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.closePath(); g.fill();
      g.strokeStyle = col; g.lineWidth = r * 0.13 * ppu;
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.32 * ppu, 0, 7); g.stroke();
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.58 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + 0.5; g.save(); g.translate(X(cx) + Math.cos(a) * r * 1.45 * ppu, Z(cz) + Math.sin(a) * r * 1.45 * ppu); g.rotate(a + 1.9); g.scale(ppu, ppu); bird(g, 0, 0, r * 0.2, 0); g.restore(); }
      g.restore();
    };
    groundStar(DAIS[0], DAIS[1] + 7.5, 2.2, C.bronzeDark, 0.6);
    groundStar(-9, DAIS[1] + 2, 1.1, C.bronze, 0.5);
    groundStar(8.5, DAIS[1] + 3, 1.1, C.bronze, 0.5);
    // stepping-stone path from the foreground water to the dais
    for (let i = 0; i < 6; i++) {
      const t = i / 6, z = 26 - t * 13, x = DAIS[0] + Math.sin(t * 4.5) * 2.4;
      g.fillStyle = P2.rgba('#8d9b8a', 0.85);
      g.beginPath(); g.ellipse(X(x), Z(z), (1.5 - t * 0.4) * ppu, (1.0 - t * 0.3) * ppu, t * 2, 0, 7); g.fill();
      g.strokeStyle = P2.rgba('#33503f', 0.6); g.lineWidth = 0.08 * ppu; g.stroke();
    }
    // dense centre detail: cracks, pebbles, shell specks, bronze studs (the sharp band is never bare)
    for (let k = 0; k < 1100; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 19, x = DAIS[0] + Math.cos(a) * r, z = DAIS[1] + Math.sin(a) * r * 0.78;
      const kind = rnd();
      if (kind < 0.22) { g.strokeStyle = P2.rgba('#33503f', 0.3); g.lineWidth = 0.045 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); let px = x, pz = z; for (let s2 = 0; s2 < 3; s2++) { px += (rnd() - 0.5) * 1.5; pz += (rnd() - 0.5) * 1.5; g.lineTo(X(px), Z(pz)); } g.stroke(); }
      else if (kind < 0.72) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#a8c2ae' : '#5d9683', 0.6); g.beginPath(); g.ellipse(X(x), Z(z), (0.1 + rnd() * 0.16) * ppu, (0.07 + rnd() * 0.12) * ppu, rnd() * 3, 0, 7); g.fill(); }
      else if (kind < 0.9) { g.fillStyle = P2.rgba('#e8f2e2', 0.65); g.beginPath(); g.arc(X(x), Z(z), (0.06 + rnd() * 0.08) * ppu, 0, 7); g.fill(); }
      else { g.fillStyle = P2.rgba(C.bronzePale, 0.7); g.beginPath(); g.arc(X(x), Z(z), 0.09 * ppu, 0, 7); g.fill(); }
    }
    // water sparkles + foam flecks outside the dais
    for (let k = 0; k < 700; k++) {
      const a = rnd() * Math.PI * 2, r = 20 + Math.sqrt(rnd()) * 26, x = DAIS[0] + Math.cos(a) * r, z = DAIS[1] + Math.sin(a) * r * 0.8;
      if (Math.abs(x) > 58 || z < -54 || z > 44) continue;
      if (rnd() < 0.5) { g.strokeStyle = P2.rgba('#cfeeda', 0.6); g.lineWidth = 0.08 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 1.6), Z(z + (rnd() - 0.5) * 1.2)); g.stroke(); }
      else { g.fillStyle = P2.rgba('#9fd8c8', 0.55); g.beginPath(); g.ellipse(X(x), Z(z), (0.12 + rnd() * 0.2) * ppu, (0.06 + rnd() * 0.08) * ppu, rnd() * 3, 0, 7); g.fill(); }
    }
    drifts((x, y) => {
      if (rnd() < 0.55) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#cfeeda' : '#7fae8f', 0.7); g.beginPath(); g.ellipse(x, y, 2.2 + rnd() * 3, 1.4 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#eafff2', 0.6); g.lineWidth = 1.3; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.moveTo(x, y - 3); g.lineTo(x, y + 3); g.stroke(); }
    }, { n: 2600 });
  });
}
printGround();

// ---- helpers ----
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
const swayGroups = [], bannerCloths = [], fishPivots = [];
let mapGroup = null, mapHalo = null;
const elders = [];
let linhFig = null, mainElder = null, fishOrbit = null;

function buildTable() {
  const g = new H.THREE.Group();
  const stonePaint = (P) => { P.gradient(LC.stoneJade, LC.stoneJadeDark, 0.4); P.felt(0.7); P.marks('brick', { color: P2.shade(LC.stoneJade, -0.45), alpha: 0.45, size: 0.09 }); };
  const legPts = [[-0.85, 0], [0.85, 0], [0.62, 1.65], [-0.62, 1.65]];
  cardMesh(H, [legPts, stonePaint], ns(), { x: -1.35, parent: g, back: 'kraft' });
  cardMesh(H, [legPts, stonePaint], ns(), { x: 1.35, parent: g, back: 'kraft' });
  cardMesh(H, [legPts, stonePaint], ns(), { x: 0, z: -0.35, ry: Math.PI / 2, parent: g, back: 'kraft' });
  // carved apron band with a sun-star row under the top
  cardMesh(H, [rectPts(4.3, 0.62, 0), (P) => {
    P.gradient(LC.stoneJadeDark, P2.shade(LC.stoneJadeDark, -0.2), 0.4); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = C.bronzePale; for (let x = -1.8; x <= 1.8; x += 0.6) sunStar(ctx, x, 0.31, 0.17, 10); });
  }], ns(), { y: 1.05, z: 0.28, parent: g });
  // flat top disc (card lying down) + tilted glowing shell-map leaning on a stand card
  const topPaint = (P) => { P.gradient('#93b39c', LC.stoneJadeDark, 0.35); P.felt(0.7); P.draw((gg) => { gg.strokeStyle = P2.rgba('#33503f', 0.6); gg.lineWidth = 0.09; for (const rr of [0.5, 0.95, 1.35, 1.68]) { gg.beginPath(); gg.arc(0, 0, rr, 0, 7); gg.stroke(); } gg.fillStyle = C.bronzePale; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; gg.beginPath(); gg.arc(Math.cos(a) * 1.58, Math.sin(a) * 1.58, 0.09, 0, 7); gg.fill(); } }); };
  const top = cardMesh(H, [ell(0, 0, 1.8, 1.8, 30), topPaint], ns(), { y: 1.72, parent: g });
  top.rotation.x = -Math.PI / 2;
  mapGroup = new H.THREE.Group(); mapGroup.position.set(0, 2.1, -0.1); mapGroup.rotation.x = -0.85; g.add(mapGroup);
  cardMesh(H, shellMapPiece(1.65), ns(), { parent: mapGroup, name: 'shell map' });
  cardMesh(H, [trap(1.5, 1.05, 0, 1.15), stonePaint], ns(), { y: 1.7, z: -0.95, rx: 0.3, parent: g, back: 'kraft' }); // stand behind the map
  H.lamp(0, 3.0, 0.6, 1.5, 11);
  H.glowing(g);
  return g;
}
function pearlLamp(x, z, s = 1) {
  const g = new H.THREE.Group();
  const stonePaint = (P) => { P.gradient(LC.stoneJade, LC.stoneJadeDark, 0.4); P.felt(0.7); P.marks('brick', { color: P2.shade(LC.stoneJade, -0.45), alpha: 0.4, size: 0.09 }); };
  cardMesh(H, [trap(0.85, 0.5, 0, 1.5), stonePaint], ns(), { parent: g, back: 'kraft' });
  cardMesh(H, [trap(0.85, 0.5, 0, 1.5), stonePaint], ns(), { z: -0.2, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  cardMesh(H, [rectPts(1.15, 0.32, 0), stonePaint], ns(), { y: 1.42, parent: g, back: 'kraft' }); // lamp plate
  cardMesh(H, [ell(0, 0.4, 0.38, 0.38, 20), (P) => { P.gradient('#f6f0dc', '#c8bfa4', 0.3); P.felt(0.3); P.layer((gg) => { gg.beginPath(); gg.arc(-0.11, 0.55, 0.1, 0, 7); gg.fill(); }, '#ffffff', { lip: 0.6 }); P.glow((gg) => { gg.beginPath(); gg.arc(0, 0.4, 0.26, 0, 7); gg.fill(); }); P.draw((gg) => { gg.fillStyle = C.bronzeDark; gg.fillRect(-0.4, 0.06, 0.8, 0.1); }); }], ns(), { y: 1.72, parent: g, name: 'pearl lamp' });
  g.scale.setScalar(s);
  H.lamp(x, 2.1 * s, z, 0.85, 9); H.glowing(g);
  return nodePopup(g, x, z, 2.3 * s, { solid: 0.6 * s });
}
function lotusCluster(x, z, s = 1, flowers = 2) {
  const g = new H.THREE.Group();
  const leafAt = (ox, oz, ry, sc) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 0.12, oz); piv.rotation.y = ry; g.add(piv);
    const leaf = cardMesh(H, lotusLeafPiece(1.15), ns(), { parent: piv });
    leaf.rotation.x = -1.15; leaf.scale.setScalar(sc);
    cardMesh(H, [rectPts(0.12, 0.5), (P) => { P.fill('#3c6038'); }], ns(), { y: 0, parent: piv, back: 'kraft' });
  };
  leafAt(0, 0, 0.3, 1.25); leafAt(-1.15, 0.5, 1.5, 1.0); leafAt(1.05, 0.65, -0.8, 0.9); leafAt(0.35, -0.9, 2.6, 0.8);
  for (let i = 0; i < flowers; i++) {
    const fx = (i - (flowers - 1) / 2) * 1.1 + 0.2, fz = -0.3 + i * 0.5;
    const piv = new H.THREE.Group(); piv.position.set(fx, 0, fz); piv.rotation.y = i * 0.9; g.add(piv);
    cardMesh(H, [rectPts(0.14, 1.15), (P) => { P.gradient('#4d7d4a', '#2e5230', 0.4); }], ns(), { parent: piv, back: 'kraft' });
    cardMesh(H, lotusFlowerPiece(0.95), ns(), { y: 1.1, parent: piv });
  }
  g.scale.setScalar(s);
  swayGroups.push({ g, phase: x * 0.4 + z, amp: 0.03 });
  return nodePopup(g, x, z, 2.6 * s, { solid: 1.2 * s });
}
function reedGroup(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  cardMesh(H, reedTuftPiece(3.1), ns(), { parent: g });
  cardMesh(H, reedTuftPiece(2.4), ns(), { x: 0.85, z: 0.25, ry: 0.7, parent: g });
  cardMesh(H, reedTuftPiece(2.7), ns(), { x: -0.8, z: 0.2, ry: -0.5, parent: g });
  g.scale.setScalar(s);
  swayGroups.push({ g, phase: z * 0.7, amp: 0.045 });
  return nodePopup(g, x, z, 3.2 * s, { yaw, solid: 0.7 * s });
}
function banner(x, z, yaw, s = 1) {
  const g = new H.THREE.Group();
  cardMesh(H, [rectPts(0.18, 6.2), (P) => { P.gradient(C.wood, C.woodDark, 0.8); P.felt(0.6); }], ns(), { parent: g, back: 'kraft' });
  cardMesh(H, [ell(0, 0.2, 0.2, 0.2, 14), (P) => { P.fill(C.gold); }], ns(), { y: 6.2, parent: g, back: 'kraft' });
  const cloth = new H.THREE.Group(); cloth.position.set(0.16, 2.7, 0.08); g.add(cloth);
  cardMesh(H, bannerPiece(1.45, 3.4), ns(), { parent: cloth });
  g.scale.setScalar(s);
  bannerCloths.push({ cloth, phase: x });
  return nodePopup(g, x, z, 6.4 * s, { yaw, sway: 0.2 });
}
function pillar(x, z, s = 1) {
  const g = new H.THREE.Group();
  const paint = (P) => {
    P.gradient(LC.stoneJade, LC.stoneJadeDark, 0.35); P.felt(0.7);
    P.marks('brick', { color: P2.shade(LC.stoneJade, -0.45), alpha: 0.45, size: 0.11 });
    P.draw((ctx) => {
      ctx.fillStyle = LC.moss;
      for (let yy = 0.4; yy < 9.5; yy += 1.7) { ctx.beginPath(); ctx.ellipse(Math.sin(yy * 2.2) * 0.4, yy, 0.22, 0.3, 0.4, 0, 7); ctx.fill(); }
      ctx.fillStyle = C.bronzePale; for (let yy = 1.0; yy < 9.5; yy += 1.65) { ctx.beginPath(); ctx.arc(0, yy, 0.11, 0, 7); ctx.fill(); }
    });
  };
  cardMesh(H, [rectPts(1.55, 10.2), paint], ns(), { parent: g, back: 'kraft' });
  cardMesh(H, [rectPts(1.55, 10.2), paint], ns(), { ry: -Math.PI / 2, parent: g, back: 'kraft' });
  cardMesh(H, [rectPts(2.4, 0.7, 0), paint], ns(), { y: 10.2, parent: g, back: 'kraft' }); // capital
  cardMesh(H, [rectPts(2.4, 0.7, 0), paint], ns(), { y: 10.2, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  cardMesh(H, [rectPts(2.3, 0.55, 0), paint], ns(), { parent: g, back: 'kraft' }); // base
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 11 * s, { solid: 1.1 * s });
}

// ---- build the world (or the ?test cards) ----
if (flags.TEST) {
  mainElder = makeElderTurtle(H, { seed: 5, scaleF: 1.15 });
  nodePopup(mainElder, -1.5, -3, 7.5, { yaw: 0.2 });
  elders.push({ parts: mainElder.userData.parts, phase: 0 });
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.3, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock' });
  { const p = linhFig.userData.parts; p.armR.rotation.x = -0.95; p.armR.rotation.z = -0.55; p.armL.rotation.x = 0.15; p.armL.rotation.z = 0.25; p.headG.rotation.y = 0.05; p.headG.rotation.x = -0.2; }
  nodePopup(linhFig, 3.2, 1.5, 4.6, { yaw: 0.25 });
  const tb = buildTable(); tb.scale.setScalar(1.1); nodePopup(tb, 6.4, -0.5, 3.4, { yaw: -0.3 });
  H.popup(...drumPiece(1.2), { x: -6, z: 1, yaw: 0.3, scale: 1.3 });
  lotusCluster(-5.5, 3.5, 1.2); reedGroup(6.5, 3, 1.1, -0.4);
} else {
  // pale surface-light disc behind the arch (the bright water surface far above)
  H.popup(...moonPiece(6), { x: 2, z: -26, scale: 1.7, res: 0.65 });
  // triple-arched jade hall wall with Đông Sơn medallions
  const archPaint = (P) => {
    P.gradient('#93b39c', LC.stoneJadeDark, 0.35); P.felt(0.8);
    P.marks('brick', { color: P2.shade(LC.stoneJade, -0.45), alpha: 0.5, size: 0.15 });
    P.marks('dot', { color: LC.moss, alpha: 0.45, size: 0.08, density: 0.5, region: { x0: -17, y0: 8.5, x1: 17, y1: 12.4 } }); // mossy top
    P.layer((g) => { g.fillRect(-17, 11.7, 34, 0.55); }, LC.stoneJadePale, { rim: 0.5 }); // pale cap band
    for (const mx of [-11.5, 0, 11.5]) drumMedallion(P, mx, 9.6, 1.5); // sun-star medallions between the arch crowns
    P.draw((g) => {
      g.fillStyle = LC.foam;
      for (let x = -16; x <= 16; x += 2.0) { g.beginPath(); g.arc(x, 1.1, 0.16, 0, 7); g.fill(); } // foam studs along the foot
      g.strokeStyle = P2.rgba('#cfeeda', 0.6); g.lineWidth = 0.12;
      for (const ax of [-11.5, 0, 11.5]) { g.beginPath(); g.arc(ax, 5.4, 3.1, Math.PI * 1.05, Math.PI * 1.95); g.stroke(); } // ripple echo over each arch
    });
  };
  const mkArch = (cx) => [[cx - 2.6, 0], [cx + 2.6, 0], [cx + 2.6, 5.2], [cx + 1.3, 7.6], [cx - 1.3, 7.6], [cx - 2.6, 5.2]];
  H.popup(rectPts(34, 12.4), archPaint, { x: -0.5, z: -17.5, holes: [mkArch(-11.5), mkArch(0), mkArch(11.5)], res: 0.8 });
  pillar(-13.5, -14.5, 1.05); pillar(-4.2, -14.2, 1.05); pillar(4.6, -14.2, 1.05); pillar(13.8, -14.5, 1.05);
  banner(-9.5, -12.5, 0.3, 1.35); banner(10.5, -12.5, -0.3, 1.35);
  // dais rim stones (back + sides, front left open for the path)
  const rimPaint = (P) => { P.gradient(LC.stoneJade, P2.shade(LC.stoneJade, -0.25), 0.4); P.felt(0.7); P.marks('brick', { color: P2.shade(LC.stoneJade, -0.45), alpha: 0.4, size: 0.1 }); P.draw((g) => { g.fillStyle = LC.moss; for (const mx of [-0.7, 0.1, 0.8]) { g.beginPath(); g.ellipse(mx, 1.14, 0.2, 0.12, 0.3, 0, 7); g.fill(); } }); };
  for (let i = 0; i < 13; i++) {
    const a = Math.PI * (0.55 + i * 0.105), r = 18.2, x = DAIS[0] + Math.cos(a) * r, z = DAIS[1] + Math.sin(a) * r * 0.72;
    if (z > 9) continue;
    const yaw = Math.atan2(DAIS[0] - x, DAIS[1] - z) + Math.PI / 2;
    H.popup([[ -1.7, 0], [1.7, 0], [1.35, 1.15], [-1.35, 1.15]], rimPaint, { x, z, yaw: yaw + Math.PI / 2, scale: 1 + (i % 3) * 0.18, solid: 0.8 });
  }
  // ---- the Turtle Clan: colossal elder centre-back, two elders flanking, one youngster ----
  mainElder = makeElderTurtle(H, { seed: 11, scaleF: 1.38 });
  nodePopup(mainElder, -2.2, -5.4, 8.2, { yaw: 0.14, solid: 1.6 });
  elders.push({ parts: mainElder.userData.parts, phase: 0, amp: 1 });
  const elder2 = makeElderTurtle(H, { seed: 23, scaleF: 0.84 });
  nodePopup(elder2, -11.2, -3.2, 5.4, { yaw: 0.72, solid: 1.1 });
  elders.push({ parts: elder2.userData.parts, phase: 2.1, amp: 0.6 });
  const elder3 = makeElderTurtle(H, { seed: 37, scaleF: 0.98, variant: 1 });
  nodePopup(elder3, 10.2, -4.6, 6.2, { yaw: -0.55, solid: 1.2 });
  elders.push({ parts: elder3.userData.parts, phase: 4.0, amp: 0.75 });
  const youngT = makeElderTurtle(H, { seed: 41, scaleF: 0.38 });
  nodePopup(youngT, -12.5, 3.8, 2.6, { yaw: 0.85, solid: 0.6 });
  elders.push({ parts: youngT.userData.parts, phase: 1.2, amp: 0.9 });
  // ---- Linh before the elder, reaching to the glowing shell-map on its stone table ----
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.45, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock' });
  nodePopup(linhFig, 2.0, 1.9, 5.15, { yaw: 0.15, solid: 0.8 });
  const table = buildTable();
  nodePopup(table, 4.4, 0.5, 3.6, { yaw: -0.38, solid: 1.0 });
  // ---- hall dressing inside the sharp band ----
  pearlLamp(-7.5, -9.5, 1.25); pearlLamp(8.2, -10.5, 1.25); pearlLamp(-8.8, 4.5, 1.1); pearlLamp(10.5, 3.8, 1.1);
  H.popup(...drumPiece(1.25), { x: -9.8, z: -11, yaw: 0.4, scale: 1.5 });
  H.popup(...drumPiece(1.0), { x: 12.5, z: -9, yaw: -0.35, scale: 1.35 });
  for (const [x, z, s] of [[-13.5, 0.5, 1.5], [-14.8, 1.8, 1.15], [14.2, 0.8, 1.45], [13.0, 2.4, 1.1], [-6.5, -12.8, 1.3], [7.0, -13.2, 1.3]]) H.popup(...jarPiece(1.35, 1.8), { x, z, yaw: x * 0.3, scale: s });
  H.popup(...clamPiece(2.4), { x: -6.2, z: 4.2, yaw: 0.5, scale: 1.5 });
  H.popup(...clamPiece(1.8), { x: 12.8, z: 5.5, yaw: -0.6, scale: 1.3 });
  // low jade bank segments closing the hall sides (wallPiece recoloured by placement under bamboo/palms)
  H.popup(...wallPiece(12, 3.4), { x: -20, z: -9, yaw: 1.05, res: 0.8 });
  H.popup(...wallPiece(12, 3.4), { x: 20.5, z: -10, yaw: -1.05, res: 0.8 });
  // water plants ringing the dais + foreground lotus corners (blurred bottom edge)
  lotusCluster(-14.5, 7.5, 1.5); lotusCluster(15, 8.5, 1.4); lotusCluster(-11, 11, 1.7, 1); lotusCluster(12, 12.5, 1.6, 1);
  lotusCluster(-18, -3, 1.2); lotusCluster(18.5, -2.5, 1.2);
  reedGroup(-16.5, 2.5, 1.25, 0.4); reedGroup(17, 3.5, 1.2, -0.5); reedGroup(-13, -10.5, 1.1, 0.8); reedGroup(14.5, -11.5, 1.1, -0.7);
  reedGroup(-7.5, 10.5, 1.35, 0.2); reedGroup(8.5, 11, 1.3, -0.2);
  const bamboo = (x, z, s, yaw) => { const b = makeBambooClump(H, Math.abs(Math.round(x * 3)) + 3); b.scale.setScalar(s); swayGroups.push({ g: b, phase: x, amp: 0.02 }); return nodePopup(b, x, z, 6.4 * s, { yaw, sway: 0.4 }); };
  const palm = (x, z, s, yaw) => { const p = makeArecaPalm(H, Math.abs(Math.round(z * 3)) + 5); p.scale.setScalar(s); swayGroups.push({ g: p, phase: z, amp: 0.018 }); return nodePopup(p, x, z, 5.6 * s, { yaw, sway: 0.3 }); };
  bamboo(-19.5, -6, 1.5, 0.5); bamboo(20, -5, 1.45, -0.5); bamboo(-17, 6.5, 1.3, 0.9);
  palm(-15.5, -13, 1.7, 0.4); palm(16, -13.5, 1.6, -0.4); palm(19, 5, 1.4, -0.9);
  // koi circling the dais above the water (movers on the clock)
  fishOrbit = new H.THREE.Group(); fishOrbit.position.set(DAIS[0], 0, DAIS[1]); H.scene.add(fishOrbit);
  for (let i = 0; i < 6; i++) {
    const piv = new H.THREE.Group();
    const a = i / 6 * Math.PI * 2, r = 12.5 + (i % 3) * 2.2;
    piv.position.set(Math.cos(a) * r * 0.72, 1.6 + (i % 3) * 0.75, Math.sin(a) * r * 0.72 * 0.72);
    piv.rotation.y = -a + Math.PI / 2;
    const fc = cardMesh(H, fishPiece(1.5 - (i % 2) * 0.25), ns(), { parent: piv });
    fc.rotation.z = 0.12;
    fishOrbit.add(piv);
    fishPivots.push({ piv, baseRy: piv.rotation.y, baseY: piv.position.y, phase: i * 1.1 });
  }
}

// ---- life: rising bubbles, butterflies at the lotus ----
{
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 53, wind: [0.5, 0.35] });
  life.motes({ count: 38, colors: ['#dff2e6', '#9fd8c8', '#cfeeda'], size: [0.05, 0.13], speed: [0.2, 0.55], height: [0.4, 5], rise: 0.4, glow: 0.5 });
  if (!flags.TEST) life.flyers({ count: 4, colors: ['#f2a8c8', '#ffd98a'], size: 0.13, anchors: [[-14.5, 7.5], [15, 8.5]], roam: 1.6, height: [1.4, 2.2] });
  life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- film wiring: already risen; one push-in over 6 s; elder nods, Linh reaches, map glow pulses ----
const glide = glideSchedule({ duration: 6, fps: 60, holdStart: 0.4, easeIn: 1.2, easeOut: 1.3, holdEnd: 0.5 });
const camAt = (t) => {
  const u = glide(Math.min(6, Math.max(0, t)));
  const tgt = [-0.6 + 1.8 * u, 3.2 - 0.3 * u, -4.2 + 4.4 * u];
  const azim = -0.18 + 0.24 * u, dist = 40 - 24.5 * u, pitch = 41 - 4 * u;
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.1 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(6, Math.max(0, t))); return { pos: c.pos, dist: 40 - 24.5 * u, pitchDeg: 41 - 4 * u }; }, { duration: 6, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = glide(Math.min(6, Math.max(0, t)));
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(-2 * (1 - u) + 1.6 * u, 3.8 * (1 - u) + 3.4 * u, -4.5 * (1 - u) + 0.2 * u); // focus travels elder -> Linh/map
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(2.2, () => H.recordFlap({ size: 0.3, up: true, pan: -0.15, distance: 9, key: 'elder-nod1' }));
H.cue(4.4, () => H.recordFlap({ size: 0.25, up: true, pan: 0.1, distance: 9, key: 'elder-nod2' }));

H.onStep((t) => {
  // elder turtles: slow nod (main) + gentle head turns (all)
  for (const e of elders) {
    const p = e.parts;
    const nod = (0.5 + 0.5 * Math.sin(t * 0.85 + e.phase - 1.2)) * e.amp;
    p.neckG.rotation.x = 0.5 + nod * 0.12 + Math.sin(t * 1.25 + e.phase) * 0.018;
    p.headG.rotation.x = -0.65 - nod * 0.08 + Math.sin(t * 0.9 + e.phase) * 0.03;
    p.headG.rotation.y = Math.sin(t * 0.45 + e.phase * 1.7) * 0.16;
    p.body.rotation.x = Math.sin(t * 0.8 + e.phase) * 0.012;
  }
  // canonical Linh (s04 makeModernFigure): reach toward the map, gaze swinging map <-> elder
  if (linhFig) {
    const p = linhFig.userData.parts;
    const reach = 0.5 + 0.5 * Math.sin(t * 1.05 - 0.4);
    p.armR.rotation.x = -0.8 - reach * 0.3;
    p.armR.rotation.z = -0.5 - reach * 0.18;
    p.armL.rotation.x = 0.15 + Math.sin(t * 1.3) * 0.04;
    p.armL.rotation.z = 0.25 + Math.sin(t * 1.3 + 0.5) * 0.03;
    p.headG.rotation.y = 0.05 + Math.sin(t * 0.55) * 0.14; // map (right) -> elder (left), face stays readable to camera
    p.headG.rotation.x = -0.26 - Math.sin(t * 0.55) * 0.06 + Math.sin(t * 1.7) * 0.02;
    p.body.rotation.x = 0.03 + Math.sin(t * 1.6) * 0.015 + reach * 0.03;
  }
  // glowing map: halo breathes, map card wobbles a whisper
  if (mapHalo) { const s2 = 1 + Math.sin(t * 2.1) * 0.07; mapHalo.scale.set(s2, s2, 1); }
  if (mapGroup) mapGroup.rotation.z = Math.sin(t * 1.6) * 0.025;
  // koi circle, plants sway, banners breathe
  if (fishOrbit) fishOrbit.rotation.y = t * 0.07;
  for (const f of fishPivots) {
    f.piv.rotation.y = f.baseRy + Math.sin(t * 1.8 + f.phase) * 0.18;
    f.piv.position.y = f.baseY + Math.sin(t * 2.2 + f.phase) * 0.16;
  }
  for (const s2 of swayGroups) { s2.g.rotation.z = Math.sin(t * 0.9 + s2.phase) * s2.amp; s2.g.rotation.x = Math.cos(t * 0.7 + s2.phase) * s2.amp * 0.6; }
  for (const b of bannerCloths) b.cloth.rotation.y = Math.sin(t * 0.9 + b.phase) * 0.13;
});

H.start();
