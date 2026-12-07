// Shot 06 "Rơi Vào Mỏ Kim Tiền / Falling into the Gold-Money Mine" — Tưởng Giới papercraft short.
// Paper spec: BRIEF night, full-moon portal (Cổng Tam Giới) above the Gold-Money Mine; Linh is swept
// down a giant slide of joss paper (vàng mã) pouring from the portal, spinning, and lands on the
// money pile; a golden square-tailed flying creature crosses the big moon far behind. Camera flies
// forward past hanging foreground bill layers along the stream. 6 s, 1920x1080 60fps, no narration.
// SUBJECT centre: Linh tumbling down the bill chute (mid) into a sprawled landing on the pile (end).
// STOCK cardstock warm cream. PALETTE (from research row 6 + shared C): joss gold #e8c96a/#d9a441 on
// pale #f4e3ac, silver coin bronze, night indigo ground #3a3660, big moon silver #e9edf4, portal
// purples #5b3a8c/#3c2560 with gold rims. LIGHT night moon key #c8d6ff side, warm torch lamps,
// purple portal lamp. LENS fov 26, fly-through pitch 42->37, tilt-shift band tracking Linh.
// GROUND printed night-earth mine yard: swirled bill trail from portal to pile, Dong Son ground
// medallion under the pile, scattered bill/coin prints, cracked earth. LAYOUT portal+moon backdrop
// with two medallion pillars and gate drums, bill chute centre, pile foreground centre, mine dressing
// (fence, guard platform, sacks, bundles, ingots, torches, bamboo, areca palms) packing the sides.
// MOTION world already risen (autoOpen); Linh slides the chute curve spinning with flailing pose,
// landing bill burst flips up at the touch; joss bills rain from the portal nonstop; portal ring
// turns slowly; golden bird crosses the moon flapping; torch flames flicker. LIFE embers, fireflies,
// low mist. TYPES portal ring card with a cut hole on pillars; chute = shingled bill cards on a
// curve; pile = stepped cross mounds + leaning bills; Linh = canonical teen figure from
// s04 (makeModernFigure, seed 41, bob, shock) so she matches shot 4 exactly.
// SOUND paper flaps: whoosh at slide start, burst at landing (recordFlap). QA stills t=0.6/3.0/5.8
// + test/key, clip timeline 6s60fps --audio --verify-frames 4, measure --profile night vs
// teardown/frames/shot_006.jpg.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard, prismFold } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, wallPiece, drumPiece, jarPiece, flamePiece, brazierBowl, sunStar, bird, rampartPiece } from '../../shared/pieces.js';
import { MC, cardIn, softMoonPiece, jossBillPiece, ingotPiece, bundlePiece, sackPiece, pileMoundPiece, portalRingPiece, portalPillarPiece, coinStringPiece, birdBodyPiece, birdWingPiece } from './local-pieces.js';
import { makeModernFigure } from '../s04/local-pieces.js';

const PILE = [0, 1.8];
const H = createHarness({
  ground: MC.nightGround, stock: '#f0e8d8', mood: 'night',
  bounds: { x0: -72, x1: 72, z0: -72, z1: 46 },
  view: { pitch: 42, dist: 55, fov: 26, target: [0, 4, -8] },
  testView: { dist: 17, target: [0, 2.6, 0.4] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 24, subject: PILE,
});
const { flags } = H;
let seedN = 6100; const ns = () => (seedN += 13);
// seeded rand for layout (deterministic build)
let rs = 1234567; const srand = () => { rs = (rs * 16807) % 2147483647; return (rs - 1) / 2147483646; };
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;

// ---- printed mine-yard ground: night earth, bill trail swirl, Dong Son medallion, scatter ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = MC.nightGround; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#554f84', '#3d3866', '#5d5890'], {});
    // dusty mine plaza around the pile (lighter packed earth)
    const plaza = (cx, cz, r, col, a) => { g.fillStyle = P2.rgba(col, a); g.beginPath(); g.ellipse(X(cx), Z(cz), r * ppu, r * 0.82 * ppu, 0, 0, 7); g.fill(); };
    plaza(PILE[0], PILE[1], 16, '#756fa6', 0.55);
    plaza(0, -12, 12, '#6a6496', 0.45);
    plaza(-16, -6, 10, '#655f96', 0.35); plaza(16, -6, 10, '#655f96', 0.35);
    washes(['#6a6494'], {});
    // the bill trail: a swirling gold river of printed bills from the portal base to the pile
    const trailPts = [];
    for (let t = 0; t <= 1.001; t += 0.02) {
      const z = -20 + t * 22, x = Math.sin(t * 7.5) * (2.6 - t * 1.2);
      trailPts.push([x, z]);
    }
    g.strokeStyle = P2.rgba('#8a7648', 0.35); g.lineWidth = 4.6 * ppu; g.lineCap = 'round'; g.lineJoin = 'round';
    g.beginPath(); trailPts.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke();
    // printed bills scattered along the trail and plaza (lying flat in the print)
    for (let k = 0; k < 260; k++) {
      const onTrail = rnd() < 0.55;
      let x, z;
      if (onTrail) { const t = rnd(); z = -20 + t * 23; x = Math.sin(t * 7.5) * (2.6 - t * 1.2) + (rnd() - 0.5) * 5; }
      else { const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 14; x = PILE[0] + Math.cos(a) * r; z = PILE[1] + Math.sin(a) * r * 0.9; }
      const w = (0.9 + rnd() * 0.9) * ppu, h = w * 0.48, a = rnd() * Math.PI * 2;
      g.save(); g.translate(X(x), Z(z)); g.rotate(a);
      g.fillStyle = P2.rgba(rnd() < 0.6 ? '#d9a441' : '#e8c96a', 0.5 + rnd() * 0.3); g.fillRect(-w / 2, -h / 2, w, h);
      g.strokeStyle = P2.rgba('#6e4a12', 0.6); g.lineWidth = 0.05 * ppu; g.strokeRect(-w / 2, -h / 2, w, h);
      g.fillStyle = P2.rgba('#6e4a12', 0.65); g.beginPath(); g.ellipse(0, 0, w * 0.16, h * 0.2, 0, 0, 7); g.fill();
      g.restore();
    }
    // Dong Son ground medallion under the pile: sun star + bird ring printed in the plaza
    const groundStar = (cx, cz, r, col, alpha) => {
      g.save(); g.globalAlpha = alpha; g.fillStyle = col;
      g.beginPath();
      for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, rr = (i % 2 ? r * 0.42 : r) * ppu; const x = X(cx) + Math.cos(a) * rr, y = Z(cz) + Math.sin(a) * rr; i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.closePath(); g.fill();
      g.strokeStyle = col; g.lineWidth = r * 0.13 * ppu;
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.4 * ppu, 0, 7); g.stroke();
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.68 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + 0.4; g.save(); g.translate(X(cx) + Math.cos(a) * r * 1.54 * ppu, Z(cz) + Math.sin(a) * r * 1.54 * ppu); g.rotate(a + 1.9); g.scale(ppu, ppu); bird(g, 0, 0, r * 0.2, 0); g.restore(); }
      g.restore();
    };
    groundStar(PILE[0], PILE[1], 3.4, C.bronzePale, 0.5);
    groundStar(-6.5, -13, 1.4, C.bronze, 0.5);
    groundStar(6.5, -13.5, 1.4, C.bronze, 0.5);
    groundStar(0, -19.5, 1.7, C.bronzePale, 0.45);
    // dense centre detail: cracks, pebbles, coin glints (the sharp band is never bare)
    for (let k = 0; k < 1100; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 19, x = Math.cos(a) * r * 0.9, z = -4 + Math.sin(a) * r;
      const kind = rnd();
      if (kind < 0.38) { g.strokeStyle = P2.rgba('#272344', 0.55); g.lineWidth = 0.07 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); let px = x, pz = z; for (let s2 = 0; s2 < 3; s2++) { px += (rnd() - 0.5) * 1.7; pz += (rnd() - 0.5) * 1.7; g.lineTo(X(px), Z(pz)); } g.stroke(); }
      else if (kind < 0.72) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#8d8aa8' : '#4a4768', 0.55); g.beginPath(); g.ellipse(X(x), Z(z), (0.1 + rnd() * 0.17) * ppu, (0.07 + rnd() * 0.12) * ppu, rnd() * 3, 0, 7); g.fill(); }
      else { g.fillStyle = P2.rgba('#e8c96a', 0.7); g.beginPath(); g.arc(X(x), Z(z), 0.1 * ppu, 0, 7); g.fill(); }
    }
    drifts((x, y) => {
      if (rnd() < 0.65) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#a9a7bc' : '#5c587e', 0.65); g.beginPath(); g.ellipse(x, y, 2.2 + rnd() * 3, 1.5 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#e8c96a', 0.5); g.lineWidth = 1.3; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.moveTo(x, y - 3); g.lineTo(x, y + 3); g.stroke(); }
    }, { n: 5000 });
  });
}
printGround();

// ---- node-group helpers (copied patterns from s01) ----
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
const flames = [], swayCards = [];
function brazier(x, z, s = 1) {
  const g = new H.THREE.Group();
  cardIn(H, brazierBowl(1.7), ns(), { y: 0.3, parent: g, back: 'kraft' });
  cardIn(H, brazierBowl(1.7), ns(), { y: 0.3, z: -0.3, ry: -Math.PI / 2, parent: g, back: 'kraft' });
  const fl = new H.THREE.Group(); fl.position.y = 0.9; g.add(fl);
  cardIn(H, flamePiece(0.78, 1.6), ns(), { parent: fl });
  cardIn(H, flamePiece(0.78, 1.6), ns(), { z: -0.2, ry: -Math.PI / 2, parent: fl });
  g.scale.setScalar(s);
  const h = nodePopup(g, x, z, 2.6 * s, { solid: 0.8 * s });
  flames.push(fl); H.lamp(x, 1.9 * s, z, 0.9, 11); H.glowing(g);
  return h;
}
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
    cardIn(H, [leafTuft, leafPaint], ns(), { y: hh - 0.3, parent: piv }).scale.setScalar(0.8);
    cardIn(H, [leafTuft, leafPaint], ns(), { y: hh * 0.66, z: 0.1, ry: 0.7, parent: piv }).scale.setScalar(0.8);
    cardIn(H, [leafTuft, leafPaint], ns(), { y: hh * 0.4, z: -0.08, ry: -0.5, parent: piv }).scale.setScalar(0.8);
  });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 6.2 * s, { yaw, sway: 0.45, solid: 0.8 * s });
}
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
// mine fence run: posts + two rails, as one node group along local +x
function fenceRun(x, z, yaw, s = 1, len = 9) {
  const g = new H.THREE.Group();
  const railPaint = (P) => { P.gradient('#7a5636', '#54381f', 0.5); P.felt(0.6); P.draw((c) => { c.fillStyle = '#3a2814'; c.fillRect(-len / 2, 0.02, len, 0.05); }); };
  cardIn(H, [rectPts(len, 0.22, 0), railPaint], ns(), { y: 1.55, parent: g, back: 'kraft' });
  cardIn(H, [rectPts(len, 0.22, 0), railPaint], ns(), { y: 0.85, parent: g, back: 'kraft' });
  for (let px = -len / 2 + 0.4; px < len / 2; px += 1.9) {
    cardIn(H, [trap(0.3, 0.24, 0, 2.1), (P) => { P.gradient('#6d4c2c', '#46301a', 0.5); P.felt(0.7); }], ns(), { x: px, parent: g, back: 'kraft' });
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 2.2 * s, { yaw, solid: 0.6 * s });
}
// guard platform: open deck on posts with a tiled roof card over four posts
function guardPlatform(x, z, yaw, s = 1) {
  const g = new H.THREE.Group();
  const postPaint = (P) => { P.gradient('#6d4c2c', '#46301a', 0.5); P.felt(0.7); };
  for (const [px, pz] of [[-1.5, -1.1], [1.5, -1.1], [-1.5, 1.1], [1.5, 1.1]]) {
    cardIn(H, [trap(0.34, 0.28, 0, 3.4), postPaint], ns(), { x: px, z: pz, parent: g, back: 'kraft' });
    cardIn(H, [trap(0.34, 0.28, 0, 3.4), postPaint], ns(), { x: px, z: pz, ry: Math.PI / 2, parent: g, back: 'kraft' });
  }
  const deck = new H.THREE.Group(); deck.position.y = 1.9; deck.rotation.x = -Math.PI / 2; g.add(deck);
  cardIn(H, [rectPts(3.9, 3.0, -1.5), (P) => { P.gradient(C.wood, C.woodDark, 0.4); P.felt(0.7); P.marks('tick', { color: P2.shade(C.wood, -0.4), alpha: 0.4, size: 0.09, angle: 0 }); }], ns(), { parent: deck, back: 'kraft' });
  const roof = new H.THREE.Group(); roof.position.y = 4.5; roof.rotation.x = -0.5; g.add(roof);
  const roofPts = [[-2.6, 0], [2.6, 0], [2.2, 0.5], [0.5, 1.15], [-0.5, 1.15], [-2.2, 0.5]];
  cardIn(H, [roofPts, (P) => { P.gradient('#8a4a34', '#5f3020', 0.4); P.felt(0.6); P.marks('scale', { color: P2.shade('#a85f42', 0.2), alpha: 0.5, size: 0.12 }); }], ns(), { parent: roof, back: 'kraft' });
  cardIn(H, [roofPts, (P) => { P.gradient('#7a4030', '#4e2818', 0.4); }], ns(), { y: 4.5, z: -1.2, rx: 0.55, parent: g, back: 'kraft' });
  // a hanging lantern-less torch bundle + stacked bundles on the deck
  cardIn(H, bundlePiece(1.1, 1.4), ns(), { x: -1.1, y: 2.15, z: 0.4, parent: g });
  cardIn(H, sackPiece(1.3, 1.6), ns(), { x: 1.0, y: 2.1, z: -0.3, parent: g });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 5.6 * s, { yaw, solid: 1.4 * s });
}

// ---- the bill chute curve: portal mouth -> pile (Linh rides this) ----
const chuteCurve = new H.THREE.CatmullRomCurve3([
  new H.THREE.Vector3(0, 8.4, -20.6),
  new H.THREE.Vector3(0.5, 6.5, -16.5),
  new H.THREE.Vector3(-1.7, 4.7, -12),
  new H.THREE.Vector3(1.4, 3.3, -8),
  new H.THREE.Vector3(-1.0, 2.7, -4.5),
  new H.THREE.Vector3(0, 2.9, -1.0),
]);

let linhFig, ringMesh, birdGroup, birdWingL, birdWingR;
const fallingBills = [], burstBills = [], hangBills = [];
let seedL = 99; const lrand = () => { seedL = (seedL * 48271) % 2147483647; return seedL / 2147483647; };

if (flags.TEST) {
  const l = makeModernFigure(H, { seed: 41, scaleF: 1.45, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock' }); linhFig = l;
  const p = l.userData.parts;
  p.armL.rotation.z = -2.3; p.armR.rotation.z = 2.1; p.headG.rotation.x = -0.14;
  p.legs[0].rotation.x = -1.15; p.legs[1].rotation.x = -0.95;
  // note: landing/exact end pose is also set by the onStep pose function below (pure f(t)=end)
  H.popup(...pileMoundPiece(11, 2.2), { x: 0, z: 1.8, cross: true });
  H.popup(...pileMoundPiece(8.4, 1.7), { x: 0, z: 1.8, cross: true, base: 1.3 });
  H.popup(...bundlePiece(1.5, 1.9), { x: -3.4, z: 1.2, yaw: 0.4, scale: 1.3 });
  H.popup(...sackPiece(1.7, 2.1), { x: 3.6, z: 0.8, yaw: -0.3, scale: 1.3 });
  H.popup(...ingotPiece(1.2), { x: -2.6, z: 2.6, cross: true, scale: 1.4 });
  H.popup(...ingotPiece(1.2), { x: 2.8, z: 2.2, cross: true, scale: 1.2 });
  nodePopup(l, 0, 0, 4.6, { yaw: 0.25, solid: 0.8 });
  brazier(-4.5, 0.5, 1.2); brazier(4.6, -0.5, 1.2);
} else {
  // ===== backdrop: big moon, portal ring on pillars, gate drums =====
  H.popup(...softMoonPiece(10), { x: 0, z: -30, scale: 1.18, res: 0.7 });
  for (const sx of [-1, 1]) {
    H.popup(...portalPillarPiece(1.6, 7.4), { x: sx * 6.9, z: -21.5, yaw: sx * 0.12, cross: true, scale: 1.15 });
    H.popup(...drumPiece(1.2), { x: sx * 5.4, z: -19.2, yaw: -sx * 0.35, scale: 1.55 });
  }
  { // portal ring spinning slowly about its centre, in front of the moon
    const g = new H.THREE.Group(); g.position.set(0, 0, -21.8); H.scene.add(g);
    const [pts, paint, holes] = portalRingPiece(7.6, 1.75);
    ringMesh = cardIn(H, [pts, paint], ns(), { y: 10.2, parent: g, holes, back: 'kraft' });
    // hanging coin strings from the ring's upper sides
    for (const sx of [-1, 1]) {
      const piv = new H.THREE.Group(); piv.position.set(sx * 5.9, 14.3, 0.4); g.add(piv);
      cardIn(H, coinStringPiece(3.6, 6), ns(), { parent: piv });
      swayCards.push({ piv, phase: sx * 1.7, amp: 0.07, base: 0 });
    }
  }
  H.lamp(0, 9.5, -19, 1.1, 16); // purple portal glow (tinted by lamp colour default warm? kept low)
  // ===== the money pile (foreground centre) =====
  H.popup(...pileMoundPiece(11.5, 2.2), { x: PILE[0], z: PILE[1], cross: true });
  H.popup(...pileMoundPiece(8.6, 1.7), { x: PILE[0], z: PILE[1], cross: true, base: 1.25 });
  H.popup(...pileMoundPiece(5.9, 1.35), { x: PILE[0], z: PILE[1], cross: true, base: 2.25 });
  // leaning bills + ingots stuck all over the pile
  for (let i = 0; i < 14; i++) {
    const a = -0.4 + (i / 14) * (Math.PI + 0.8); // front arc
    const r = 2.4 + (i % 3) * 1.4;
    const x = PILE[0] + Math.sin(a) * r * 1.25, z = PILE[1] + Math.cos(a) * r * 0.62 + 0.9;
    const y = 0.9 + (i % 4) * 0.45;
    const piv = new H.THREE.Group(); piv.position.set(x, y, z);
    piv.rotation.set(-0.85 - (i % 3) * 0.15, a + (i % 2 ? 0.3 : -0.2), (i % 5 - 2) * 0.14);
    H.scene.add(piv);
    cardIn(H, jossBillPiece(2.3, 1.1, i % 3), ns(), { parent: piv });
  }
  // the landing nest: flat bill cards tilted on the pile top where Linh comes down
  for (let i = 0; i < 7; i++) {
    const piv = new H.THREE.Group();
    piv.position.set(-1.9 + i * 0.62, 3.28 + (i % 2) * 0.14, 1.7 + (i % 3) * 0.42);
    piv.rotation.set(-1.12, (i % 3 - 1) * 0.22, (i % 2 ? 0.16 : -0.12));
    H.scene.add(piv);
    cardIn(H, jossBillPiece(2.0, 0.95, i % 3), ns(), { parent: piv });
  }
  for (const [x, z, s] of [[-4.4, 3.4, 1.5], [4.6, 3.0, 1.35], [-3.2, 5.2, 1.2], [5.6, 4.6, 1.6], [-6.0, 1.2, 1.1]]) {
    H.popup(...ingotPiece(1.15), { x, z, cross: true, scale: s });
  }
  // ===== the chute: shingled bill cards along the curve =====
  {
    const chute = new H.THREE.Group(); H.scene.add(chute);
    const N = 46;
    const m4 = new H.THREE.Matrix4();
    for (let i = 0; i < N; i++) {
      const u = i / (N - 1);
      const pos = chuteCurve.getPoint(u);
      const tan = chuteCurve.getTangent(u).normalize();
      const lat = new H.THREE.Vector3(0, 1, 0).cross(tan).normalize(); // lateral
      const nor = new THREE_VEC(tan).cross(lat).normalize();
      const upv = nor.clone().negate(); // bill's local +y points upslope (against travel)
      m4.makeBasis(lat, upv, nor);
      const w = 6.9 - u * 0.8 + (i % 3) * 0.35;
      const mesh = cardIn(H, jossBillPiece(w, w * 0.46, i % 3), ns(), { parent: chute });
      mesh.position.copy(pos).addScaledVector(nor, -0.12);
      mesh.quaternion.setFromRotationMatrix(m4);
      mesh.rotateZ((i % 4 - 1.5) * 0.07);
      mesh.rotateX((i % 3 - 1) * 0.05);
    }
    // side rails of stacked bills edging the chute
    for (let i = 0; i < 30; i++) {
      const u = (i + 0.5) / 30;
      const pos = chuteCurve.getPoint(u);
      const tan = chuteCurve.getTangent(u).normalize();
      const lat = new H.THREE.Vector3(0, 1, 0).cross(tan).normalize();
      for (const sx of [-1, 1]) {
        const piv = new H.THREE.Group();
        piv.position.copy(pos).addScaledVector(lat, sx * (3.3 - u * 0.4)).add(new H.THREE.Vector3(0, 0.35, 0));
        piv.rotation.set(-0.35, Math.atan2(tan.x, tan.z) + (sx > 0 ? 0.5 : -0.5), sx * 0.5);
        chute.add(piv);
        cardIn(H, jossBillPiece(1.7, 0.85, (i + (sx > 0 ? 1 : 0)) % 3), ns(), { y: 0.5, parent: piv });
      }
    }
  }
  // ===== falling bills raining from the portal (pure functions of t below) =====
  {
    const rain = new H.THREE.Group(); H.scene.add(rain);
    for (let i = 0; i < 26; i++) {
      const piv = new H.THREE.Group(); rain.add(piv);
      const w = 1.0 + lrand() * 0.85;
      cardIn(H, jossBillPiece(w, w * 0.48, i % 3), ns(), { parent: piv });
      const landR = lrand();
      fallingBills.push({
        piv, w,
        x0: (lrand() - 0.5) * 5.5, y0: 8.2 + lrand() * 3.2, z0: -20.4 + lrand() * 1.2,
        x1: (lrand() - 0.5) * (3 + landR * 5), y1: landR < 0.45 ? 3.4 - landR * 2 : 0.5 + lrand() * 0.8, z1: -3 + lrand() * 6.5,
        period: 2.4 + lrand() * 1.9, phase: lrand(), spinX: 2.2 + lrand() * 3, spinY: 1.5 + lrand() * 2.4,
        sway: 0.3 + lrand() * 0.5, ph: lrand() * 6.28,
      });
    }
  }
  // ===== foreground bill curtains the fly-through camera passes (edges only) =====
  for (const [x, y, z, yaw, s, ph] of [[-9.6, 7.4, -13, 0.5, 1.15, 0], [9.8, 8.0, -12, -0.5, 1.1, 2], [-9.4, 6.0, -6, 0.65, 1.2, 4], [9.6, 6.4, -6.5, -0.6, 1.15, 1]]) {
    const piv = new H.THREE.Group(); piv.position.set(x, y, z); piv.rotation.y = yaw; H.scene.add(piv);
    const big = cardIn(H, jossBillPiece(3.2 * s, 1.55 * s, Math.floor(ph) % 3), ns(), { parent: piv });
    big.rotation.z = (ph % 3 - 1) * 0.3;
    hangBills.push({ piv, ph, baseRy: yaw });
  }
  // ===== mine dressing: fences, guard platform, torches, drums, sacks, bundles, plants =====
  fenceRun(-11.5, -9, 0.5, 1.35, 10); fenceRun(11.5, -9, -0.5, 1.35, 10);
  fenceRun(-12.5, -0.5, 0.95, 1.25, 9); fenceRun(12.5, -0.5, -0.95, 1.25, 9);
  guardPlatform(11.4, -13.5, -0.5, 1.3);
  guardPlatform(-11.6, -14.2, 0.55, 1.2);
  for (const [x, z, s] of [[-8.6, -18.2, 1.6], [8.6, -18.2, 1.6], [-10.8, -7.5, 1.45], [10.8, -7.5, 1.45], [-6.8, 3.6, 1.5], [6.8, 3.2, 1.5], [-5.2, -13.5, 1.3], [5.2, -13.8, 1.3]]) brazier(x, z, s);
  for (const [x, z, s, yaw] of [[-7.8, -4.5, 1.5, 0.5], [7.9, -4.8, 1.45, -0.4], [-8.4, 5.8, 1.35, 0.9], [8.2, 6.2, 1.3, -0.8], [-6.2, -15.5, 1.2, 0.3], [6.4, -15.8, 1.25, -0.3]]) {
    H.popup(...sackPiece(1.6, 2.0), { x, z, yaw, scale: s });
  }
  for (const [x, z, s, yaw] of [[-6.6, -1.8, 1.4, 0.7], [6.7, -1.5, 1.35, -0.6], [-5.8, 7.4, 1.25, 1.1], [5.9, 7.8, 1.2, -1.0], [7.4, -11, 1.3, 0.2], [-7.2, -11.4, 1.3, -0.2]]) {
    H.popup(...bundlePiece(1.5, 1.9), { x, z, yaw, scale: s });
  }
  for (const [x, z, s, yaw] of [[-4.6, -17.5, 1.5, 0.4], [4.8, -17.8, 1.45, -0.4], [-9.6, -12.5, 1.5, 0.8], [9.8, -12.8, 1.45, -0.7]]) {
    H.popup(...jarPiece(1.35, 1.8), { x, z, yaw, scale: s });
  }
  H.popup(...drumPiece(1.05), { x: -9.8, z: 1.8, yaw: 0.5, scale: 1.6 });
  H.popup(...drumPiece(0.95), { x: 10.0, z: 1.2, yaw: -0.45, scale: 1.7 });
  // bamboo + areca palms framing the yard (foreground clumps blur at the bottom corners)
  bambooClump(-13.5, -16, 1.7, 0.4); bambooClump(13.5, -16.5, 1.6, -0.5);
  bambooClump(-12.5, -3, 1.8, 0.8); bambooClump(12.5, -3.5, 1.7, -0.7);
  bambooClump(-11.5, 8.5, 2.1, 1.0); bambooClump(11.5, 8.5, 2.0, -1.0);
  palmTree(-10.5, -18.5, 1.9, 0.4); palmTree(10.5, -19, 1.8, -0.5);
  palmTree(-14, 3.5, 1.8, 0.8); palmTree(14, 3, 1.7, -0.8);
  palmTree(-12.5, 12, 2.1, 1.1); palmTree(12.5, 12.5, 2.0, -1.1);
  // bronze drums flanking the back corners (they read better than earth banks from above)
  H.popup(...drumPiece(1.15), { x: -12.8, z: -17.5, yaw: 0.45, scale: 1.55 });
  H.popup(...drumPiece(1.15), { x: 12.8, z: -17.8, yaw: -0.45, scale: 1.5 });
  // ===== Linh on the chute (mover; posed every step by the slide function) =====
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.45, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock' });
  H.scene.add(linhFig);
  // ===== landing burst: bills on the pile that flip up as she lands =====
  for (let i = 0; i < 9; i++) {
    const a = (i / 9) * Math.PI * 1.5 - 0.4;
    const piv = new H.THREE.Group();
    piv.position.set(Math.sin(a) * (1.8 + (i % 3) * 0.9), 2.95, 1.5 + Math.cos(a) * 1.2);
    H.scene.add(piv);
    const w = 1.7 + (i % 3) * 0.25;
    cardIn(H, jossBillPiece(w, w * 0.48, i % 3), ns(), { y: w * 0.24, parent: piv });
    burstBills.push({ piv, ph: i * 0.85, yaw: a });
  }
  // ===== the golden flying creature crossing the moon =====
  birdGroup = new H.THREE.Group(); H.scene.add(birdGroup);
  cardIn(H, birdBodyPiece(1.55), ns(), { parent: birdGroup });
  birdWingL = new H.THREE.Group(); birdWingL.position.set(-0.5, 0.2, -0.08); birdGroup.add(birdWingL);
  cardIn(H, birdWingPiece(-1, 1.55), ns(), { parent: birdWingL });
  birdWingR = new H.THREE.Group(); birdWingR.position.set(0.5, 0.2, -0.08); birdGroup.add(birdWingR);
  cardIn(H, birdWingPiece(1, 1.55), ns(), { parent: birdWingR });
  birdGroup.rotation.z = -1.3; // beak/head toward +x (flight direction), square tail trailing
  birdGroup.position.set(-24, 15, -26);
}
function THREE_VEC(v) { return v.clone(); }

// ---- life: torch embers, gold fireflies over the pile, low mist ----
if (!flags.TEST) {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 61, wind: [0.5, 0.3] });
  life.motes({ count: 38, colors: ['#ffb45a', '#ff8a3a', '#ffe0a0'], size: [0.045, 0.11], speed: [0.25, 0.6], height: [0.3, 2.4], rise: 0.5, glow: 1, night: 1 });
  life.flyers({ count: 18, colors: ['#ffd98a'], size: 0.07, glow: 1, anchors: [[0, 2], [-6, -6], [6, -8], [0, -16]], roam: 3.4, height: [1.0, 3.2], night: 1 });
  life.mist({ count: 6, size: [7, 10], y: 0.5, alpha: 0.07, drift: 0.16, color: '#7a6ab0', night: 1.3 });
  life.setNight(1);
  life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- the slide: Linh's ride down the chute as a pure function of t ----
function slideS(t) {
  const x = Math.min(1, Math.max(0, (t - 0.45) / 4.55));
  return x < 0.75 ? 0.85 * Math.pow(x / 0.75, 1.7) : 0.85 + 0.15 * sm((x - 0.75) / 0.25);
}
const END_POS = new H.THREE.Vector3(0, 2.3, 1.15); // seated on the pile-top nest
function linhPosAt(t) {
  const s = slideS(t);
  const pt = chuteCurve.getPoint(Math.min(0.999, s));
  const ride = pt.clone(); ride.y -= 0.12; ride.z += 0.35;
  return ride.lerp(END_POS, sm((s - 0.82) / 0.18));
}
function poseLinh(t) {
  if (!linhFig) return;
  const p = linhFig.userData.parts;
  if (flags.TEST) { // fixed landing pose for the material still
    linhFig.position.copy(END_POS); linhFig.rotation.set(0, 0.22, 0.04);
    return;
  }
  const s = slideS(t);
  const endBlend = sm((s - 0.82) / 0.18);
  linhFig.position.copy(linhPosAt(t));
  // twisting ride: yaw rocks ±50° and roll rocks with it, so the face stays readable
  // in the mid frame; both settle as she lands facing the camera, seated on the nest.
  const yaw = Math.sin(s * 8.5) * 0.9 * (1 - endBlend) + endBlend * 0.18;
  const rock = Math.sin(s * 10.5) * 0.5 * (1 - s);
  linhFig.rotation.set(lerp(-0.34, -0.12, endBlend) + Math.sin(s * 7) * 0.15 * (1 - s), yaw, rock + endBlend * 0.04);
  // legs: seated pedalling on top of the bills during the ride, kicked straight
  // out forward (visible against the nest) at the landing
  const pedal = Math.sin(t * 7.2) * 0.3 * (1 - endBlend);
  p.legs[0].rotation.x = lerp(-1.25 + pedal, -1.5, endBlend);
  p.legs[1].rotation.x = lerp(-1.25 - pedal, -1.36, endBlend);
  p.legs[0].rotation.z = lerp(0.18, 0.5, endBlend);
  p.legs[1].rotation.z = lerp(-0.18, -0.46, endBlend);
  // arms: flailing up-out while falling; at the landing the left braces down on the
  // pile while the right stays up, still waving (asymmetric, reads "just landed")
  const wave = Math.sin(t * 5.3) * 0.35;
  p.armL.rotation.z = lerp(-2.35 + wave, -1.05, endBlend);
  p.armR.rotation.z = lerp(2.35 - wave, 2.5 + wave * 0.5, endBlend);
  p.armL.rotation.x = lerp(-0.3 + Math.sin(t * 4.1) * 0.2, -0.55, endBlend);
  p.armR.rotation.x = lerp(-0.3 - Math.sin(t * 4.1 + 1) * 0.2, -0.2, endBlend);
  // head up to the camera, dizzy tilt decaying; hair tufts blown back by the fall
  p.headG.rotation.x = -0.14 + Math.sin(t * 3.1) * 0.05;
  p.headG.rotation.z = Math.sin(s * 6.5) * 0.3 * (1 - s);
  p.body.rotation.x = Math.sin(s * 8) * 0.05 * (1 - s) - endBlend * 0.06;
  (p.strands || []).forEach((st, i) => {
    st.rotation.z = (i ? -1 : 1) * (0.55 - s * 0.2) + Math.sin(t * 9 + i * 2.2) * 0.25 * (1 - s * 0.5);
    st.rotation.x = -0.75 * (1 - s * 0.5) + Math.sin(t * 7.3 + i) * 0.15;
  });
}
H.onStep((t) => {
  poseLinh(t);
  // bill rain from the portal
  for (const b of fallingBills) {
    const f = ((t / b.period + b.phase) % 1 + 1) % 1;
    const x = lerp(b.x0, b.x1, f) + Math.sin(t * 1.9 + b.ph) * b.sway * f;
    const y = lerp(b.y0, b.y1, f * f * 0.35 + f * 0.65);
    const z = lerp(b.z0, b.z1, f) + Math.sin(f * Math.PI) * 1.2;
    b.piv.position.set(x, y, z);
    b.piv.rotation.set(t * b.spinX + b.ph, t * b.spinY + b.ph * 2, Math.sin(t * 2.3 + b.ph) * 0.7);
    const sc = f > 0.93 ? Math.max(0.05, 1 - (f - 0.93) / 0.07) : 1;
    b.piv.scale.setScalar(sc);
  }
  // landing burst bills flip up as Linh touches down (~t 4.9)
  const burst = sm((t - 4.75) / 0.55);
  for (const b of burstBills) {
    const fl = burst * (1 + Math.exp(-Math.max(0, t - 4.95) * 3) * Math.sin(Math.max(0, t - 4.95) * 14 + b.ph) * 0.25);
    b.piv.rotation.set(-1.35 * (1 - fl) - 0.25 * fl, b.yaw, Math.sin(t * 1.7 + b.ph) * 0.08 * burst);
  }
  // portal ring turning very slowly, coin strings swaying
  if (ringMesh) ringMesh.rotation.z = t * 0.05;
  for (const sc2 of swayCards) sc2.piv.rotation.z = Math.sin(t * 1.1 + sc2.phase) * sc2.amp;
  // foreground hanging bills sway gently
  for (const hb of hangBills) {
    hb.piv.rotation.z = Math.sin(t * 1.3 + hb.ph) * 0.06;
    hb.piv.rotation.y = hb.baseRy + Math.sin(t * 0.9 + hb.ph * 2) * 0.08;
  }
  // the golden creature crosses the moon, flapping
  if (birdGroup) {
    const u = Math.min(1, Math.max(0, t / 6));
    birdGroup.position.set(lerp(-24, 24, u), 15 + Math.sin(t * 0.9) * 1.3, -26);
    const flap = Math.sin(t * 6.2) * 0.5;
    birdWingL.rotation.z = -flap - 0.15;
    birdWingR.rotation.z = flap + 0.15;
  }
  flames.forEach((f, i) => { f.rotation.z = Math.sin(t * 7 + i * 1.7) * 0.06; f.rotation.x = Math.sin(t * 5.3 + i) * 0.04; });
});

// ---- film wiring: fly-through camera past the foreground bill layers ----
const glide = glideSchedule({ duration: 6, fps: 60, holdStart: 0.35, easeIn: 1.3, easeOut: 1.7, holdEnd: 0.4 });
const camAt = (t) => {
  const u = glide(Math.min(6, Math.max(0, t)));
  // fly-through: wide on portal+moon, then the target travels with Linh down the chute
  // to the pile, passing the foreground bill layers at the frame edges
  const lp = flags.TEST ? END_POS : linhPosAt(t);
  const k = sm(Math.min(1, u * 1.12));
  const tgt = [lerp(0, lp.x * 0.8, k), lerp(5.2, lp.y + 2.1, k), lerp(-10.5, lp.z, k)];
  const azim = lerp(-0.24, 0.14, u), pitch = lerp(40, 36, u);
  const dist = 66 * Math.pow(25 / 66, Math.pow(u, 0.62)); // exponential close: big on Linh by mid-shot
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.1 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(6, Math.max(0, t))); return { pos: c.pos, dist: 66 * Math.pow(25 / 66, Math.pow(u, 0.62)), pitchDeg: lerp(40, 36, u) }; }, { duration: 6, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  const lp = linhFig ? linhFig.position : { x: 0, y: 3, z: 0 };
  ctx.setFocus(lp.x, lp.y + 2.4, lp.z);
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0.5, () => H.recordFlap({ size: 0.4, up: true, pan: -0.1, distance: 12, key: 'slide' }));
H.cue(4.85, () => H.recordFlap({ size: 0.45, up: true, pan: 0.1, distance: 7, key: 'landing' }));
H.cue(5.35, () => H.recordFlap({ size: 0.25, up: false, pan: 0.3, distance: 7, key: 'settle' }));

H.start();
