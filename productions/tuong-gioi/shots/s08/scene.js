// Shot 08 "Mở Cũi Trên Xe Tiền / Opening the Cage on the Money Cart" — Tưởng Giới papercraft.
// Paper spec: BRIEF (research row 8) forest road beside the royal money cart at night: Linh
// (canonical s04 figure: bob, white top, blue trousers) inserts the key bunch the bound boy
// passed her, turns the lock, swings the cage door open while soldiers and the Vàng Đen
// bandits fight behind the cart; the bearded man grips the bars and steps toward the gap.
// PALETTE (row 8): cage wood browns, iron-chain greys, money-sack golds, torch reds, forest
// greens; night moon key, warm torch practicals. LENS fov 26 PUSH-IN: pitch 43->41, dist
// 54->17.5 exponential, target travelling cart-wide -> Linh + key + lock + man's face. GROUND printed
// forest road (wheel ruts along X), leaf litter + bill/coin scatter dense in the hero clearing,
// Đông Sơn ground medallions. LAYOUT cart side-on centre (plank panel + spoked wheels + banner),
// cage on deck right with hinged barred door, money load left; Linh front-right of the door
// turned back to camera reaching to the lock, face turned back over her shoulder; bound topknot
// boy seated by the wheel; two fighting pairs behind the cart; checkpoint drum + fence left-back;
// bamboo/areca/banana/forest-tree ring, big moon backdrop. MOTION opens already risen (autoOpen
// + t=0 handle snap, s07 pattern); Linh stands on a money chest at the door reaching the big
// brass key into the raised padlock; key turn 3.4-4.25 s, padlock flip, door hinge-pops open
// in the last 1.5 s (4.5-5.6 s), man leans out 5.05-5.9 s; fighters lunge, flames flicker. LIFE fireflies,
// torch embers + moths, low mist. SOUND paper flaps on key turn / door / step. QA stills
// 1.2/3.0/5.8 + test/key, clip timeline 6,60 --audio --verify-frames 4, measure --profile night
// vs teardown/frames/shot_008.jpg. 6 s, 1920x1080 60 fps, no narration/captions.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, bannerPiece, drumPiece, jarPiece, spearPiece, swordPiece, makeFigure, sunStar, bird, moonPiece } from '../../shared/pieces.js';
import { makeModernFigure } from '../s04/local-pieces.js';
import { makeTorch, makeBambooClump, makeAreca } from '../s07/local-pieces.js';
import {
  LC, addCard, makeAncientFigure, ropeWrapPiece, gagPiece, keyPiece, lockPlatePiece,
  padlockBodyPiece, shacklePiece, chainPiece, knifePiece, wheelPiece, plankPanelPiece,
  barPiece, tarpPiece, sackPiece, bundlePiece, ingotPiece, ropeCoilPiece, bushPiece,
  bananaLeafPiece, treeTrunkPiece,
} from './local-pieces.js';

const LOCK = [1.55, 3.6, 0.35]; // world lock-plate centre (derived from Linh's forward-hand reach)
const H = createHarness({
  ground: LC.forestGround, stock: '#e9e1ca', mood: 'night',
  bounds: { x0: -56, x1: 56, z0: -46, z1: 40 },
  view: { pitch: 43, dist: 40, fov: 26, target: [-1.2, 3.2, -1.8] },
  testView: { dist: 15, target: [0.3, 2.6, 0.6] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 24, subject: [0.4, 0.5],
  lens: { focusBand: 0.62, ramp: 0.7, maxBlur: 9 }, // wider sharp band: background fighters read sharper (hc fix)
});
const { flags } = H;
const THREE = H.THREE;
// Opens already risen (brief bar 7; s07 pattern): snap every popup handle to its open rest pose
// on the t=0 cue so no card springs up from flat; only lock/door/man move on the clock.
const popupHandles = [];
{ const origPopup = H.popup.bind(H); H.popup = (...a) => { const r = origPopup(...a); if (r && typeof r.reset === 'function') popupHandles.push(r); return r; }; }
let seedN = 8100; const ns = () => (seedN += 13);
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
function cardIn(parent, piece, o = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: o.px || 56, seed: ns(), back: o.back || 'mirror', folds: [] });
  if (o.x !== undefined || o.y !== undefined || o.z !== undefined) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  if (o.rx) m.rotation.x = o.rx;
  if (o.ry) m.rotation.y = o.ry;
  if (o.rz) m.rotation.z = o.rz;
  parent.add(m);
  return m;
}
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;

// ---- printed forest-road ground: rutted dirt road along X, leaf litter, bill/coin scatter ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = LC.forestGround; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#3d4c34', '#55663f', '#46523e', '#2f3d2a'], {});
    const blob = (cx, cz, r, col, al) => {
      const pts = Array.from({ length: 24 }, (_, i) => { const a = i / 24 * Math.PI * 2, rr = r * (1 + 0.25 * Math.sin(a * 3 + cx) + 0.12 * Math.sin(a * 7 + cz)); return [cx + Math.cos(a) * rr, cz + Math.sin(a) * rr * 0.8]; });
      torn(pts, P2.rgba(col, al), 'rgba(0,0,0,0)');
    };
    blob(-14, -8, 10, '#33402b', 0.45); blob(13, 7, 9, '#3c4c30', 0.4); blob(2, -18, 11, '#2c3826', 0.45); blob(-4, 13, 8, '#4c5c3a', 0.38);
    // the dirt road running east-west through the fighting and the cart (curving twice)
    const roadPts = [];
    for (let t = 0; t <= 1.001; t += 0.025) { const x = -36 + t * 72; roadPts.push([x, 1.2 - t * 2.6 + Math.sin(t * 11) * 0.9]); }
    const strokePath = (ptsArr, col, wdt, al) => { g.strokeStyle = P2.rgba(col, al); g.lineWidth = wdt * ppu; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); ptsArr.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke(); };
    strokePath(roadPts, '#6d5b3d', 8.6, 0.85);
    strokePath(roadPts, '#8a7550', 6.4, 0.8);
    strokePath(roadPts, '#9a855e', 3.4, 0.55);
    for (const off of [-1.9, 1.9]) { // wheel ruts
      const rp = roadPts.map(([x, z]) => [x, z + off + Math.sin(x * 0.4) * 0.15]);
      strokePath(rp, '#4a3c26', 0.75, 0.75);
    }
    // packed-earth clearing under cart + heroes (lighter, so the close band never reads bare)
    g.fillStyle = P2.rgba('#87744e', 0.5); g.beginPath(); g.ellipse(X(-0.5), Z(0.6), 11 * ppu, 7.5 * ppu, 0.08, 0, 7); g.fill();
    g.fillStyle = P2.rgba('#97835c', 0.45); g.beginPath(); g.ellipse(X(0.6), Z(1.6), 7 * ppu, 4.6 * ppu, -0.1, 0, 7); g.fill();
    // Đông Sơn medallions printed in the clearing + by the checkpoint
    const medallion = (cx, cz, r, alpha) => {
      g.save(); g.globalAlpha = alpha; g.fillStyle = '#c9a45c';
      g.save(); g.translate(X(cx), Z(cz)); g.scale(ppu, ppu); sunStar(g, 0, 0, r, 14); g.restore();
      g.strokeStyle = '#c9a45c'; g.lineWidth = r * 0.11 * ppu;
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.32 * ppu, 0, 7); g.stroke();
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.58 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + 0.4; bird(g, X(cx + Math.cos(a) * r * 1.45), Z(cz + Math.sin(a) * r * 1.45), r * 0.2 * ppu, a + 1.9); }
      g.restore();
    };
    medallion(0.7, 3.4, 1.5, 0.4); medallion(-8.6, -4.6, 1.1, 0.38); medallion(6.8, -2.2, 1.0, 0.32);
    // dense leaf litter + grass strokes in and around the clearing
    for (let k = 0; k < 1600; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 20, x = Math.cos(a) * r * 1.25, z = Math.sin(a) * r - 1;
      if (rnd() < 0.62) {
        g.fillStyle = P2.rgba(rnd() < 0.5 ? '#5d7d42' : '#3c552c', 0.5 + rnd() * 0.3);
        g.beginPath(); g.ellipse(X(x), Z(z), (0.14 + rnd() * 0.18) * ppu, (0.08 + rnd() * 0.1) * ppu, rnd() * 3, 0, 7); g.fill();
      } else {
        g.strokeStyle = P2.rgba(rnd() < 0.5 ? '#6d8a4e' : '#33491f', 0.6); g.lineWidth = 0.055 * ppu;
        g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 0.9), Z(z - 0.5 - rnd() * 0.5)); g.stroke();
      }
    }
    // spilled vàng mã scraps + coin dots near the cart (the load burst at the ambush)
    for (let k = 0; k < 300; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 9, x = -1.5 + Math.cos(a) * r * 1.3, z = 0.4 + Math.sin(a) * r * 0.75;
      g.save(); g.translate(X(x), Z(z)); g.rotate(rnd() * 6.3);
      const bw = (0.7 + rnd() * 0.8) * ppu, bh = bw * 0.45;
      g.fillStyle = P2.rgba(rnd() < 0.6 ? '#e8c96a' : '#f2e7b2', 0.32 + rnd() * 0.25); g.fillRect(-bw / 2, -bh / 2, bw, bh);
      g.strokeStyle = P2.rgba('#6e5518', 0.55); g.lineWidth = 0.04 * ppu; g.strokeRect(-bw / 2, -bh / 2, bw, bh);
      g.restore();
    }
    for (let k = 0; k < 700; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 12, x = -1 + Math.cos(a) * r * 1.2, z = 0.6 + Math.sin(a) * r * 0.8;
      g.fillStyle = P2.rgba('#dcb04e', 0.6); g.beginPath(); g.arc(X(x), Z(z), 0.09 * ppu, 0, 7); g.fill();
      if (rnd() < 0.5) { g.fillStyle = P2.rgba('#4a3c26', 0.8); g.fillRect(X(x) - 0.04 * ppu, Z(z) - 0.04 * ppu, 0.08 * ppu, 0.08 * ppu); }
    }
    // cracks + pebbles dense in the hero clearing
    for (let k = 0; k < 800; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 11, x = 0.4 + Math.cos(a) * r, z = 0.8 + Math.sin(a) * r * 0.85;
      if (rnd() < 0.5) { g.strokeStyle = P2.rgba('#2e2416', 0.55); g.lineWidth = 0.06 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 1.6), Z(z + (rnd() - 0.5) * 1.6)); g.stroke(); }
      else { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#8d8570' : '#5d5138', 0.65); g.beginPath(); g.ellipse(X(x), Z(z), (0.08 + rnd() * 0.13) * ppu, (0.06 + rnd() * 0.09) * ppu, rnd() * 3, 0, 7); g.fill(); }
    }
    drifts((x, y) => {
      if (rnd() < 0.55) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#6d8a4e' : '#435c30', 0.7); g.beginPath(); g.ellipse(x, y, 2.6 + rnd() * 3, 1.7 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#dcb04e', 0.5); g.lineWidth = 1.3; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.moveTo(x, y - 3); g.lineTo(x, y + 3); g.stroke(); }
    }, { n: 5000 });
  });
}
printGround();

// ---- shared builders ----
const flames = [], bannerCloths = [], swayCards = [];
function torchAt(x, z, s = 1, yaw = 0) {
  const t = makeTorch(H, { seed: 800 + Math.round(x * 7 + z * 13) });
  t.scale.setScalar(s);
  nodePopup(t, x, z, 4.8 * s, { yaw, sway: 0.04 });
  flames.push(t.userData.parts.flame);
  H.lamp(x, 4.0 * s, z, 0.85, 9);
  return t;
}
function forestTree(x, z, s = 1.6, yaw = 0) {
  const g = new H.THREE.Group();
  cardIn(g, treeTrunkPiece(7.5, 1.05), { back: 'kraft' });
  cardIn(g, treeTrunkPiece(7.5, 1.05), { z: -0.12, ry: -Math.PI / 2, back: 'kraft' });
  const canopy = new H.THREE.Group(); canopy.position.set(0, 6.4, 0); g.add(canopy);
  cardIn(canopy, bushPiece(6.4, 3.0), { y: 0.4, px: 48 });
  cardIn(canopy, bushPiece(4.6, 2.2), { y: 1.9, z: 0.15, px: 48 });
  cardIn(canopy, bananaLeafPiece(3.4, 0.8), { x: -2.4, y: -0.4, rz: 1.15, px: 48 });
  cardIn(canopy, bananaLeafPiece(3.2, 0.8), { x: 2.4, y: -0.4, rz: -1.15, px: 48 });
  g.scale.setScalar(s);
  swayCards.push({ piv: canopy, phase: x * 0.7 + z, amp: 0.02 });
  return nodePopup(g, x, z, 11 * s, { yaw, sway: 0.18, solid: 1.1 * s });
}
function bananaPlant(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  cardIn(g, [trap(0.55, 0.4, 0, 1.6), (P) => { P.gradient('#7d9a5a', '#4c6636', 0.5); P.felt(0.7); P.draw((c) => { c.fillStyle = '#33491f'; for (let y = 0.3; y < 1.5; y += 0.35) c.fillRect(-0.22, y, 0.44, 0.06); }); }], { back: 'kraft' });
  for (let i = 0; i < 5; i++) {
    const piv = new H.THREE.Group(); piv.position.y = 1.55; piv.rotation.y = i / 5 * Math.PI * 2 + 0.4; g.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.75 - (i % 3) * 0.25; piv.add(tilt);
    cardIn(tilt, bananaLeafPiece(3.1 + (i % 2) * 0.5, 0.85), { px: 48 });
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 5.2 * s, { yaw, sway: 0.3, solid: 0.7 * s });
}
function sackCluster(x, z, yaw) {
  const g = new H.THREE.Group();
  cardIn(g, sackPiece(1.6, 2.0), { back: 'kraft' });
  cardIn(g, sackPiece(1.35, 1.7), { x: 1.45, ry: 0.5 });
  cardIn(g, bundlePiece(1.9, 0.95), { x: -1.5, y: 0.02, ry: -0.3 });
  cardIn(g, bundlePiece(1.7, 0.8), { x: -1.45, y: 0.95, ry: 0.15 });
  cardIn(g, ingotPiece(0.85), { x: 0.55, y: 0.02, z: 0.75, ry: 0.4 });
  cardIn(g, ingotPiece(0.7), { x: 0.75, y: 0.55, z: 0.7, ry: -0.2 });
  return nodePopup(g, x, z, 2.4, { yaw, solid: 1.4 });
}

// ---- the money cart + cage (one node group; door/man animated inside) ----
let doorPivot, padlockPivot;
function buildCart() {
  const cart = new H.THREE.Group();
  const DECK = 2.85;
  // bed: front plank panel with Dong Son medallion, back panel, end panels, deck slab
  cardIn(cart, plankPanelPiece(9.2, 1.7), { y: 1.12, z: 1.38, px: 56 });
  cardIn(cart, plankPanelPiece(9.2, 1.7), { y: 1.12, z: -1.38, ry: Math.PI, px: 56 });
  cardIn(cart, plankPanelPiece(2.7, 1.7), { x: -4.6, y: 1.12, ry: -Math.PI / 2, px: 56 });
  cardIn(cart, plankPanelPiece(2.7, 1.7), { x: 4.6, y: 1.12, ry: Math.PI / 2, px: 56 });
  cardIn(cart, plankPanelPiece(9.2, 2.7), { y: DECK + 0.02, rx: -Math.PI / 2, px: 48 }); // deck top (seen from above)
  // under-frame beams + short legs to the road
  for (const bx of [-4.2, 4.2]) for (const bz of [-1.2, 1.2])
    cardIn(cart, [trap(0.3, 0.3, 0, 1.15), (P) => { P.gradient('#54381f', '#3a2814', 0.5); P.felt(0.7); }], { x: bx, y: 0, z: bz, back: 'kraft' });
  // spoked wheels: near pair proud of the panel, far pair on the back face
  for (const [wx, wz] of [[-3.1, 1.62], [3.1, 1.62], [-3.1, -1.62], [3.1, -1.62]]) {
    cardIn(cart, wheelPiece(1.5), { x: wx, y: 0.02, z: wz, px: 64 }); // front-facing wheels (cross planes read as black discs edge-on here)
  }
  // tow poles angling down from the left end to the road + cross pole
  for (const pz of [0.85, -0.85]) {
    const piv = new H.THREE.Group(); piv.position.set(-4.55, 2.5, pz); piv.rotation.z = 2.25; cart.add(piv);
    cardIn(piv, [trap(0.3, 0.2, 0, 5.2), (P) => { P.gradient('#7a5636', '#54381f', 0.6); P.felt(0.7); }], { back: 'kraft' });
  }
  cardIn(cart, [trap(0.2, 0.16, 0, 2.2), (P) => { P.gradient('#7a5636', '#54381f', 0.6); }], { x: -6.9, y: 0.55, z: 0, ry: Math.PI / 2, rz: Math.PI / 2, back: 'kraft' });
  // money load stacked on the deck left of the cage
  cardIn(cart, sackPiece(1.7, 2.1), { x: -3.9, y: DECK, z: -0.5, ry: 0.3 });
  cardIn(cart, sackPiece(1.45, 1.8), { x: -2.4, y: DECK, z: 0.55, ry: -0.4 });
  cardIn(cart, sackPiece(1.3, 1.6), { x: -3.4, y: DECK, z: 0.75, ry: 0.9 });
  cardIn(cart, bundlePiece(2.0, 1.0), { x: -1.9, y: DECK, z: -0.85, ry: 0.2 });
  cardIn(cart, bundlePiece(1.8, 0.9), { x: -1.95, y: DECK + 0.98, z: -0.8, ry: -0.15 });
  cardIn(cart, ingotPiece(0.9), { x: -3.0, y: DECK, z: 1.0, ry: 0.3 });
  cardIn(cart, ropeCoilPiece(0.8), { x: -0.8, y: DECK + 0.06, z: 1.05, rx: -Math.PI / 2 });
  // royal banner pole at the rear-left deck corner
  const pole = new H.THREE.Group(); pole.position.set(-4.35, DECK, -1.15); cart.add(pole);
  cardIn(pole, [trap(0.2, 0.13, 0, 6.8), (P) => { P.gradient('#54381f', '#3a2814', 0.5); P.draw((c) => { c.fillStyle = C.gold; c.beginPath(); c.arc(0, 6.8, 0.16, 0, 7); c.fill(); }); }], { back: 'kraft' });
  const cloth = new H.THREE.Group(); cloth.position.set(0.95, 3.1, 0.06); pole.add(cloth);
  cardIn(cloth, bannerPiece(1.7, 3.6), { px: 56 });
  bannerCloths.push(cloth);

  // ---- the prison cage on the deck (right half) ----
  const cage = new H.THREE.Group(); cage.position.set(1.9, DECK, 0); cart.add(cage);
  const CW = 4.4, CD = 2.4, CH = 4.3;
  // corner posts + top beams
  for (const [px, pz] of [[-CW / 2, CD / 2], [CW / 2, CD / 2], [-CW / 2, -CD / 2], [CW / 2, -CD / 2]])
    cardIn(cage, [trap(0.36, 0.3, 0, CH), (P) => { P.gradient(LC.cageWood, LC.cageDark, 0.4); P.felt(0.7); P.draw((c) => { c.fillStyle = '#c9b98f'; c.fillRect(-0.18, CH * 0.45, 0.36, 0.12); c.fillRect(-0.15, CH * 0.8, 0.3, 0.1); }); }], { x: px, y: 0, z: pz, back: 'kraft' });
  const beam = (w2) => [rectPts(w2, 0.3), (P) => { P.gradient(LC.cageWood, LC.cageDark, 0.4); }];
  cardIn(cage, beam(CW), { y: CH - 0.3, z: CD / 2, x: 0 });
  cardIn(cage, beam(CW), { y: CH - 0.3, z: -CD / 2 });
  cardIn(cage, beam(CD), { x: -CW / 2, y: CH - 0.3, ry: Math.PI / 2 });
  cardIn(cage, beam(CD), { x: CW / 2, y: CH - 0.3, ry: Math.PI / 2 });
  cardIn(cage, beam(CW), { y: 0.02, z: CD / 2 }); // sill
  // fixed front bars (gap centred x=-0.9 where the man's face shows through)
  for (const bx of [-2.05, -1.5, -0.35, 0.3]) cardIn(cage, barPiece(CH - 0.3), { x: bx, y: 0.15, z: CD / 2 });
  // side + back bars
  for (const sx of [-1, 1]) for (const bz of [-0.8, -0.25, 0.3, 0.85]) cardIn(cage, barPiece(CH - 0.3), { x: sx * CW / 2, y: 0.15, z: bz, ry: Math.PI / 2 });
  for (const bx of [-1.9, -1.3, -0.7, -0.1, 0.5, 1.1, 1.7]) cardIn(cage, barPiece(CH - 0.3), { x: bx, y: 0.15, z: -CD / 2 });
  // roof slab + draped canvas tarp over the top front (the cage was tarped: "cũi phủ bạt")
  cardIn(cage, plankPanelPiece(CW + 0.3, CD + 0.3), { y: CH + 0.03, rx: -Math.PI / 2, px: 48 });
  const tarpG = new H.THREE.Group(); tarpG.position.set(-1.15, CH - 0.05, CD / 2 + 0.08); tarpG.rotation.x = 0.12; cage.add(tarpG);
  cardIn(tarpG, tarpPiece(2.6, 0.85), { y: -0.85, px: 52 }); // short tarp back-left only — never over the man's head or the door
  // the hinged door (right section of the front face)
  doorPivot = new H.THREE.Group(); doorPivot.position.set(0.75, 0.12, CD / 2); cage.add(doorPivot);
  cardIn(doorPivot, [trap(0.2, 0.18, 0, CH - 0.35), (P) => { P.gradient(LC.cageWood, LC.cageDark, 0.4); }], { x: 0, back: 'kraft' });
  cardIn(doorPivot, [trap(0.2, 0.18, 0, CH - 0.35), (P) => { P.gradient(LC.cageWood, LC.cageDark, 0.4); }], { x: 1.38, back: 'kraft' });
  cardIn(doorPivot, beam(1.5), { x: 0.72, y: CH - 0.62 });
  cardIn(doorPivot, beam(1.5), { x: 0.72, y: 0.45 });
  for (const bx of [0.42, 0.74, 1.06]) cardIn(doorPivot, barPiece(CH - 0.5), { x: bx, y: 0.35 });
  // diagonal brace + lock plate + padlock (flips open on the clock)
  const brace = new THREE.Group(); brace.position.set(0.15, 0.6, 0.06); brace.rotation.z = 0.72; doorPivot.add(brace);
  cardIn(brace, [rectPts(0.16, 2.3), (P) => { P.gradient(LC.cageWood, LC.cageDark, 0.5); }], {});
  cardIn(doorPivot, lockPlatePiece(0.78, 1.05), { x: 1.38, y: 1.58, z: 0.14, px: 64 }); // raised lock: Linh stands on the money chest, hand at this height
  padlockPivot = new THREE.Group(); padlockPivot.position.set(1.38, 2.12, 0.3); doorPivot.add(padlockPivot);
  cardIn(padlockPivot, shacklePiece(0.3), { y: 0.18, z: -0.04, px: 64 });
  cardIn(padlockPivot, padlockBodyPiece(0.54, 0.48), { y: -0.42, z: 0.02, px: 64 });
  // hanging chain loop on the door + a draped chain from the top corner
  cardIn(doorPivot, chainPiece(1.5, 0.15), { x: 0.3, y: 0.85, z: 0.18, rz: 0.14, px: 52 });
  return cart;
}

// ---- fighters: royal soldiers (shared soldier) vs Vàng Đen bandits (local ancient) ----
const fighters = [];
function soldierFighter(x, z, yaw, seed, weapon) {
  const fig = makeFigure(H, { style: 'soldier', seed, scaleF: 1.42 });
  const p = fig.userData.parts;
  p.armR.rotation.x = -1.15;
  const piv = new THREE.Group(); piv.position.set(0, -1.04, 0.16); p.armR.add(piv);
  if (weapon === 'spear') { piv.rotation.z = Math.PI; cardIn(piv, spearPiece(4.4), { px: 56 }); }
  else { piv.rotation.z = Math.PI; cardIn(piv, swordPiece(1.9), { px: 56 }); }
  nodePopup(fig, x, z, 4.3, { yaw, solid: 0.8 });
  const rec = { fig, p, phase: seed * 1.7, baseX: x };
  fighters.push(rec);
  return rec;
}
function banditFighter(x, z, yaw, seed, weapon) {
  const fig = makeAncientFigure(H, {
    seed, scaleF: 1.42, tunic: LC.banditTunic, trim: LC.scarfRed, legCol: LC.banditDark,
    skin: C.skin, mood: 'fierce', hair: 'scarf', beard: seed % 2 === 0,
  });
  const p = fig.userData.parts;
  p.armR.rotation.x = -1.5; p.armR.rotation.z = -0.3;
  const piv = new THREE.Group(); piv.position.set(0, -1.04, 0.16); p.armR.add(piv);
  if (weapon === 'sword') { piv.rotation.z = Math.PI; cardIn(piv, swordPiece(1.9), { px: 56 }); }
  else { piv.rotation.z = Math.PI; cardIn(piv, knifePiece(1.25), { px: 56 }); }
  p.armL.rotation.x = -0.5;
  nodePopup(fig, x, z, 4.3, { yaw, solid: 0.8 });
  const rec = { fig, p, phase: seed * 2.3 + 1.4, baseX: x };
  fighters.push(rec);
  return rec;
}

// ---- heroes ----
let linhFig, keyPivot, boyFig, manFig, manWrap;
function buildMoneyChest() {
  // money chest Linh climbs on to reach the raised cage lock (front panel carries a Dong Son medallion)
  const g = new THREE.Group();
  cardIn(g, plankPanelPiece(2.8, 1.55), { y: 0.02, z: 0.82, px: 56 });
  cardIn(g, plankPanelPiece(2.8, 1.55), { y: 0.02, z: -0.82, ry: Math.PI, px: 56 });
  cardIn(g, plankPanelPiece(1.65, 1.55), { x: -1.4, y: 0.02, ry: -Math.PI / 2, px: 56 });
  cardIn(g, plankPanelPiece(1.65, 1.55), { x: 1.4, y: 0.02, ry: Math.PI / 2, px: 56 });
  cardIn(g, plankPanelPiece(2.9, 1.75), { y: 1.58, rx: -Math.PI / 2, px: 48 }); // lid Linh stands on
  cardIn(g, lockPlatePiece(0.5, 0.66), { x: 0, y: 0.78, z: 0.9, px: 64 }); // chest hasp plate on the front
  cardIn(g, bundlePiece(1.5, 0.72), { x: -1.05, y: 1.6, z: 0.35, ry: 0.25 }); // bundle stack at her feet, left corner of the lid
  cardIn(g, ingotPiece(0.62), { x: -1.0, y: 2.32, z: 0.3, ry: -0.3 });
  return g;
}
function buildHeroes() {
  nodePopup(buildMoneyChest(), 1.5, 2.3, 1.75, { yaw: 0.06, solid: 1.5 });
  // LINH: canonical s04 figure standing ON the money chest at the cage door, back three-quarter
  // to camera, face turned back over her shoulder, right arm reaching the big key into the raised
  // padlock. Wrap at lid height derived so her hand + key segment cross the lock plate.
  linhFig = makeModernFigure(H, { seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'worried' });
  linhFig.scale.setScalar(1.55);
  const p = linhFig.userData.parts;
  p.armR.rotation.set(-1.45, 0, -0.18); // arm near-horizontal forward: hand at raised-lock height
  p.armL.rotation.set(0.35, 0, 0.5);
  p.headG.rotation.set(-0.3, -2.05, 0.1); // face turned back toward camera over her shoulder, tipped up to the lens
  p.legs[0].rotation.x = -0.16; p.legs[1].rotation.x = 0.14;
  p.body.position.y = -0.02; p.body.rotation.x = 0.08; // standing tall on the chest, slight lean into the lock
  keyPivot = new THREE.Group(); keyPivot.position.set(0.02, -1.06, 0.14); p.armR.add(keyPivot);
  keyPivot.rotation.z = Math.PI; // key shaft continues along the arm direction toward the lock
  addCard(H, keyPivot, keyPiece(0.9), ns(), { px: 72, name: 'key' });
  addCard(H, keyPivot, keyPiece(0.9), ns(), { px: 72, ry: Math.PI / 2, name: 'key side' }); // crossed key cards: one plane always catches the lens
  const linhWrap = new THREE.Group(); linhWrap.position.y = 1.6; linhWrap.add(linhFig); // feet on the chest lid
  nodePopup(linhWrap, 1.5, 2.25, 5.3, { yaw: 2.85, solid: 0.9 }); // derived: hand + key cross the raised lock plate

  // BOY: bound, gagged, topknot — seated on the road by the cart wheel, looking up at Linh.
  boyFig = makeAncientFigure(H, {
    seed: 83, scaleF: 1.04, tunic: LC.boyTunic, trim: '#9c7a3a', legCol: '#8a7a5e',
    skin: '#f6dcb4', mood: 'worried', hair: 'topknot',
  });
  const bp = boyFig.userData.parts;
  bp.body.position.y = -1.35; // seated: butt on the road
  bp.body.rotation.x = -0.1;
  for (const hip of bp.legs) hip.rotation.x = -1.5; // legs folded forward on the ground
  bp.armL.rotation.set(0.6, 0, 0.42); bp.armR.rotation.set(0.6, 0, -0.42); // arms bound behind
  bp.headG.rotation.set(-0.34, 0.18, 0); // looking up at Linh / the cage
  addCard(H, bp.body, ropeWrapPiece(0.92), ns(), { y: 1.55, z: 0.24, rx: 0.12, name: 'rope waist wrap' });
  addCard(H, bp.body, ropeWrapPiece(1.05), ns(), { y: 1.95, z: 0.25, rx: 0.12, rz: 0.62, name: 'rope diagonal' }); // diagonal chest rope, not a box
  addCard(H, bp.headG, gagPiece(0.44), ns(), { y: -0.24, z: 0.3, name: 'gag' });
  nodePopup(boyFig, -1.05, 3.35, 2.3, { yaw: 0.22, solid: 0.8 });

  // MAN: bearded prisoner standing on the deck inside the cage, gripping the front bars.
  manFig = makeAncientFigure(H, {
    seed: 97, scaleF: 1.18, tunic: LC.manTunic, trim: '#6e5a44', legCol: '#6b5b45',
    skin: LC.manSkin, mood: 'grim', hair: 'loose', beard: true,
  });
  const mp = manFig.userData.parts;
  mp.armR.rotation.set(-1.5, 0, -0.45); // hand up-gripping a bar ahead, wide grip
  mp.armL.rotation.set(-1.35, 0, 0.5); // other hand on the bars wide to the left
  mp.headG.rotation.set(0.08, 0.12, 0.04);
  mp.body.rotation.x = 0.07;
  const cuff = new THREE.Group(); cuff.position.set(0, -1.06, 0.18); mp.armR.add(cuff);
  addCard(H, cuff, chainPiece(1.7, 0.15), ns(), { rz: 2.75, px: 56, name: 'wrist chain' }); // drapes from the cuff back toward the bars
  manWrap = new THREE.Group(); manWrap.position.y = 2.85; manWrap.add(manFig); // stands on the cart deck
  nodePopup(manWrap, -1.05, -1.0, 4.1, { yaw: 0.12, solid: 0.8 });
}

// ---- build the world (or the ?test cards) ----
if (flags.TEST) {
  const t = new THREE.Group();
  // cart corner + cage door corner + wheel so the lock reach can be eyeballed
  cardIn(t, plankPanelPiece(7.5, 1.7), { y: 1.12, z: 1.38, px: 56 });
  cardIn(t, plankPanelPiece(7.5, 2.7), { y: 2.87, rx: -Math.PI / 2, px: 48 });
  cardIn(t, wheelPiece(1.5), { x: -3.1, y: 0.02, z: 1.62, px: 64 });
  cardIn(t, wheelPiece(1.5), { x: 2.6, y: 0.02, z: 1.62, px: 64 });
  const cage = new THREE.Group(); cage.position.set(1.2, 2.85, 0); t.add(cage);
  for (const bx of [-1.9, -1.35, -0.3, 0.2]) cardIn(cage, barPiece(4.0), { x: bx, y: 0.15, z: 1.2 });
  doorPivot = new THREE.Group(); doorPivot.position.set(0.62, 0.12, 1.2); cage.add(doorPivot);
  cardIn(doorPivot, [trap(0.2, 0.18, 0, 3.9), (P) => { P.gradient(LC.cageWood, LC.cageDark, 0.4); }], { x: 1.38, back: 'kraft' });
  for (const bx of [0.42, 0.74, 1.06]) cardIn(doorPivot, barPiece(3.8), { x: bx, y: 0.35 });
  cardIn(doorPivot, lockPlatePiece(0.78, 1.05), { x: 1.38, y: 1.58, z: 0.14, px: 64 });
  padlockPivot = new THREE.Group(); padlockPivot.position.set(1.38, 2.12, 0.3); doorPivot.add(padlockPivot);
  cardIn(padlockPivot, shacklePiece(0.3), { y: 0.18, z: -0.04, px: 64 });
  cardIn(padlockPivot, padlockBodyPiece(0.54, 0.48), { y: -0.42, z: 0.02, px: 64 });
  cardIn(t, sackPiece(1.6, 2.0), { x: -3.4, y: 2.85, z: -0.4, ry: 0.4 });
  cardIn(t, bundlePiece(1.9, 0.95), { x: -2.2, y: 2.85, z: 0.7, ry: -0.2 });
  nodePopup(t, -0.6, -1.4, 7.2, { yaw: 0, solid: 1.2 });
  buildHeroes();
  torchAt(-4.6, 0.8, 0.95, 0.2);
} else {
  nodePopup(buildCart(), -2.0, -1.2, 7.4, { yaw: 0, solid: 1.6 });
  buildHeroes();
  // big moon backdrop upper-left
  H.popup(...moonPiece(4.4), { x: -11, z: -27, scale: 1.5, res: 0.7 });
  // fighting pairs behind the cart (soldiers of the court vs the Vàng Đen band)
  soldierFighter(-8.4, -4.9, 1.25, 31, 'spear');
  banditFighter(-6.6, -5.3, -1.5, 32, 'sword');
  banditFighter(5.0, -5.8, 1.5, 33, 'sword');
  soldierFighter(6.8, -5.4, -1.4, 34, 'sword');
  // a third bandit lunging in at the right torch (loot in the fight)
  banditFighter(8.4, -4.2, -0.7, 35, 'knife');
  // checkpoint: bronze drum + fence barrier left-back, jars by the drum
  H.popup(...drumPiece(1.05), { x: -10.8, z: -3.4, yaw: 0.4, scale: 1.55 });
  H.popup(...jarPiece(1.3, 1.7), { x: -8.1, z: -4.4, yaw: 0.5, scale: 1.3 });
  H.popup(...jarPiece(1.15, 1.5), { x: -10.6, z: -4.2, yaw: -0.3, scale: 1.15 });
  const fence = new THREE.Group();
  cardIn(fence, [rectPts(9, 2.5), (P) => { P.gradient('#6e4a26', '#4e3418', 0.45); P.felt(0.7); P.draw((c) => { c.fillStyle = '#8a6238'; c.fillRect(-4.5, 1.7, 9, 0.3); c.fillRect(-4.5, 0.7, 9, 0.3); c.fillStyle = '#3a2814'; for (let x = -4.2; x < 4.5; x += 1.5) c.fillRect(x, 0, 0.24, 2.5); }); }], { back: 'kraft' });
  nodePopup(fence, -10.5, -8.5, 2.8, { yaw: 0.5, solid: 1.2 });
  const fence2 = fence.clone();
  nodePopup(fence2, 10.8, -9.5, 2.8, { yaw: -0.8, solid: 1.2 });
  // torches round the clearing (red flame points of the ambush)
  torchAt(-6.9, -3.4, 1.05, 0.2); torchAt(5.4, -3.9, 1.05, -0.2);
  torchAt(-8.6, 2.6, 0.95, 0.5); torchAt(4.8, 2.2, 0.95, -0.5); // front-right torch lights Linh, the lock and the man's face
  torchAt(-3.4, -11.5, 1.1, 0.1); torchAt(2.2, -12.5, 1.1, -0.1);
  // spilled load clusters around the cart
  sackCluster(-6.4, 1.9, 0.5); sackCluster(5.9, -0.6, -0.7); sackCluster(-5.2, -4.6, 1.1);
  // spare wheel leaning on the cart front-left + rope coils on the road
  const sw = new THREE.Group(); sw.rotation.x = -0.22;
  cardIn(sw, wheelPiece(1.35), { px: 64 });
  nodePopup(sw, -6.2, 0.4, 2.9, { yaw: 0.35, solid: 0.9 });
  const coil = new THREE.Group();
  cardIn(coil, ropeCoilPiece(0.9), { rx: -Math.PI / 2, y: 0.06, px: 52 });
  nodePopup(coil, 4.6, 2.8, 0.4, { yaw: 0.3 });
  // forest ring: background tree line, side planting, blurred foreground clumps
  forestTree(-13, -15, 1.9, 0.3); forestTree(-6, -18, 2.1, -0.2); forestTree(1, -19, 2.0, 0.15);
  forestTree(8, -17, 1.9, -0.3); forestTree(14, -14, 1.8, 0.4); forestTree(-17, -9, 1.7, 0.5); forestTree(17, -8, 1.7, -0.5);
  forestTree(-13.5, 1.5, 1.55, 0.6); forestTree(13.5, 0.5, 1.5, -0.6);
  const b1 = makeBambooClump(H, { seed: 21 }); b1.scale.setScalar(1.8); nodePopup(b1, -9.8, 6.8, 11, { yaw: 0.9, sway: 0.3 });
  const b2 = makeBambooClump(H, { seed: 22 }); b2.scale.setScalar(1.55); nodePopup(b2, 10.4, 5.2, 9.5, { yaw: -0.8, sway: 0.3 });
  const b3 = makeBambooClump(H, { seed: 23 }); b3.scale.setScalar(1.3); nodePopup(b3, -11.5, -3.5, 8, { yaw: 0.4, sway: 0.25 });
  const a1 = makeAreca(H, { seed: 24 }); a1.scale.setScalar(1.7); nodePopup(a1, 11.8, -3.8, 9, { yaw: -0.5, sway: 0.25 });
  const a2 = makeAreca(H, { seed: 25 }); a2.scale.setScalar(1.45); nodePopup(a2, -12.5, -6.5, 7.8, { yaw: 0.5, sway: 0.25 });
  bananaPlant(-7.8, -2.2, 1.15, 0.4); bananaPlant(7.6, -2.8, 1.1, -0.5);
  bananaPlant(-5.8, 4.6, 0.95, 0.9); bananaPlant(6.2, 4.2, 0.9, -0.9);
  // bush + fern dressing inside the sharp band edges
  const bushAt = (x, z, s, yaw) => { const g = new THREE.Group(); cardIn(g, bushPiece(2.6, 1.5), { px: 52 }); cardIn(g, bushPiece(2.0, 1.15), { x: 0.5, y: 0.65, z: -0.3, px: 52 }); nodePopup(g, x, z, 2.1 * s, { yaw, solid: 0.9 * s }); g.scale.setScalar(s); };
  bushAt(-8.8, -1.2, 1.25, 0.4); bushAt(8.9, -1.6, 1.2, -0.4); bushAt(-4.9, -6.2, 1.1, 0.8);
  bushAt(5.1, -6.6, 1.05, -0.7); bushAt(-9.6, 4.4, 1.35, 1.0); bushAt(9.8, 3.6, 1.3, -1.0);
  bushAt(-2.8, -9.8, 1.2, 0.2); bushAt(3.4, -10.6, 1.15, -0.2);
}

// ---- life: fireflies, torch embers + moths, low mist ----
{
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 88, wind: [0.6, 0.35] });
  life.motes({ count: 36, colors: ['#ffb45a', '#ff8a3a', '#ffe0a0'], size: [0.045, 0.11], speed: [0.25, 0.6], height: [0.3, 2.4], rise: 0.5, glow: 1, night: 1 });
  life.flyers({ count: 16, colors: ['#ffd98a'], size: 0.075, glow: 1, anchors: [[0, 2], [-6, -4], [6, -6], [-2, -10]], roam: 3.4, height: [0.9, 2.6], night: 1 });
  life.flyers({ count: 8, colors: ['#f0e8d4'], size: 0.15, anchors: [[-6.9, -3.4], [5.4, -3.9], [-8.6, 2.6]], roam: 2.0, height: [2.6, 4.2], night: 0.9 });
  life.mist({ count: 6, size: [7, 11], y: 0.45, alpha: 0.08, drift: 0.18, color: '#7d8a72', night: 1.25 });
  life.setNight(1);
  life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- beats on the fixed clock: key turn -> padlock flip -> door swing -> man steps out ----
function applyBeats(t) {
  const turnEnv = sm((t - 3.4) / 0.85); // key turns in the raised padlock 3.4-4.25 s
  const doorEnv = sm((t - 4.5) / 1.1); // door swings open in the LAST 1.5 s: 4.5-5.6 s (hc fix timing)
  const stepEnv = sm((t - 5.05) / 0.85); // man leans out of the gap 5.05-5.9 s
  if (linhFig) {
    const p = linhFig.userData.parts;
    const lower = sm((t - 5.25) / 0.65); // hand drops as the door swings free
    p.armR.rotation.x = lerp(-1.45, -0.7, lower) + Math.sin(t * 1.6) * 0.015;
    p.armR.rotation.z = -0.18 + Math.sin(t * 1.3) * 0.02 + turnEnv * (1 - turnEnv) * Math.sin(t * 9) * 0.05;
    p.armL.rotation.x = 0.35 + Math.sin(t * 1.8 + 1) * 0.03 - stepEnv * 0.3;
    p.headG.rotation.set(
      -0.3 + Math.sin(t * 1.4) * 0.02,
      -2.05 + stepEnv * 0.45, // gaze follows the man out of the cage
      0.1);
    p.body.rotation.x = 0.1 + Math.sin(t * 1.5) * 0.012 - stepEnv * 0.04;
  }
  if (keyPivot) keyPivot.rotation.y = turnEnv * 0.6 + (1 - turnEnv) * Math.sin(t * 2.2) * 0.03;
  if (padlockPivot) padlockPivot.rotation.x = -1.3 * sm((t - 4.3) / 0.4); // padlock flips open, hangs
  if (doorPivot) { // hinge pop: swing with a decaying paper quiver past upright
    const pop = t > 4.5 ? 1 + 0.14 * Math.sin((t - 4.5) * 11) * Math.exp(-(t - 4.5) * 3.2) : 1;
    doorPivot.rotation.y = -1.08 * doorEnv * pop;
  }
  if (manFig) {
    const mp = manFig.userData.parts;
    manFig.position.set(stepEnv * 1.9, 0, stepEnv * 1.15); // toward the door gap, out of the bars
    mp.body.rotation.x = 0.07 + stepEnv * 0.16;
    mp.headG.rotation.x = 0.08 - stepEnv * 0.18; // face lifts to the moonlight gap
    mp.armR.rotation.x = -1.5 + Math.sin(t * 1.1) * 0.03 - stepEnv * 0.25;
    mp.legs[1].rotation.x = lerp(0.05, -0.55, stepEnv); // one foot stepping out
  }
  if (boyFig) {
    const bp = boyFig.userData.parts;
    bp.headG.rotation.y = 0.18 + sm((t - 4.6) / 0.8) * 0.55; // watches the door swing, turns to the man
    bp.headG.rotation.x = -0.34 + Math.sin(t * 1.7) * 0.02;
    bp.body.rotation.z = Math.sin(t * 0.9) * 0.015;
  }
  for (const f of fighters) {
    const s1 = Math.sin(t * 3.3 + f.phase), s2 = Math.sin(t * 3.3 + f.phase + 2.1);
    f.p.armR.rotation.x = -1.3 + s1 * 0.24;
    f.p.armL.rotation.x = -0.4 + s2 * 0.18;
    f.fig.position.x = s2 * 0.13; // lunging steps in place
    f.p.body.rotation.x = 0.06 + s1 * 0.05;
    f.p.headG.rotation.y = Math.sin(t * 1.7 + f.phase) * 0.08;
  }
  flames.forEach((f, i) => { f.rotation.z = Math.sin(t * 7 + i * 1.7) * 0.07; f.rotation.x = Math.sin(t * 5.3 + i) * 0.05; });
  bannerCloths.forEach((b, i) => { b.rotation.y = Math.sin(t * 0.9 + i * 2.1) * 0.16; });
  swayCards.forEach((s3) => { s3.piv.rotation.z = Math.sin(t * 0.6 + s3.phase) * s3.amp; });
}
if (flags.TEST && linhFig) {
  const p = linhFig.userData.parts;
  p.headG.rotation.set(-0.12, -2.05, 0.1);
}
H.onStep((t) => applyBeats(t));

// ---- film wiring: push-in from the wide ambush to the cage lock ----
const glide = glideSchedule({ duration: 6, fps: 60, holdStart: 0.35, easeIn: 1.2, easeOut: 1.5, holdEnd: 0.4 });
const camAt = (t) => {
  const u = glide(Math.min(6, Math.max(0, t)));
  const tgt = [lerp(-1.4, 1.0, u), lerp(3.3, 4.55, u), lerp(-2.2, 0.7, u)];
  const azim = lerp(-0.2, 0.3, u), pitch = lerp(43, 41, u); // end azimuth east of south: lock/key clear of Linh's head
  const dist = 54 * Math.pow(17.5 / 54, u); // exponential close to Linh + key + lock + man's face at the end (hc fix)
  return { tgt, azim, pitch, dist, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.1 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(6, Math.max(0, t))); return { pos: c.pos, dist: 54 * Math.pow(17.5 / 54, u), pitchDeg: lerp(43, 41, u) }; }, { duration: 6, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = glide(Math.min(6, Math.max(0, t)));
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(lerp(-1.6, 1.3, u), lerp(4.2, 5.0, u), lerp(-2.4, 0.5, u)); // focus travels wide cart -> key/lock/man
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0, () => { for (const h of popupHandles) { try { h.reset(1); } catch (e) { /* handle already settled */ } } }); // already risen
H.cue(3.85, () => H.recordFlap({ size: 0.22, up: true, pan: -0.15, distance: 5, key: 'keyturn' }));
H.cue(4.95, () => H.recordFlap({ size: 0.36, up: true, pan: 0.1, distance: 5, key: 'door' }));
H.cue(5.5, () => H.recordFlap({ size: 0.2, up: true, pan: 0.2, distance: 5, key: 'manstep' }));

H.start();
