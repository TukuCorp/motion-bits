// Shot 01 "Đêm Trăng Truy Vấn Sử Tướng / Moonlit Interrogation" — Tưởng Giới papercraft pilot.
// Paper spec: BRIEF ancient Vietnamese citadel courtyard at night, big moon; Taoist priest interrogates
// the young Sử Tướng clutching his head inside a ring of spear soldiers; purple darkness gathers; slow
// push-in, 5 s, 1920x1080 60fps, no narration/captions. SUBJECT centre: priest (left) pointing at the
// young man (centre-right) in the soldiers' ring. STOCK cardstock. PALETTE see shared/pieces.js header
// (night purple ground slabs, stone grey walls+towers, moon silver, bronze/gold accents, indigo priest,
// cream young man, navy leak). LIGHT night moon key from upper left side, blue fill, warm brazier lamps.
// LENS fov 26 pitch ~44 push-in dist 42->27, tilt-shift band on the ring. GROUND printed stone-slab
// courtyard with Cổ Loa spiral rings and a purple corruption blotch. LAYOUT gate+wall+towers back,
// moon disc above wall, side walls funneling, braziers/banners/drums/pines dressing, foreground pine.
// MOTION rise on cue 0.3s flat-stack, camera push-in whole shot, priest point bob + cloak sway, young
// flinch pulses, purple curls circling, flames flicker, banners/pines sway. LIFE embers (motes glow),
// moths at braziers (flyers), low mist. TYPES figures T-cross models; wall merlon cards with gate hole;
// octagon prism towers; disc moon/drums/shields; banner/brazier node groups; crossed pines are crosses.
// SOUND paper flaps from the rise (harness-logged), sparse recordFlap on flinches. QA stills t=0.1/2.5/4.9
// + clip timeline 5s60fps, measure --profile night vs teardown/frames/shot_001.jpg.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard, prismFold } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, wallPiece, moonPiece, drumPiece, shieldPiece, jarPiece, bannerPiece, flamePiece, brazierBowl, curlPiece, makeFigure, spearPiece, swordPiece, drumMedallion, rampartPiece, sunStar, bird } from '../../shared/pieces.js';

const YOUNG = [0.7, 0.3];
const H = createHarness({
  ground: C.groundDark, stock: '#f0e8d8', mood: 'night',
  bounds: { x0: -72, x1: 72, z0: -72, z1: 46 },
  view: { pitch: 44, dist: 42, fov: 26, target: [0, 1.7, -1.2] },
  testView: { dist: 21, target: [0.2, 2.6, -0.6] },
  heroHeight: 3.6, autoOpen: false, roam: true, crossTurn: 24, subject: YOUNG,
});
const { flags } = H;
let seedN = 900; const ns = () => (seedN += 13);

// ---- printed courtyard ground: stone slabs, Cổ Loa spiral, purple corruption ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = C.groundDark; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#55507e', '#454166', '#615c8c'], {});
    // slab grid with jitter (world units -> px via X/Z), washed over so the grid stays quiet
    const cell = 7.0;
    for (let gz = H.bounds.z0; gz < H.bounds.z1; gz += cell) for (let gx = H.bounds.x0; gx < H.bounds.x1; gx += cell) {
      const jx = (rnd() - 0.5) * 0.6, jz = (rnd() - 0.5) * 0.6, cols = [C.slabA, C.slabB, C.slabC];
      g.fillStyle = P2.rgba(cols[Math.floor(rnd() * 3)], 0.32 + rnd() * 0.22);
      g.beginPath();
      const corners = [[gx + jx, gz + jz], [gx + cell - 0.1 + jx, gz + jz], [gx + cell - 0.1 + jx, gz + cell - 0.1 + jz], [gx + jx, gz + cell - 0.1 + jz]];
      corners.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z))));
      g.closePath(); g.fill();
    }
    washes(['#6a6694', '#5d5988'], {});
    // Cổ Loa spiral rings centred on the interrogation spot: bronze arcs stepping in
    for (let k = 0; k < 4; k++) {
      g.strokeStyle = P2.rgba(k % 2 ? C.bronzePale : C.bronzeDark, 0.5 - k * 0.06); g.lineWidth = (0.34 - k * 0.04) * ppu;
      g.beginPath(); g.arc(X(YOUNG[0]), Z(YOUNG[1]), (6.4 - k * 1.25) * ppu, 0.3 * k, 6.0 - 0.4 * k); g.stroke();
    }
    // Đông Sơn ground medallions: sun star + bird ring printed into the courtyard slabs
    const groundStar = (cx, cz, r, col, alpha) => {
      g.save(); g.globalAlpha = alpha; g.fillStyle = col;
      g.beginPath();
      for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, rr = (i % 2 ? r * 0.42 : r) * ppu; const x = X(cx) + Math.cos(a) * rr, y = Z(cz) + Math.sin(a) * rr; i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.closePath(); g.fill();
      g.strokeStyle = col; g.lineWidth = r * 0.14 * ppu; g.beginPath(); g.arc(X(cx), Z(cz), r * 1.35 * ppu, 0, 7); g.stroke();
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.62 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + 0.5; g.save(); g.translate(X(cx) + Math.cos(a) * r * 1.48 * ppu, Z(cz) + Math.sin(a) * r * 1.48 * ppu); g.rotate(a + 1.9); g.scale(ppu, ppu); bird(g, 0, 0, r * 0.22, 0); g.restore(); }
      g.restore();
    };
    groundStar(YOUNG[0], YOUNG[1], 3.0, C.bronzePale, 0.5);
    groundStar(-3.4, -8.5, 1.15, C.bronze, 0.55);
    groundStar(3.8, -9.5, 1.15, C.bronze, 0.55);
    groundStar(0.4, 6.5, 1.3, C.bronzeDark, 0.5);
    // leading slab path from the foreground to the gate, curving through the ring
    const pathPts = [];
    for (let t = 0; t <= 1.001; t += 0.04) { const z = 22 - t * 38; pathPts.push([Math.sin(t * 5.2) * 2.2 + (1 - t) * 1.5, z]); }
    g.strokeStyle = P2.rgba('#b9b5cc', 0.22); g.lineWidth = 1.8 * ppu; g.lineCap = 'round'; g.lineJoin = 'round';
    g.beginPath(); pathPts.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke();
    // purple corruption blotch under the young man (torn paper, deepest at centre)
    const blob = (k, col) => Array.from({ length: 30 }, (_, i) => { const a = i / 30 * Math.PI * 2, r = k * (1 + 0.22 * Math.sin(a * 3 + 1) + 0.13 * Math.sin(a * 7)); return [YOUNG[0] + Math.cos(a) * r, YOUNG[1] + Math.sin(a) * r * 0.82]; });
    torn(blob(4.4, 1), P2.rgba(C.purpleDeep, 0.38), P2.rgba(C.purplePale, 0.4));
    torn(blob(2.9, 1), P2.rgba(C.purple, 0.42), P2.rgba(C.purpleDeep, 0.35));
    torn(blob(1.6, 1), P2.rgba('#331d57', 0.5), 'rgba(0,0,0,0)');
    // dense centre detail so the sharp band is never bare slabs: cracks, pebbles, bronze studs along the rings
    for (let k = 0; k < 900; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 17, x = YOUNG[0] + Math.cos(a) * r, z = YOUNG[1] + Math.sin(a) * r * 0.9;
      const kind = rnd();
      if (kind < 0.4) { g.strokeStyle = P2.rgba('#3d3a5c', 0.55); g.lineWidth = 0.07 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); let px = x, pz = z; for (let s2 = 0; s2 < 3; s2++) { px += (rnd() - 0.5) * 1.6; pz += (rnd() - 0.5) * 1.6; g.lineTo(X(px), Z(pz)); } g.stroke(); }
      else if (kind < 0.75) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#8d8aa8' : '#4a4768', 0.55); g.beginPath(); g.ellipse(X(x), Z(z), (0.1 + rnd() * 0.16) * ppu, (0.07 + rnd() * 0.12) * ppu, rnd() * 3, 0, 7); g.fill(); }
      else { g.fillStyle = P2.rgba(C.bronzePale, 0.65); g.beginPath(); g.arc(X(x), Z(z), 0.09 * ppu, 0, 7); g.fill(); }
    }
    for (let k = 0; k < 4; k++) { const rr = 6.4 - k * 1.25; for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2 + k * 0.12; g.fillStyle = P2.rgba(C.bronze, 0.55); g.beginPath(); g.arc(X(YOUNG[0] + Math.cos(a) * rr), Z(YOUNG[1] + Math.sin(a) * rr), 0.13 * ppu, 0, 7); g.fill(); } }
    // extra fine marks inside the hero ring (the end frame's sharp band lives here)
    for (let k = 0; k < 650; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 9.5, x = YOUNG[0] + Math.cos(a) * r, z = YOUNG[1] + Math.sin(a) * r;
      if (rnd() < 0.55) { g.strokeStyle = P2.rgba(rnd() < 0.5 ? '#2e2a4a' : '#a49ec0', 0.6); g.lineWidth = 0.06 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 1.8), Z(z + (rnd() - 0.5) * 1.8)); g.stroke(); }
      else { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#7d7a9e' : '#3f3c60', 0.7); g.beginPath(); g.ellipse(X(x), Z(z), (0.08 + rnd() * 0.13) * ppu, (0.06 + rnd() * 0.1) * ppu, rnd() * 3, 0, 7); g.fill(); }
    }
    // scattered pebbles + moon glints in drifts
    drifts((x, y) => {
      if (rnd() < 0.6) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#a9a7bc' : '#5c587e', 0.7); g.beginPath(); g.ellipse(x, y, 2.4 + rnd() * 3, 1.6 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#e9edf4', 0.55); g.lineWidth = 1.4; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.moveTo(x, y - 3); g.lineTo(x, y + 3); g.stroke(); }
    }, { n: 5000 });
  });
}
printGround();

// ---- helpers for node groups (figures, banners, braziers) on hinges ----
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
function cardIn(H2, piece, seed, o = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H2.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: 56, seed, back: o.back || 'mirror', folds: [] });
  if (o.x !== undefined) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  if (o.ry) m.rotation.y = o.ry;
  if (o.parent) o.parent.add(m);
  return m;
}
const flames = [], curls = [], spears = [], bannerCloths = [];
function brazier(x, z, s = 1) {
  const g = new H.THREE.Group();
  cardIn(H, brazierBowl(1.7), ns(), { y: 0.35, parent: g, back: 'kraft' });
  cardIn(H, brazierBowl(1.7), ns(), { y: 0.35, z: -0.3, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  const fl = new H.THREE.Group(); fl.position.y = 0.95; g.add(fl);
  cardIn(H, flamePiece(0.78, 1.6), ns(), { parent: fl });
  g.scale.setScalar(s);
  const h = nodePopup(g, x, z, 2.4 * s, { solid: 0.8 * s });
  flames.push(fl); H.lamp(x, 1.8 * s, z, 0.9, 10); H.glowing(g);
  return h;
}
function banner(x, z, yaw, s = 1) {
  const g = new H.THREE.Group();
  cardIn(H, [rectPts(0.16, 6.4), (P) => { P.gradient(C.wood, C.woodDark, 0.8); P.felt(0.6); }], ns(), { y: 0, parent: g, back: 'kraft' });
  cardIn(H, [ell(0, 0.16, 0.16, 0.16, 14), (P) => { P.fill(C.gold); }], ns(), { y: 6.4, parent: g, back: 'kraft' });
  const cloth = new H.THREE.Group(); cloth.position.set(0.85 * s, 2.6, 0.06); g.add(cloth);
  cardIn(H, bannerPiece(1.5, 3.6), ns(), { parent: cloth });
  g.scale.setScalar(s);
  bannerCloths.push(cloth);
  return nodePopup(g, x, z, 6.6 * s, { yaw, sway: 0.25 });
}
// bamboo clump: three banded stalks + leaf tufts in one node group
function bambooClump(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  const stalkPaint = (P) => {
    P.gradient('#6d8a4e', '#4c6636', 0.7); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = '#c9bd8a'; for (let yy = 0.7; yy < 5.4; yy += 1.05) ctx.fillRect(-0.16, yy, 0.32, 0.09); });
  };
  const leafPaint = (P) => { P.gradient('#5d7d42', '#3c552c', 0.4); P.felt(0.7); P.marks('tick', { color: P2.shade('#5d7d42', 0.4), alpha: 0.5, size: 0.08, angle: 0.7 }); };
  const leafTuft = [[-1.15, 0], [-0.4, 0.42], [-0.68, 0.72], [0, 1.0], [0.68, 0.72], [0.4, 0.42], [1.15, 0]];
  [[-0.55, 5.2, 0.12, 0], [0.1, 6.1, -0.05, 0.5], [0.65, 4.6, -0.16, 1.0], [-0.15, 5.6, 0.05, 1.35]].forEach(([ox, hh, lean, ry], i) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 0, i * 0.16 - 0.24); piv.rotation.set(0, ry, lean); g.add(piv);
    cardIn(H, [trap(0.44, 0.26, 0, hh), stalkPaint], ns(), { parent: piv, back: 'kraft' });
    cardIn(H, [leafTuft, leafPaint], ns(), { y: hh - 0.3, parent: piv });
    cardIn(H, [leafTuft, leafPaint], ns(), { y: hh * 0.66, z: 0.1, ry: 0.7, parent: piv });
    cardIn(H, [leafTuft, leafPaint], ns(), { y: hh * 0.4, z: -0.08, ry: -0.5, parent: piv });
  });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 6.2 * s, { yaw, sway: 0.45, solid: 0.8 * s });
}
// areca/banana palm: ringed leaning trunk + drooping frond cards + nut cluster
function palmTree(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  const trunkPaint = (P) => {
    P.gradient('#8a7350', '#66522f', 0.7); P.felt(0.8);
    P.draw((ctx) => { ctx.fillStyle = '#4c3a20'; for (let yy = 0.4; yy < 3.6; yy += 0.55) ctx.fillRect(-0.3, yy, 0.6, 0.1); });
  };
  const trunk = new H.THREE.Group(); trunk.rotation.z = 0.09; g.add(trunk);
  cardIn(H, [trap(0.62, 0.34, 0, 3.7), trunkPaint], ns(), { parent: trunk, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.set(-0.3, 3.65, 0); trunk.add(crown);
  const frond = [[0, 0], [0.24, 0.7], [0.15, 1.9], [0, 2.7], [-0.15, 1.9], [-0.24, 0.7]];
  const frondPaint = (P) => {
    P.gradient('#5f7f43', '#3e582c', 0.4); P.felt(0.7);
    P.draw((ctx) => { ctx.strokeStyle = '#33491f'; ctx.lineWidth = 0.07; ctx.beginPath(); ctx.moveTo(0, 0.1); ctx.lineTo(0, 2.6); ctx.stroke(); });
    P.marks('tick', { color: P2.shade('#5f7f43', 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  for (let i = 0; i < 7; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 7 * Math.PI * 2 + 0.3; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.85 - (i % 3) * 0.22; piv.add(tilt);
    cardIn(H, [frond, frondPaint], ns(), { parent: tilt });
  }
  for (const [nx, nz] of [[0.22, 0.1], [-0.18, 0.16], [0.02, -0.22]]) cardIn(H, [ell(0, 0.17, 0.17, 0.17, 12), (P) => { P.gradient('#7a8a4a', '#556336', 0.4); }], ns(), { x: nx, y: -0.18, z: nz, parent: crown });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 5.4 * s, { yaw, sway: 0.35, solid: 0.7 * s });
}
// weapon rack: bar + crossed spears + leaning shields, as one node group
function weaponRack(x, z, yaw, s = 1) {
  const g = new H.THREE.Group();
  cardIn(H, [rectPts(3.0, 0.2, 1.3), (P) => { P.gradient(C.wood, C.woodDark, 0.5); P.felt(0.6); }], ns(), { parent: g, back: 'kraft' });
  for (const lx of [-1.3, 1.3]) cardIn(H, [rectPts(0.18, 1.5), (P) => { P.gradient(C.woodDark, '#3a2814', 0.5); }], ns(), { x: lx, parent: g, back: 'kraft' });
  for (const sx of [-1, 0, 1]) {
    const piv = new H.THREE.Group(); piv.position.set(sx * 0.85, 0, 0.12 + (sx === 0 ? 0.1 : 0)); piv.rotation.z = sx * 0.1; g.add(piv);
    cardIn(H, spearPiece(3.6), ns(), { parent: piv });
  }
  cardIn(H, shieldPiece(0.8), ns(), { x: -1.55, y: 0.05, z: 0.3, ry: 0.35, parent: g });
  cardIn(H, shieldPiece(0.8), ns(), { x: 1.6, y: 0.05, z: 0.25, ry: -0.3, parent: g });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 3.8 * s, { yaw, solid: 1.1 * s });
}
function soldier(x, z, yaw, seed, withSpear = true, s = 1) {
  const fig = makeFigure(H, { style: 'soldier', seed, scaleF: s });
  const parts = fig.userData.parts;
  parts.armR.rotation.x = withSpear ? -0.35 : -1.15; // spear hand low / sword arm raised forward
  parts.armL.rotation.x = 0.12;
  if (withSpear) {
    const piv = new H.THREE.Group(); piv.position.set(0.62, 0, 0.18); fig.add(piv);
    cardIn(H, spearPiece(4.9), ns(), { parent: piv });
    cardIn(H, spearPiece(4.9), ns(), { z: -0.24, ry: -Math.PI / 2, parent: piv });
    spears.push(piv);
  } else {
    const piv = new H.THREE.Group(); piv.position.set(0, -1.02, 0.1); parts.armR.add(piv);
    piv.rotation.x = -0.4;
    cardIn(H, swordPiece(1.8), ns(), { parent: piv });
  }
  const h = nodePopup(fig, x, z, 3.9 * s, { yaw, solid: 0.75 * s });
  return { h, fig, parts };
}

// ---- build the world (or the ?test cards) ----
let youngFig, priestFig, hazeGroup;
const brazierPts = [];
if (flags.TEST) {
  const y = makeFigure(H, { style: 'young', seed: 3, scaleF: 1.35 }); youngFig = y;
  y.userData.parts.armL.rotation.z = 2.5; y.userData.parts.armL.rotation.x = -0.35; y.userData.parts.armR.rotation.z = -2.5; y.userData.parts.armR.rotation.x = -0.35; y.userData.parts.headG.rotation.x = -0.06;
  nodePopup(y, 0.4, -0.5, 5, { yaw: 0.3 });
  const p = makeFigure(H, { style: 'priest', seed: 4, scaleF: 1.5 }); priestFig = p;
  p.userData.parts.armR.rotation.x = -1.38;
  nodePopup(p, -3.4, -3.2, 5.6, { yaw: 0.9 });
  soldier(3.8, -2.4, -0.7, 5, true, 1.25);
  H.popup(...drumPiece(1.25), { x: -2.5, z: 1.8, yaw: 0.2 });
  H.popup(...wallPiece(10, 5.5), { x: 1, z: -7, yaw: 0 });
  H.popup(...moonPiece(4), { x: 5, z: -15 });
  brazier(-4.5, 1.5, 1); brazier(4.2, 0.5, 1);
} else {
  // moon + far wall + gate + towers
  H.popup(...moonPiece(5.2), { x: 0.5, z: -24, scale: 1.45, res: 0.7 });
  const archHole = [[-1.7, 0], [1.7, 0], [1.7, 3.1], [0.8, 4.3], [-0.8, 4.3], [-1.7, 3.1]];
  H.popup(...wallPiece(36, 7.2), { x: 0, z: -16.5, holes: [archHole], res: 0.85 });
  { // dark gate recess behind the arch + studded door leaves ajar
    const doorPaint = (P) => { P.gradient('#8a6238', '#5f3f20', 0.4); P.felt(0.6); P.draw((g) => { g.fillStyle = '#3a2412'; g.fillRect(-0.06, 0, 0.12, 3.9); for (let yy = 0.6; yy < 3.8; yy += 1.15) g.fillRect(-1.75, yy, 3.5, 0.09); g.fillStyle = C.bronzePale; for (const dx of [-1.35, -0.6, 0.6, 1.35]) for (let yy = 0.45; yy < 3.8; yy += 0.65) { g.beginPath(); g.arc(dx, yy, 0.1, 0, 7); g.fill(); } }); };
    H.popup(rectPts(3.6, 3.9), doorPaint, { x: 0, z: -17.6, yaw: 0, res: 0.7 });
  }
  for (const sx of [-1, 1]) {
    const towerPaints = {
      wall: (P) => { P.gradient(C.stone, P2.shade(C.stone, -0.22), 0.4); P.felt(0.7); P.marks('brick', { color: P2.shade(C.stone, -0.5), alpha: 0.5, size: 0.12 }); },
      roof: (P) => { P.gradient(C.bronzeDark, '#46351c', 0.5); P.felt(0.6); P.marks('scale', { color: P2.shade(C.bronze, 0.25), alpha: 0.5, size: 0.1 }); },
    };
    const tw = prismFold(P2.shape.ngon(10, 2.3), { h: 8.2, roof: 'pyramid', roofH: 2.6, center: true, paper: H.paper, seed: 60 + sx, paints: towerPaints, print: H.cardOpts(sx * 4.6, -15.5) });
    tw.name = 'gate tower';
    nodePopup(tw, sx * 4.6, -15.5, 10.8, { yaw: sx * 0.18, solid: 2.0 });
    H.popup(...shieldPiece(0.8), { x: sx * 3.1, z: -15.2, yaw: sx * 0.4, scale: 1.1 });
  }
  // lintel between towers over the gate
  H.popup(rectPts(7.6, 1.1, 0), (P) => { P.gradient(C.woodDark, '#3a2814', 0.4); P.felt(0.7); P.draw((g) => { g.fillStyle = C.gold; sunStarPoly(g, 0, 0.55, 0.42); g.fillStyle = C.bronzePale; for (let x = -3.4; x <= 3.4; x += 0.85) { g.beginPath(); g.arc(x, 0.55, 0.09, 0, 7); g.fill(); } }); }, { x: 0, z: -15.4, yaw: 0 });
  function sunStarPoly(g, cx, cy, r) { g.beginPath(); for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, rr = i % 2 ? r * 0.45 : r; const x = cx + Math.cos(a) * rr, y = cy + Math.sin(a) * rr; i ? g.lineTo(x, y) : g.moveTo(x, y); } g.closePath(); g.fill(); }
  // side walls funneling the courtyard (Cổ Loa spiral hint: stepped segments curving in)
  for (const sx of [-1, 1]) {
    const wp = wallPiece(17, 5.4); const wmat = H.printed(wp[0], wp[1], { cross: true, res: 0.85 });
    H.popup(wp[0], null, { x: sx * 14.5, z: -11, yaw: sx * 1.0, materials: wmat, res: 0.85 });
  }
  // banners flanking the gate + a banner row along the path, braziers, drums (all scaled to the bigger figures)
  banner(-3.4, -12.8, 0.25, 1.5); banner(3.4, -12.8, -0.25, 1.5);
  banner(-4.2, -6.8, 0.3, 1.35); banner(4.4, -7.2, -0.3, 1.35);
  for (const [x, z, s] of [[-5.2, 3.2, 1.9], [5.8, 2.2, 1.8], [-6.2, -4.2, 1.7], [6.8, -5.2, 1.7], [-2.8, -11.5, 1.5], [3.2, -11.8, 1.5], [-7.6, -9.5, 1.6], [8.2, -10.5, 1.6]]) { brazier(x, z, s); brazierPts.push([x, z]); }
  H.popup(...drumPiece(1.3), { x: -6.4, z: -10.5, yaw: 0.35, scale: 1.6 });
  H.popup(...drumPiece(1.05), { x: 7.0, z: -11.5, yaw: -0.3, scale: 1.8 });
  H.popup(...drumPiece(0.9), { x: 6.2, z: 5.2, yaw: 0.5, scale: 2.0 });
  H.popup(...drumPiece(1.15), { x: -7.4, z: 4.4, yaw: -0.4, scale: 1.5 });
  // jar clusters (scaled to the figures)
  for (const [x, z, s] of [[7.2, -2.6, 1.9], [8.4, -1.6, 1.4], [7.8, -3.8, 1.25], [-8.0, 1.6, 1.6], [-9.0, 2.8, 1.15], [-7.4, 3.4, 1.3]]) H.popup(...jarPiece(1.35, 1.8), { x, z, yaw: x * 0.3, scale: s });
  weaponRack(-8.8, -4.8, 0.95, 1.5); weaponRack(8.6, -3.8, -0.9, 1.5); weaponRack(-6.8, 5.4, 0.5, 1.35);
  weaponRack(6.6, 4.6, -0.55, 1.35); weaponRack(-5.9, -6.4, 0.75, 1.45);
  // close prop ring around the interrogation so the end frame's sharp band is full
  for (const [x, z, s] of [[-6.4, 1.8, 1.7], [6.9, 0.6, 1.65], [-4.2, -6.8, 1.55], [4.6, -6.4, 1.55]]) { brazier(x, z, s); brazierPts.push([x, z]); }
  H.popup(...drumPiece(1.05), { x: -5.9, z: -4.6, yaw: 0.55, scale: 1.7 });
  H.popup(...drumPiece(0.95), { x: 6.1, z: -4.2, yaw: -0.5, scale: 1.65 });
  H.popup(...jarPiece(1.35, 1.8), { x: -5.6, z: 5.8, yaw: 0.4, scale: 1.7 });
  H.popup(...jarPiece(1.35, 1.8), { x: 7.6, z: 3.6, yaw: -0.3, scale: 1.5 });
  weaponRack(-4.4, 6.6, 0.6, 1.5);
  for (const [x, z, s] of [[-3.9, 7.4, 2.05], [4.1, 7.0, 2.0]]) { brazier(x, z, s); brazierPts.push([x, z]); }
  for (const [x, z, yaw] of [[-9.6, -7.4, 0.55], [-10.5, -5.9, 0.7], [10.4, -6.6, -0.55], [9.7, -8.2, -0.4]]) H.popup(...shieldPiece(0.85), { x, z, yaw, scale: 1.7 });
  const stoneBlock = (w, h) => [[[ -w / 2, 0], [w / 2, 0], [w * 0.42, h * 0.82], [w * 0.3, h], [-w * 0.34, h], [-w * 0.44, h * 0.8]], (P) => { P.gradient(C.stone, P2.shade(C.stone, -0.25), 0.4); P.felt(0.7); P.marks('brick', { color: P2.shade(C.stone, -0.45), alpha: 0.45, size: 0.09 }); P.draw((g) => { g.fillStyle = P2.shade(C.stone, -0.3); g.fillRect(-w / 2, 0, w, h * 0.12); }); }];
  for (const [x, z, s] of [[10.4, -1.4, 1.5], [-11.0, -2.2, 1.6], [-9.4, 4.2, 1.7], [11.2, 2.6, 1.4]]) H.popup(...stoneBlock(2.6, 1.5), { x, z, scale: s, solid: 1.0 });
  // Cổ Loa spiral earth ramparts: three stepped rings of packed-earth segments curving round the courtyard
  const rampartRing = (r, h, a0, a1, n, cx = 0, cz = -2) => {
    for (let i = 0; i < n; i++) {
      const a = a0 + (a1 - a0) * (i + 0.5) / n, x = cx + Math.sin(a) * r, z = cz + Math.cos(a) * r;
      const yaw = Math.atan2(cx - x, cz - z);
      const segW = 2 * Math.PI * r * (a1 - a0) / n * 1.08;
      const rp = rampartPiece(segW, h); const rmat = H.printed(rp[0], rp[1], { cross: true, res: 0.8 });
      H.popup(rp[0], null, { x, z, yaw, materials: rmat, res: 0.8 });
    }
  };
  rampartRing(12.8, 2.5, Math.PI * 0.62, Math.PI * 1.55, 9);   // inner ring, back-left sweeping round
  rampartRing(15.0, 3.4, Math.PI * 0.72, Math.PI * 1.62, 9);   // middle ring, taller
  rampartRing(17.2, 4.2, Math.PI * 0.86, Math.PI * 1.66, 8);   // outer ring
  rampartRing(13.8, 2.7, Math.PI * 0.1, Math.PI * 0.46, 5); // right-side return
  // stone steps up to the gate + a stepped platform before the arch
  for (let k = 0; k < 3; k++) {
    const stepPaint = (P) => { P.gradient(P2.shade(C.stone, 0.06 - k * 0.06), P2.shade(C.stone, -0.3), 0.4); P.felt(0.7); P.marks('brick', { color: P2.shade(C.stone, -0.45), alpha: 0.4, size: 0.09 }); };
    H.popup(rectPts(8.5 - k * 0.7, 0.62), stepPaint, { x: 0, z: -12.9 + k * 0.85, yaw: 0, res: 0.85 });
  }
  // bamboo clumps and areca palms (Vietnamese courtyard planting) — foreground clump blurs at bottom-left
  bambooClump(-10.5, -5.5, 1.7, 0.4); bambooClump(11.0, -4.5, 1.55, -0.5); bambooClump(-9.5, 5.5, 1.9, 0.9); bambooClump(10.5, 4.5, 1.5, -0.8);
  palmTree(-7.2, -13.2, 1.9, 0.4); palmTree(7.4, -13.6, 1.75, -0.5); palmTree(-11.5, 1.5, 1.6, 0.8); palmTree(12.0, 0.5, 1.45, -0.7);
  palmTree(-11.8, 10.5, 2.0, 1.1);

  // ==== the interrogation: priest, young man, soldier ring (hero pieces, ~1/3 of the end frame) ====
  youngFig = makeFigure(H, { style: 'young', seed: 21, scaleF: 1.38 });
  { const p = youngFig.userData.parts; p.armL.rotation.z = 2.5; p.armL.rotation.x = -0.35; p.armR.rotation.z = -2.5; p.armR.rotation.x = -0.35; p.headG.rotation.x = -0.06; }
  nodePopup(youngFig, YOUNG[0], YOUNG[1], 5.2, { yaw: 0.32, solid: 0.9 });
  priestFig = makeFigure(H, { style: 'priest', seed: 22, scaleF: 1.52 });
  { const p = priestFig.userData.parts; p.armR.rotation.x = -1.38; p.armR.rotation.z = -0.2; p.armL.rotation.x = 0.25; p.headG.rotation.y = 0.15; if (p.cloak) p.cloak.rotation.x = 0.12; }
  nodePopup(priestFig, -2.9, -2.5, 5.8, { yaw: 0.9, solid: 0.95 });
  // ring of soldiers around the young man, front gap left open for the camera, priest's gap at 232 deg
  const angles = [55, 100, 142, 185, 272, 312];
  angles.forEach((deg, i) => {
    const a = deg * Math.PI / 180, r = 5.3 + (i % 2) * 0.45;
    const x = YOUNG[0] + Math.sin(a) * r, z = YOUNG[1] + Math.cos(a) * r;
    const yaw = Math.atan2(YOUNG[0] - x, YOUNG[1] - z);
    soldier(x, z, yaw, 30 + i * 3, i % 3 !== 2, 1.26 + (i % 2) * 0.06);
  });
  soldier(-5.2, -12.6, 0.35, 51, true, 1.3); soldier(5.4, -12.4, -0.3, 52, false, 1.3); // gate guards
  // purple darkness: curl cards circling the young man (movers, animated on the clock)
  hazeGroup = new H.THREE.Group(); hazeGroup.position.set(YOUNG[0], 0, YOUNG[1]); H.scene.add(hazeGroup);
  for (let i = 0; i < 7; i++) {
    const a = 2.2 + i * 0.55, r = 2.0 + (i % 3) * 0.55; // back arc only: wisps silhouette behind the young man
    const piv = new H.THREE.Group(); piv.position.set(Math.sin(a) * r, 0.7 + (i % 2) * 0.8, Math.cos(a) * r);
    piv.rotation.y = a + 1.2;
    cardIn(H, curlPiece(0.7 + (i % 3) * 0.16), ns(), { parent: piv });
    hazeGroup.add(piv); curls.push({ piv, phase: i * 0.9, baseY: piv.position.y, baseRy: piv.rotation.y });
  }
}

// ---- life: embers at the braziers, moths, low mist ----
if (!flags.TEST) {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 41, wind: [0.8, 0.45] });
  life.motes({ count: 42, colors: ['#ffb45a', '#ff8a3a', '#ffe0a0'], size: [0.045, 0.11], speed: [0.25, 0.6], height: [0.3, 2.2], rise: 0.5, glow: 1, night: 1 });
  life.flyers({ count: 10, colors: ['#f0e8d4', '#d9c9a0'], size: 0.16, anchors: brazierPts.slice(0, 4).length ? brazierPts.slice(0, 4) : [[0, 0]], roam: 2.2, height: [1.2, 2.2], night: 0.9 });
  life.flyers({ count: 7, colors: ['#ffd98a'], size: 0.07, glow: 1, anchors: [[YOUNG[0], YOUNG[1]], [-4, -3], [5, -4]], roam: 3.2, height: [0.8, 1.8], night: 1 });
  life.mist({ count: 6, size: [7, 10], y: 0.45, alpha: 0.07, drift: 0.18, color: '#8a84b8', night: 1.3 });
  life.setNight(1);
  life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
} else {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 41, wind: [0.8, 0.45] });
  life.motes({ count: 24, colors: ['#ffb45a'], size: [0.05, 0.1], glow: 1, night: 1 });
  life.setNight(1); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- film wiring: rise on cue, push-in camera, character beats ----
const glide = glideSchedule({ duration: 5, fps: 60, holdStart: 0.25, easeIn: 1.1, easeOut: 1.2, holdEnd: 0.35 });
const camAt = (t) => {
  const u = glide(Math.min(5, Math.max(0, t)));
  // wide establishing on the citadel -> close on the young man's face (subject grows ~2.9x)
  const tgt = [0.4 * u, 2.2 + 1.4 * u, -3.6 + 3.9 * u];
  const azim = -0.26 + 0.15 * u, dist = 59 - 41 * u, pitch = 42 - 5 * u;
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.12 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(5, Math.max(0, t))); return { pos: c.pos, dist: 59 - 41 * u, pitchDeg: 42 - 5 * u }; }, { duration: 5, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = glide(Math.min(5, Math.max(0, t)));
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(YOUNG[0] * u, 3.4 * u + 2.2 * (1 - u), YOUNG[1] * u - 2 * (1 - u)); // focus travels gate -> young man's head
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0.3, () => H.setOpen(true));
H.cue(2.1, () => H.recordFlap({ size: 0.25, up: true, pan: -0.2, distance: 6, key: 'flinch1' }));
H.cue(3.9, () => H.recordFlap({ size: 0.3, up: true, pan: 0.1, distance: 6, key: 'flinch2' }));

// deterministic beats on the fixed clock
H.onStep((t) => {
  const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
  if (youngFig) {
    const p = youngFig.userData.parts;
    const flinch = Math.exp(-Math.pow((t - 2.15) * 2.2, 2)) + Math.exp(-Math.pow((t - 3.95) * 2.2, 2));
    const breathe = Math.sin(t * 2.1) * 0.03;
    p.body.rotation.x = 0.08 + flinch * 0.2 + breathe;
    p.headG.rotation.x = -0.06 + flinch * 0.3 + Math.sin(t * 1.7) * 0.04; // face up to camera; flinch dips it
    p.armL.rotation.z = 2.5 - flinch * 0.16 + Math.sin(t * 2.3) * 0.03;
    p.armR.rotation.z = -2.5 + flinch * 0.16 - Math.sin(t * 2.3 + 0.4) * 0.03;
  }
  if (priestFig) {
    const p = priestFig.userData.parts;
    p.armR.rotation.x = -1.38 + Math.sin(t * 1.4) * 0.07; // pointing, pressing the interrogation
    if (p.cloak) p.cloak.rotation.x = 0.12 + Math.sin(t * 1.1 + 1) * 0.045;
    p.body.rotation.x = Math.sin(t * 0.9) * 0.02;
  }
  if (hazeGroup) {
    hazeGroup.rotation.y = t * 0.16; // darkness slowly circling tighter
    for (const c of curls) { c.piv.position.y = c.baseY + Math.sin(t * 1.3 + c.phase) * 0.16; c.piv.rotation.y = c.baseRy + Math.sin(t * 0.7 + c.phase) * 0.25; }
  }
  flames.forEach((f, i) => { f.rotation.z = Math.sin(t * 7 + i * 1.7) * 0.06; f.rotation.x = Math.sin(t * 5.3 + i) * 0.04; });
  spears.forEach((s2, i) => { s2.rotation.z = Math.sin(t * 0.8 + i * 1.3) * 0.012; });
  bannerCloths.forEach((b, i) => { b.rotation.y = Math.sin(t * 0.9 + i * 2.1) * 0.14; });
});

H.start();
