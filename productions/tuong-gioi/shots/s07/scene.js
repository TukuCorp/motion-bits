// Shot 07 "Mai Rùa Nghe Tiểu Quy / The Shell that Speaks" — Tuong Gioi papercraft film.
// Paper spec: BRIEF (research row 7) edge of the Kim Tien money mine on a full-moon night:
// Linh (do-gio clothes, white tee + jeans + bob) crouches on a vang-ma money pile, presses
// the hollow turtle shell to her ear to hear Tieu Quy, then flips it to her lap and reads
// the engraved map — three gold coins beside the old banyan — and points south-east, where
// a printed coin trail leads to a sapling banyan. PALETTE (row 7): shell brown-grey with
// moss grooves, engraved gold, ivory paper money, distant torch red, night indigo earth.
// LIGHT night moon key, warm torch practicals far north, gold firefly motes.
// LENS fov 26 TOP-DOWN: pitch 71 -> 64 dist 37 -> 13.5 descending onto the shell map,
// then tilt pitch -> 47 dist -> 20 as the target travels south-east along her pointing arm.
// GROUND printed mine-yard earth scattered with paper bills, coin dots, Dong Son medallion,
// and the gold dotted SE route printed into the yard. MOTION opens already risen (autoOpen
// + t=0 handle snap, shots after s01): listen 0-1.9 s, shell flip 1.9-2.9 s, point SE 3.2-5 s.
// LIFE fireflies, gold embers at torches, low night mist, flame flicker, leaf sway.
// TYPES Linh T-cross model (local makeLinh); shell two-face card group on a body pivot
// (ear -> lap); money hills as stepped scallop cards; stacks/sacks/coin pillars cards;
// torches crossed-flame groups; banyan/bamboo/areca crossed cards. SOUND paper flaps on
// the flip and the point. QA stills 1.2/2.5/4.9 + clip 5 s 60 fps, measure --profile night
// vs teardown/frames/shot_007.jpg (the top-down disc frame).
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, moonPiece, drumPiece, sunStar, bird } from '../../shared/pieces.js';
import {
  CL, addCard, makeShell, moneyHillPiece, moneyStackPiece, moneySackPiece,
  coinStackPiece, fencePiece, makeTorch, makeBanyan, makeBambooClump, makeAreca,
  makeMoneyHeap, ingotPiece, makeMineCart, makeTimberStack,
} from './local-pieces.js';
import { makeModernFigure } from '../s04/local-pieces.js'; // canonical teen Linh (shot 4), per review fix

const LINH = [0, 2];
const SE_BANYAN = [8.8, 2.2]; // frame-right destination her arm points to (camera looks north, east = frame right)
const H = createHarness({
  ground: CL.nightEarth, stock: '#e9e1ca', mood: 'night',
  bounds: { x0: -50, x1: 50, z0: -42, z1: 40 },
  view: { pitch: 56, dist: 24, fov: 26, target: [0, 1.8, 1.5] },
  testView: { dist: 15, target: [0.3, 2.4, 2] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 24, subject: LINH,
  lens: { focusBand: 0.55, ramp: 0.65, maxBlur: 10 }, // top-down end over a flat money yard: deep band or the heaps blur to bare
});
const { flags } = H;
// Opens already risen (quality bar 6; s03 pattern): snap every popup handle to its open
// rest pose on the t=0 cue so no card springs up from flat; only the shell animates.
const popupHandles = [];
{ const origPopup = H.popup.bind(H); H.popup = (...a) => { const r = origPopup(...a); if (r && typeof r.reset === 'function') popupHandles.push(r); return r; }; }
let seedN = 7100; const ns = () => (seedN += 13);
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
function keyLerp(u, keys) {
  for (let i = 1; i < keys.length; i++) {
    if (u <= keys[i][0]) { const [u0, v0] = keys[i - 1], [u1, v1] = keys[i]; return lerp(v0, v1, sm((u - u0) / (u1 - u0))); }
  }
  return keys[keys.length - 1][1];
}

// ---- printed mine-yard ground: night earth, bill scatter, coin trail SE ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = CL.nightEarth; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#6f6892', '#5d587e', '#7d76a2', '#4e4c72'], {});
    // packed-earth tonal patches (torn region blotches)
    const blob = (cx, cz, r, col, al) => {
      const pts = Array.from({ length: 24 }, (_, i) => { const a = i / 24 * Math.PI * 2, rr = r * (1 + 0.25 * Math.sin(a * 3 + cx) + 0.12 * Math.sin(a * 7 + cz)); return [cx + Math.cos(a) * rr, cz + Math.sin(a) * rr * 0.8]; });
      torn(pts, P2.rgba(col, al), 'rgba(0,0,0,0)');
    };
    blob(-12, -8, 9, '#55507e', 0.4); blob(11, 6, 8, '#4a4470', 0.38); blob(2, 14, 7, '#3a3f66', 0.42); blob(-4, -16, 10, '#454166', 0.4);
    // dense printed paper-bill scatter: the yard is knee-deep in vang ma
    for (let k = 0; k < 2200; k++) {
      const x = -30 + rnd() * 60, z = -26 + rnd() * 52;
      const nearCentre = Math.hypot(x - LINH[0], z - LINH[1]) < 17;
      g.save(); g.translate(X(x), Z(z)); g.rotate(rnd() * 6.3);
      const cols = ['#e8d98a', '#f2e7b2', '#dcb04e', '#efe6c8', '#d9c98a'];
      g.fillStyle = P2.rgba(cols[Math.floor(rnd() * cols.length)], nearCentre ? 0.5 + rnd() * 0.3 : 0.3 + rnd() * 0.25);
      const bw = (0.9 + rnd() * 0.9) * ppu, bh = bw * 0.42;
      g.fillRect(-bw / 2, -bh / 2, bw, bh);
      g.strokeStyle = P2.rgba('#6e5518', 0.55); g.lineWidth = 0.05 * ppu; g.strokeRect(-bw / 2, -bh / 2, bw, bh);
      if (rnd() < 0.45) { g.fillStyle = P2.rgba('#a83a2e', 0.7); g.fillRect(bw * 0.18, -bh * 0.25, bw * 0.16, bh * 0.5); }
      if (rnd() < 0.4) { g.fillStyle = P2.rgba(CL.goldEng, 0.8); g.beginPath(); g.arc(-bw * 0.22, 0, bh * 0.3, 0, 7); g.fill(); }
      g.restore();
    }
    // copper coin rings (square holes) thick in the hero clearing
    for (let k = 0; k < 900; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 18, x = LINH[0] + Math.cos(a) * r * 1.3, z = LINH[1] + Math.sin(a) * r;
      g.fillStyle = P2.rgba('#b5763a', 0.65); g.beginPath(); g.arc(X(x), Z(z), 0.17 * ppu, 0, 7); g.fill();
      g.fillStyle = P2.rgba('#e8c98a', 0.7); g.beginPath(); g.arc(X(x), Z(z), 0.11 * ppu, 0, 7); g.fill();
      g.fillStyle = P2.rgba('#3a2c14', 0.85); g.fillRect(X(x) - 0.05 * ppu, Z(z) - 0.05 * ppu, 0.1 * ppu, 0.1 * ppu);
    }
    // gold coin dots scattered (old square-holed coins read as ringed dots)
    for (let k = 0; k < 700; k++) {
      const x = -26 + rnd() * 52, z = -22 + rnd() * 46;
      g.fillStyle = P2.rgba(CL.goldEng, 0.5 + rnd() * 0.3);
      g.beginPath(); g.arc(X(x), Z(z), (0.09 + rnd() * 0.08) * ppu, 0, 7); g.fill();
      if (rnd() < 0.5) { g.fillStyle = P2.rgba(CL.nightEarth, 0.8); g.fillRect(X(x) - 0.04 * ppu, Z(z) - 0.04 * ppu, 0.08 * ppu, 0.08 * ppu); }
    }
    // Dong Son medallion printed under Linh's clearing (sun star + bird ring)
    const medallion = (cx, cz, r, alpha) => {
      g.save(); g.globalAlpha = alpha; g.fillStyle = CL.goldEng;
      g.save(); g.translate(X(cx), Z(cz)); g.scale(ppu, ppu); sunStar(g, 0, 0, r, 14); g.restore();
      g.strokeStyle = CL.goldEng; g.lineWidth = r * 0.12 * ppu;
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.3 * ppu, 0, 7); g.stroke();
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.55 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + 0.4; g.fillStyle = CL.goldEng; bird(g, X(cx + Math.cos(a) * r * 1.42), Z(cz + Math.sin(a) * r * 1.42), r * 0.2 * ppu, a + 1.9); }
      g.restore();
    };
    medallion(LINH[0], LINH[1] + 0.4, 1.9, 0.34);
    medallion(-9, -6, 1.2, 0.4); medallion(9.2, 1.2, 1.2, 0.42);
    // the SE route printed into the yard: gold dotted trail curving east to the banyan
    g.fillStyle = CL.goldEng;
    for (let i = 0; i <= 26; i++) {
      const u = i / 26, x = 1.2 + u * 7.4, z = 3.6 - u * 1.1 + Math.sin(u * 6) * 0.7;
      g.beginPath(); g.arc(X(x), Z(z), (0.17 - u * 0.04) * ppu, 0, 7); g.fill();
    }
    // cracks + pebbles dense in the hero clearing so the close band is never bare earth
    for (let k = 0; k < 1000; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 15, x = LINH[0] + Math.cos(a) * r, z = LINH[1] + Math.sin(a) * r;
      if (rnd() < 0.5) { g.strokeStyle = P2.rgba('#262a48', 0.55); g.lineWidth = 0.06 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 1.7), Z(z + (rnd() - 0.5) * 1.7)); g.stroke(); }
      else { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#7d7fa8' : '#55507e', 0.6); g.beginPath(); g.ellipse(X(x), Z(z), (0.08 + rnd() * 0.13) * ppu, (0.06 + rnd() * 0.09) * ppu, rnd() * 3, 0, 7); g.fill(); }
    }
    drifts((x, y) => {
      if (rnd() < 0.55) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#e8d98a' : '#8d8ca3', 0.65); g.beginPath(); g.ellipse(x, y, 2.2 + rnd() * 3, 1.4 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#e9edf4', 0.5); g.lineWidth = 1.3; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.moveTo(x, y - 3); g.lineTo(x, y + 3); g.stroke(); }
    }, { n: 2600 });
  });
}
printGround();

// ---- registries for deterministic animation ----
const flames = [], canopies = [], torchPts = [];
let linhFig = null, shellPivot = null, banyanCanopy = null;
function torchAt(x, z, s = 1) {
  const t = makeTorch(H, { seed: Math.round(100 + x * 3 + z * 7) });
  t.scale.setScalar(s);
  nodePopup(t, x, z, 5.2 * s, { yaw: x * 0.02, solid: 0.5 * s });
  flames.push(t.userData.parts.flame);
  torchPts.push([x, z]);
  H.lamp(x, 3.6 * s, z, 1.1, 13);
  H.glowing(t);
  return t;
}
function bambooAt(x, z, s, yaw) {
  const b = makeBambooClump(H, { seed: Math.round(200 + x * 5 - z * 3) });
  b.scale.setScalar(s);
  return nodePopup(b, x, z, 6.2 * s, { yaw, sway: 0.4, solid: 0.8 * s });
}
function arecaAt(x, z, s, yaw) {
  const a = makeAreca(H, { seed: Math.round(300 + x * 4 + z * 6) });
  a.scale.setScalar(s);
  return nodePopup(a, x, z, 5.4 * s, { yaw, sway: 0.3, solid: 0.7 * s });
}
function stackAt(x, z, s, yaw) { return H.popup(...moneyStackPiece(1.5, 1.15), { x, z, yaw, scale: s }); }
function sackAt(x, z, s, yaw) { return H.popup(...moneySackPiece(1.5, 1.7), { x, z, yaw, scale: s }); }
function coinsAt(x, z, s, yaw) { return H.popup(...coinStackPiece(0.85, 1.2), { x, z, yaw, scale: s }); }
function ingotAt(x, z, s, yaw) { return H.popup(...ingotPiece(0.95), { x, z, yaw, scale: s }); }
let heapSeed = 900;
function heapAt(x, z, s, yaw) {
  const h = makeMoneyHeap(H, { seed: (heapSeed += 7), s });
  h.position.set(x, 0, z); h.rotation.y = yaw;
  H.scene.add(h);
  return h;
}

// ---- build the world (or the ?test cards) ----
if (flags.TEST) {
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.52, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock' });
  nodePopup(linhFig, 0.3, 0, 5, { yaw: 0.22 });
  shellPivot = new H.THREE.Group();
  shellPivot.add(makeShell(H, { seed: 7, r: 1.3 }));
  shellPivot.position.set(0.95, 3.02, 0.42); shellPivot.rotation.set(0.15, 2.55, 0.18);
  linhFig.userData.parts.body.add(shellPivot);
  poseListen(linhFig.userData.parts, 0);
  stackAt(-3.4, 1.6, 1.5, 0.3); sackAt(3.2, 1.2, 1.4, -0.4); coinsAt(2.4, -1.8, 1.3, 0.2);
  H.popup(...moneyHillPiece(13, 5.2), { x: 0, z: -6.5, yaw: 0, scale: 1.2 });
  torchAt(-4.4, -2.6, 0.9); torchAt(4.6, -3.2, 0.9);
  const bn = makeBanyan(H, { seed: 9, s: 1.05 });
  nodePopup(bn, 5.2, -4.6, 6, { yaw: -0.3 }); banyanCanopy = bn.userData.parts.canopy;
  heapAt(-3.2, 2.8, 1.1, 0.5); heapAt(3.4, 3.0, 1.15, -0.6); heapAt(0, -3.4, 1.0, 0.1);
  ingotAt(-2.6, -1.6, 1.4, 0.4); ingotAt(2.8, -1.2, 1.35, -0.5);
} else {
  // moon + money-mountain backdrop (north), fence line, gate drum
  H.popup(...moonPiece(5.2), { x: 3, z: -26, scale: 1.7, res: 0.7 });
  H.popup(...moneyHillPiece(19, 6.4), { x: -8, z: -13, yaw: 0.12, scale: 1.25 });
  H.popup(...moneyHillPiece(15, 5.0), { x: 11, z: -14.5, yaw: -0.1, scale: 1.3 });
  H.popup(...moneyHillPiece(10, 3.4), { x: -16, z: -7, yaw: 0.7, scale: 1.2 });
  H.popup(...fencePiece(13, 2.6), { x: -12.5, z: -8.5, yaw: 0.45, scale: 1.25 });
  H.popup(...fencePiece(11, 2.6), { x: 13.5, z: -9, yaw: -0.4, scale: 1.25 });
  H.popup(...drumPiece(1.2), { x: -9.8, z: -6.4, yaw: 0.4, scale: 1.7 }); // mine-gate bronze drum (ch.7)
  // distant torches: the row's far fire-red points
  torchAt(-11.5, -5.2, 1.1); torchAt(11.8, -6.4, 1.1); torchAt(-6.5, -11.5, 1.0); torchAt(7.5, -12.5, 1.0); torchAt(-15.5, -1, 0.95);
  // money dressing ring packed into the sharp band (bar 2): stacks, sacks, coin pillars
  const ring = [
    [-4.6, 5.6, 1.6, 0.4], [-5.8, 3.4, 1.35, -0.3], [4.8, 5.2, 1.55, -0.5], [6.0, 3.0, 1.3, 0.35],
    [-3.6, -3.4, 1.5, 0.2], [3.9, -3.8, 1.45, -0.25], [-7.2, -1.6, 1.25, 0.6], [7.4, -1.8, 1.3, -0.55],
    [-8.4, 6.4, 1.7, 0.9], [8.6, 6.8, 1.65, -0.85],
  ];
  ring.forEach(([x, z, s, yaw], i) => { (i % 3 === 2 ? sackAt(x, z, s, yaw) : stackAt(x, z, s, yaw)); });
  coinsAt(-3.1, 6.8, 1.5, 0.2); coinsAt(3.4, 7.2, 1.45, -0.2); coinsAt(-6.6, -4.6, 1.3, 0.5); coinsAt(6.9, -5.0, 1.35, -0.4);
  // SE trail markers: coin pillars stepping east toward the banyan
  coinsAt(3.8, 4.4, 1.25, 0.3); coinsAt(6.2, 3.4, 1.35, -0.3); coinsAt(8.2, 2.8, 1.45, 0.2);
  stackAt(5.2, 5.4, 1.2, 0.5); sackAt(7.6, 4.6, 1.25, -0.6);
  // outer dressing: more stacks/sacks to the frame edges
  for (const [x, z, s, yaw] of [[-11, 1.5, 1.6, 0.7], [11.5, 1.2, 1.55, -0.7], [-9.5, 10.5, 1.8, 1.0], [13, 14, 1.7, -0.9], [-13, -3.5, 1.5, 0.4], [14, -4, 1.5, -0.4]]) stackAt(x, z, s, yaw);
  for (const [x, z, s, yaw] of [[-10.2, -3.2, 1.4, 0.5], [10.4, -3.6, 1.45, -0.5], [-7.8, 8.8, 1.5, 0.8]]) sackAt(x, z, s, yaw);
  // foreground corner piles (blurred crop at the bottom edge sells the miniature)
  stackAt(-6.2, 12.5, 2.3, 0.8); stackAt(7.0, 13.2, 2.2, -0.8); sackAt(-8.6, 11.2, 2.0, 0.6);
  // low money mound Linh crouches before, as a stepped bill slope behind her
  H.popup(...moneyHillPiece(11, 2.2), { x: -1, z: -2.6, yaw: 0.06, scale: 1.15 });
  // flat money heaps ring her seat (read from the top-down end framing; low, never occluding the shell)
  heapAt(-3.4, 4.6, 1.15, 0.4); heapAt(3.5, 4.8, 1.2, -0.5); heapAt(-2.6, 0.2, 1.05, 1.1); heapAt(2.8, 0.4, 1.1, -1.0);
  heapAt(-4.2, 7.6, 1.35, 0.9); heapAt(4.4, 8.0, 1.4, -0.8); heapAt(0.2, 8.6, 1.25, 0.2);
  heapAt(-6.5, 2.5, 1.5, 0.3); heapAt(6.8, 1.8, 1.5, -0.4); heapAt(-5.5, -4.5, 1.45, 1.0); heapAt(5.8, -4.2, 1.4, -0.9);
  heapAt(-8.5, 8.5, 1.7, 0.6); heapAt(8.8, 9.5, 1.65, -0.7); heapAt(-9.5, -1.5, 1.6, 0.2); heapAt(9.8, -2.5, 1.6, -0.3);
  heapAt(-3.5, -6.5, 1.5, 0.8); heapAt(3.8, -6.8, 1.5, -0.6); heapAt(0.5, -8.5, 1.35, 0.1);
  // tight inner ring so the top-down end close-up's sharp band sits on money, not bare yard
  heapAt(-2.3, 5.4, 0.95, 0.7); heapAt(2.4, 5.6, 1.0, -0.6); heapAt(-2.1, 1.5, 0.9, 1.2); heapAt(2.3, 1.7, 0.95, -1.1); heapAt(0.1, 6.4, 1.05, 0.15);
  heapAt(-12, 5, 1.9, 0.4); heapAt(12.5, 6, 1.9, -0.5); heapAt(-11, -7.5, 1.8, 0.9); heapAt(12, -8, 1.8, -0.8);
  // gold ingots clustered by the stacks and along the trail
  ingotAt(-4.2, 6.8, 1.5, 0.4); ingotAt(4.5, 6.6, 1.45, -0.4); ingotAt(6.4, 4.6, 1.35, 0.7); ingotAt(-6.2, -3.4, 1.4, -0.5); ingotAt(7.2, -3.8, 1.4, 0.3);
  // mine cart loaded with bundles/ingots on rails (east), timber stacks (west + north-east)
  const cart = makeMineCart(H, { seed: 5 });
  nodePopup(cart, 8.2, 7.2, 4.6, { yaw: -0.62, solid: 1.6 });
  const tim1 = makeTimberStack(H, { seed: 3 });
  nodePopup(tim1, -7.6, -2.2, 3.4, { yaw: 0.55, solid: 1.2 });
  const tim2 = makeTimberStack(H, { seed: 8 });
  tim2.scale.setScalar(1.25);
  nodePopup(tim2, 11.5, -4.8, 4.2, { yaw: -0.8, solid: 1.4 });
  // planting: bamboo + areca (Vietnamese mine-edge grove, no pines)
  bambooAt(-10.5, -4.5, 1.5, 0.4); bambooAt(12.5, -3.5, 1.45, -0.5); bambooAt(-9, 6.5, 1.65, 0.9); bambooAt(13.5, 6.5, 1.5, -0.9);
  arecaAt(-12, -10.5, 1.6, 0.5); arecaAt(12.5, -11, 1.55, -0.5); arecaAt(-13, 3.5, 1.45, 0.8); arecaAt(15, 4.5, 1.4, -0.7);
  // the destination banyan at the SE end of the trail (small in world, grown by the camera tilt)
  const bn = makeBanyan(H, { seed: 17, s: 1.5 });
  nodePopup(bn, SE_BANYAN[0], SE_BANYAN[1], 8.5, { yaw: -0.35, solid: 1.4 });
  banyanCanopy = bn.userData.parts.canopy;
  // ==== Linh + shell (hero) ====
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.52, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock' });
  nodePopup(linhFig, LINH[0], LINH[1], 5.4, { yaw: 0.18, solid: 0.9 });
  shellPivot = new H.THREE.Group();
  shellPivot.add(makeShell(H, { seed: 7, r: 1.3 }));
  linhFig.userData.parts.body.add(shellPivot);
}

// ---- pose helpers (listen at ear -> flip -> hold map up to the top-down lens) ----
function poseListen(p, t) {
  p.armR.rotation.set(-0.35 + Math.sin(t * 1.6) * 0.03, 0, -2.35); // right hand up holding shell to ear
  p.armL.rotation.set(-0.85, 0, 0.85); // left hand cupping under the shell
  p.headG.rotation.set(-0.5, 0.12, -0.16); // face tipped up to the top-down lens, ear cocked to shell
}
function applyPoses(t) {
  if (!linhFig || !shellPivot) return;
  const p = linhFig.userData.parts;
  const flip = sm((t - 2.6) / 1.0);        // 2.6-3.6 s: ear -> lap flip (ear beat holds through the mid still at 2.5)
  const ryFlip = sm((t - 2.6) / 0.55);     // stage 1: swing the shell round (inner -> map toward her)
  const rxTilt = sm((t - 3.05) / 0.7);     // stage 2: lay it flat, map up to the top-down lens
  const hold = sm((t - 3.3) / 0.7);        // settled on the map: finger traces the dotted route
  const listenBob = Math.sin(t * 2.0) * 0.03 * (1 - flip);
  // shell: at right ear (inner spiral angled to camera) -> lowered to lap, laid flat map-up
  const sx = lerp(0.95, 0.12, flip), sy = lerp(3.02, 1.48, flip) - Math.sin(flip * Math.PI) * 0.22 + listenBob,
    sz = lerp(0.42, 0.95, flip);
  shellPivot.position.set(sx, sy, sz);
  shellPivot.rotation.set(
    lerp(0.12, -1.38, rxTilt) + Math.sin(t * 1.3) * 0.015 * (1 - flip),
    lerp(2.55, 0.14, ryFlip),
    lerp(0.18, 0.04, flip));
  // arms: ear hold -> both hands under the shell edges -> right hand tracing the map route
  const aRx = lerp(-1.12, -0.92, hold);
  const aRz = lerp(lerp(-2.35, -1.15, flip), -1.32, hold);
  const aLx = -1.12, aLz = lerp(0.85, 1.18, flip);
  p.armR.rotation.set(aRx + Math.sin(t * 2.1) * 0.02 + hold * Math.sin(t * 1.4) * 0.06, 0, aRz);
  p.armL.rotation.set(aLx + Math.sin(t * 2.1 + 0.5) * 0.02, 0, aLz);
  // head: listening up at the ear -> bent over the map (face still catches the steep lens)
  p.headG.rotation.set(
    lerp(-0.5, -0.16, flip) + Math.sin(t * 1.7) * 0.015,
    lerp(0.12, -0.04, flip),
    lerp(-0.16, 0.03, flip));
  // seated on the money bundle at the pile's edge: butt down, jeans legs forward over the
  // bundle (readable from the steep lens, unlike a standing figure seen from above)
  p.body.position.y = -0.62;
  for (const hip of p.legs) hip.rotation.x = -1.22;
  p.body.rotation.x = -0.14 + flip * 0.16 + Math.sin(t * 1.8) * 0.012; // reclined back, leaning in over the map as it flips
  p.body.rotation.y = 0;
  // legs: a settled crouch stance (slight knee bend via body pitch only; cards stay planted)
  flames.forEach((f, i) => { f.rotation.z = Math.sin(t * 7 + i * 1.7) * 0.07; f.rotation.x = Math.sin(t * 5.3 + i) * 0.05; });
  if (banyanCanopy) banyanCanopy.rotation.z = Math.sin(t * 0.7) * 0.02;
}
if (flags.TEST) poseListen(linhFig.userData.parts, 0);

// ---- life: fireflies, gold embers at the torches, low night mist ----
{
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 77, wind: [0.7, 0.4] });
  life.motes({ count: 40, colors: ['#ffd98a', '#ffb45a', '#e8c98a'], size: [0.045, 0.11], speed: [0.25, 0.6], height: [0.3, 2.4], rise: 0.5, glow: 1, night: 1 });
  const anchors = torchPts.length ? torchPts.slice(0, 4) : [[0, 0]];
  life.flyers({ count: 9, colors: ['#ffd98a'], size: 0.08, glow: 1, anchors: [[LINH[0], LINH[1]], [6, 4], [-6, -4]], roam: 3.0, height: [0.8, 2.0], night: 1 });
  life.flyers({ count: 8, colors: ['#f0e8d4'], size: 0.15, anchors, roam: 2.0, height: [2.8, 4.2], night: 0.9 });
  life.mist({ count: 6, size: [7, 11], y: 0.45, alpha: 0.07, drift: 0.18, color: '#8a94b8', night: 1.3 });
  life.setNight(1);
  life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- film wiring: steep establishing -> descend -> END top-down close over the shell map ----
const glide = glideSchedule({ duration: 5, fps: 60, holdStart: 0.3, easeIn: 1.0, easeOut: 1.1, holdEnd: 0.3 });
const camAt = (t) => {
  const u = glide(Math.min(5, Math.max(0, t)));
  const tgt = [
    keyLerp(u, [[0, 0], [0.5, 0.25], [1, 0.2]]),
    keyLerp(u, [[0, 2.2], [0.5, 2.1], [1, 1.55]]),
    keyLerp(u, [[0, 1.4], [0.5, 2.2], [1, 3.5]]),
  ];
  const azim = keyLerp(u, [[0, 0.14], [0.5, 0.03], [1, -0.05]]);
  const pitch = keyLerp(u, [[0, 56], [0.55, 55], [1, 70]]);
  const dist = keyLerp(u, [[0, 20], [0.55, 14], [1, 9.0]]);
  return { tgt, azim, pitch, dist, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.1 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(5, Math.max(0, t))); return { pos: c.pos, dist: c.dist, pitchDeg: c.pitch }; }, { duration: 5, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = glide(Math.min(5, Math.max(0, t)));
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(
    keyLerp(u, [[0, 0], [0.5, 0.3], [1, 0.45]]),
    keyLerp(u, [[0, 2.8], [0.5, 2.5], [1, 1.45]]),
    keyLerp(u, [[0, 0.8], [0.5, 2.3], [1, 3.55]]));
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0, () => { for (const h of popupHandles) { try { h.reset(1); } catch (e) { /* handle already settled */ } } }); // already risen
H.cue(3.0, () => H.recordFlap({ size: 0.28, up: true, pan: -0.15, distance: 5, key: 'shellflip' }));
H.cue(3.9, () => H.recordFlap({ size: 0.14, up: true, pan: 0.1, distance: 5, key: 'maphold' }));
H.onStep((t) => applyPoses(t));

H.start();
