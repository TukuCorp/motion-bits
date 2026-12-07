// Shot 10 "Cây Đa Lớn Nơi Phong Ấn / The Great Banyan Seal" — film row 9, arrival at the
// sealed banyan after meeting Cuội (row 10 in the table; this shot is the destination).
// Paper spec: BRIEF night at the Great Banyan near Làng Đa: Linh alone, small against giant
// buttress roots, steps toward the root-slab seal face and raises the glowing turtle shell
// (mai rùa: scute dome, three gold coins + banyan glyph) to the gold crack in the slab.
// SUBJECT centre: Linh (3/4 to camera, shell raised in both hands) vs the glowing seal crack
// on the root slab at frame right, the huge trunk + canopy filling the back.
// STOCK warm cardstock. PALETTE (row 9): deep banyan green, root brown, moon gold, shade
// dark, joss white; bronze drum + Dong Son seal rings as Vietnamese identity marks.
// LIGHT night moon key from the side, cool fill, warm gold practicals at shell/crack/lanterns.
// LENS fov 26. CAMERA fly-through past foreground layers: from wide clearing between two
// foreground canopy trees + hanging aerial roots, dollying in (dist 48->15.5, azimuth swing)
// to Linh + the seal slab. GROUND printed forest floor: leaf litter, root shadows, a worn
// earth path bending to the slab, a printed Dong Son seal ring round the trunk base.
// LAYOUT moon disc back-right, giant banyan back-centre (trunk, fins, canopy cropped top),
// seal slab + offerings + bronze drum mid-right, bamboo/banana/fence/village edge at the
// sides, ferns/stones/mushrooms filling the sharp band. MOTION opens already risen
// (autoOpen + t=0 snap, shots after s01): Linh walks in her last steps with leg swing and
// bob, shell glow pulses and flares ~3.3 s, crack halo grows, aerial roots/lanterns/smoke
// sway, fireflies + falling leaves + mist. LIFE fireflies, falling banyan leaves, gold dust
// motes at the crack, low mist. TYPES crossed trunk/canopy cards, root fins, standing seal
// slab, node-group lanterns/bamboo/palms. SOUND sparse paper flaps on shell lift + flare.
// QA stills 0.8/2.5/4.9, clip 5 s 60 fps, measure --profile night vs teardown shot_005.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, moonPiece, drumPiece } from '../../shared/pieces.js';
import { makeModernFigure } from '../s04/local-pieces.js';
import {
  BC, cardMesh, banyanTrunkPiece, rootFinPiece, rootSlabPiece, crackSeamPiece, glowStarPiece,
  aerialRootPiece, branchPiece, leafClusterPiece, bananaLeafPiece, fernPiece, shellPiece,
  jossBundlePiece, lanternPiece, stoneSlabPiece, mushroomPiece, smokeCurlPiece,
} from './local-pieces.js';

const TRUNK = [2.5, -11.5];
const SLAB = [5.6, -5.6];
const LINH_A = [-2.2, 3.4], LINH_B = [0.9, -1.9];
const H = createHarness({
  ground: '#33482a', stock: '#f0e6cc', mood: 'night',
  moods: { night: { key: '#d4e2ff', ki: 2.5, dir: [-0.8, 0.62, 0.55], fill: '#8aa4dc', fi: 1.05, sky: '#4a66bc', skyG: '#2c442e', si: 0.8, leak: '#1d3a2e', wrap: 0.42, glow: 1.35, lamp: 5,
    post: { exposure: 1.14, tint: [0.99, 1.01, 1.02], saturation: 1.05, haze: '#26365e', hazeStart: 34, hazeEnd: 95, hazeAmount: 0.55, vignette: 0.1, vignetteColor: '#0c1a14', shadowTint: '#1d3a2e', shadowLift: 0.05 } } },
  bounds: { x0: -62, x1: 62, z0: -48, z1: 50 },
  view: { pitch: 44, dist: 52, fov: 26, target: [0, 3.4, -3.5] },
  testView: { dist: 17, target: [1.2, 2.6, -1.6] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 32, subject: LINH_B,
});
const { flags } = H;
// already risen (s02/s03 pattern): snap every popup handle to its open pose on the t=0 cue.
const popupHandles = [];
{ const origPopup = H.popup.bind(H); H.popup = (...a) => { const r = origPopup(...a); if (r && typeof r.reset === 'function') popupHandles.push(r); return r; }; }
let seedN = 10100; const ns = () => (seedN += 13);
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
function cardIn(piece, seed, o = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.06, edgeWidth: 0.04, pxPerUnit: o.px || 30, seed, back: o.back || 'mirror', folds: [] });
  if (o.x !== undefined || o.y || o.z) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  if (o.rx || o.ry || o.rz) m.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0);
  m.name = o.name || '';
  if (o.parent) o.parent.add(m);
  return m;
}
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const pulse = (t, c, w) => Math.exp(-Math.pow((t - c) / w, 2));
const lerp = (a, b, u) => a + (b - a) * u;

// ---- printed forest floor: leaf litter, root shadows, earth path, seal ring ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = '#33482a'; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#3f5a34', '#2e4426', '#485f3a'], {});
    // moonlit clearing patch, torn edge, centre of the approach
    const clear = (k) => Array.from({ length: 26 }, (_, i) => { const a = i / 26 * Math.PI * 2, r = k * (1 + 0.2 * Math.sin(a * 3 + 1) + 0.12 * Math.sin(a * 6)); return [0.4 + Math.cos(a) * r, -3.5 + Math.sin(a) * r * 0.8]; });
    torn(clear(11), P2.rgba('#687c4c', 0.5), P2.rgba('#42542f', 0.45));
    torn(clear(6.5), P2.rgba('#7d915c', 0.45), P2.rgba('#4f663c', 0.4));
    // worn earth path bending from the foreground to the seal slab (leading line, two bends)
    const pathPts = [];
    for (let t = 0; t <= 1.001; t += 0.03) {
      const z = 19 - t * 23.5;
      const x = -1.2 + t * 5.6 + Math.sin(t * 6.2) * 1.7;
      pathPts.push([x, z]);
    }
    g.strokeStyle = P2.rgba('#8a7a58', 0.5); g.lineWidth = 2.1 * ppu; g.lineCap = 'round'; g.lineJoin = 'round';
    g.beginPath(); pathPts.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke();
    g.strokeStyle = P2.rgba('#a89470', 0.35); g.lineWidth = 1.1 * ppu;
    g.beginPath(); pathPts.forEach(([x, z], i) => (i ? g.lineTo(X(x + 0.4), Z(z)) : g.moveTo(X(x + 0.4), Z(z)))); g.stroke();
    // root shadow streaks radiating from the trunk base
    for (let i = 0; i < 9; i++) {
      const a = Math.PI * (0.55 + i * 0.16);
      const x1 = TRUNK[0] + Math.sin(a) * 13, z1 = TRUNK[1] + Math.cos(a) * 11;
      g.strokeStyle = P2.rgba('#141f10', 0.4); g.lineWidth = (0.55 - (i % 3) * 0.1) * ppu; g.lineCap = 'round';
      g.beginPath(); g.moveTo(X(TRUNK[0] + Math.sin(a) * 4), Z(TRUNK[1] + Math.cos(a) * 3.4)); g.lineTo(X(x1), Z(z1)); g.stroke();
    }
    // printed Dong Son seal ring on the ground round the trunk base
    g.strokeStyle = P2.rgba(C.bronzePale, 0.4); g.lineWidth = 0.16 * ppu;
    g.beginPath(); g.ellipse(X(TRUNK[0]), Z(TRUNK[1] + 1.5), 7.6 * ppu, 6.4 * ppu, 0, 0, 7); g.stroke();
    g.fillStyle = P2.rgba(C.gold, 0.5);
    g.save(); g.translate(X(TRUNK[0]), Z(TRUNK[1] + 1.5)); g.scale(ppu, ppu);
    const { sunStar } = { sunStar: null };
    g.restore();
    for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 + 0.4; g.beginPath(); g.arc(X(TRUNK[0] + Math.cos(a) * 7.6), Z(TRUNK[1] + 1.5 + Math.sin(a) * 6.4), 0.16 * ppu, 0, 7); g.fill(); }
    void sunStar;
    // dense leaf litter + twigs + gold flecks, densest in the sharp band
    for (let k = 0; k < 2400; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 26;
      const x = 0.4 + Math.cos(a) * r, z = -3 + Math.sin(a) * r * 0.85, kind = rnd();
      if (kind < 0.62) {
        const cols = ['#4c6636', '#5d7d42', '#6b5636', '#7a683e', '#3c552c'];
        g.fillStyle = P2.rgba(cols[Math.floor(rnd() * 5)], 0.55 + rnd() * 0.3);
        g.beginPath(); g.ellipse(X(x), Z(z), (0.16 + rnd() * 0.24) * ppu, (0.08 + rnd() * 0.12) * ppu, rnd() * 3, 0, 7); g.fill();
      } else if (kind < 0.86) {
        g.strokeStyle = P2.rgba('#4a3826', 0.6); g.lineWidth = 0.06 * ppu;
        g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 2.2), Z(z + (rnd() - 0.5) * 2.2)); g.stroke();
      } else { g.fillStyle = P2.rgba(BC.goldPale, 0.65); g.beginPath(); g.arc(X(x), Z(z), 0.07 * ppu, 0, 7); g.fill(); }
    }
    // joss-paper scraps near the offering spot
    for (let k = 0; k < 160; k++) {
      const x = 4.4 + (rnd() - 0.5) * 7, z = -3.4 + (rnd() - 0.5) * 6;
      g.fillStyle = P2.rgba(rnd() < 0.6 ? '#e9e2ca' : BC.goldPale, 0.55);
      g.save(); g.translate(X(x), Z(z)); g.rotate(rnd() * 3); g.fillRect(-0.12 * ppu, -0.07 * ppu, 0.24 * ppu, 0.14 * ppu); g.restore();
    }
    drifts((x, y) => {
      if (rnd() < 0.65) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#5d7d42' : '#8a7a58', 0.6); g.beginPath(); g.ellipse(x, y, 2 + rnd() * 3, 1.2 + rnd() * 1.8, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#f0e6c8', 0.5); g.lineWidth = 1.2; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.stroke(); }
    }, { n: 2600 });
  });
}
printGround();

// ---- shared builders ----
const swayPivots = [];   // {piv, ph, amp, axis}
const lanternPivots = [];
function woodKraft() { return (P) => { P.gradient(C.wood, C.woodDark, 0.5); P.felt(0.6); }; }
function bambooClump(x, z, s, yaw) {
  const g = new H.THREE.Group();
  const stalkPaint = (P) => {
    P.gradient('#6d8a4e', '#4c6636', 0.7); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = '#c9bd8a'; for (let yy = 0.7; yy < 6.4; yy += 1.05) ctx.fillRect(-0.16, yy, 0.32, 0.09); });
  };
  const stalkPts = (hh) => trap(0.42, 0.24, 0, hh);
  [[-0.55, 5.4, 0.1], [0.1, 6.4, -0.04], [0.65, 4.8, -0.14], [-0.2, 5.8, 0.04]].forEach(([ox, hh, lean], i) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 0, i * 0.16 - 0.24); piv.rotation.z = lean; piv.rotation.y = i * 0.5; g.add(piv);
    cardIn([stalkPts(hh), stalkPaint], ns(), { parent: piv, back: 'kraft' });
    const tuft = new H.THREE.Group(); tuft.position.y = hh - 0.4; piv.add(tuft);
    cardIn(leafClusterPiece(2.6, 1.5), ns(), { parent: tuft });
    swayPivots.push({ piv, ph: x + i * 1.7, amp: 0.02, baseRz: lean });
  });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 6.4 * s, { yaw, sway: 0.4, solid: 0.8 * s });
}
function bananaPalm(x, z, s, yaw) {
  const g = new H.THREE.Group();
  const trunkPaint = (P) => {
    P.gradient('#8fa06a', '#6d7f4c', 0.6); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = '#4c5e34'; for (let yy = 0.4; yy < 4.4; yy += 0.62) ctx.fillRect(-0.34, yy, 0.68, 0.12); });
  };
  const trunk = new H.THREE.Group(); trunk.rotation.z = 0.07; g.add(trunk);
  cardIn([trap(0.66, 0.36, 0, 4.6), trunkPaint], ns(), { parent: trunk, back: 'kraft' });
  cardIn([trap(0.66, 0.36, 0, 4.6), trunkPaint], ns(), { ry: Math.PI / 2, parent: trunk, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.set(-0.3, 4.5, 0); trunk.add(crown);
  for (let i = 0; i < 6; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 6 * Math.PI * 2 + 0.4; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.95 - (i % 3) * 0.18; piv.add(tilt);
    cardIn(bananaLeafPiece(3.1, 0.95), ns(), { parent: tilt });
    if (i % 2 === 0) swayPivots.push({ piv: tilt, ph: i * 1.3 + x, amp: 0.03, baseRz: tilt.rotation.z });
  }
  // banana heart + fruit hand
  cardIn([ell(0, 0.3, 0.2, 0.32, 14), (P) => { P.gradient('#9a3a54', '#6d2438', 0.4); P.felt(0.6); }], ns(), { x: 0.3, y: -0.55, parent: crown });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 5.8 * s, { yaw, sway: 0.3, solid: 0.8 * s });
}
function canopyTree(x, z, s, yaw) {
  const g = new H.THREE.Group();
  const trunkPaint = (P) => { P.gradient(BC.bark, BC.barkDark, 0.5); P.felt(0.75); P.draw((ctx) => { ctx.strokeStyle = P2.rgba(BC.barkDark, 0.6); ctx.lineWidth = 0.06; for (const lx of [-0.2, 0, 0.2]) { ctx.beginPath(); ctx.moveTo(lx, 0.2); ctx.lineTo(lx + 0.05, 5.4); ctx.stroke(); } }); };
  cardIn([trap(0.8, 0.4, 0, 5.6), trunkPaint], ns(), { parent: g, back: 'kraft' });
  cardIn([trap(0.8, 0.4, 0, 5.6), trunkPaint], ns(), { ry: Math.PI / 2, parent: g, back: 'kraft' });
  const c1 = new H.THREE.Group(); c1.position.y = 6.4; g.add(c1);
  cardIn(leafClusterPiece(6.4, 3.6), ns(), { parent: c1 });
  cardIn(leafClusterPiece(6.4, 3.6), ns(), { ry: Math.PI / 2, parent: c1 });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 9.4 * s, { yaw, sway: 0.25, solid: 1.0 * s });
}
// foreground canopy tree for the fly-through edges: slim trunk, crown, hanging aerial roots
function fgTree(x, z, s, yaw, lean) {
  const g = new H.THREE.Group();
  const tp = new H.THREE.Group(); tp.rotation.z = lean; g.add(tp);
  cardMesh(H, [trap(0.55, 0.3, 0, 8.6), (P) => { P.gradient(BC.bark, BC.barkDark, 0.5); P.felt(0.75); P.draw((ctx) => { ctx.fillStyle = P2.rgba(BC.moss, 0.8); for (let yy = 0.5; yy < 8; yy += 1.1) ctx.fillRect(-0.28, yy, 0.56, 0.16); }); }], ns(), { parent: tp, back: 'kraft' });
  cardMesh(H, [trap(0.55, 0.3, 0, 8.6), (P) => { P.gradient(BC.bark, BC.barkDark, 0.5); P.felt(0.75); }], ns(), { ry: Math.PI / 2, parent: tp, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.set(lean * -8, 8.6, 0); tp.add(crown);
  cardIn(branchPiece(6.5, 0.8), ns(), { rz: 0.22, parent: crown });
  cardIn(branchPiece(5.5, 0.7), ns(), { rz: 2.9, parent: crown });
  for (const [cx, cy, cw] of [[0, 1.6, 7.4], [-2.6, 0.8, 5.2]]) {
    const cg = new H.THREE.Group(); cg.position.set(cx, cy, 0); crown.add(cg);
    cardIn(leafClusterPiece(cw, cw * 0.55), ns(), { parent: cg });
    cardIn(leafClusterPiece(cw, cw * 0.55), ns(), { ry: Math.PI / 2, parent: cg });
  }
  for (let i = 0; i < 4; i++) {
    const piv = new H.THREE.Group(); piv.position.set(-2.4 + i * 1.6, 0.9, (i % 2 ? 0.5 : -0.4)); piv.rotation.z = (i % 2 ? -1 : 1) * 0.14; crown.add(piv);
    const rl = 3.1 + (i % 3) * 1.1;
    cardMesh(H, aerialRootPiece(rl), ns(), { y: -rl, rx: Math.PI, parent: piv });
    swayPivots.push({ piv, ph: x * 0.7 + i * 1.9, amp: 0.045, baseRz: piv.rotation.z });
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 10.5 * s, { yaw, sway: 0.3, solid: 1.1 * s });
}
// aerial-root curtain: thin strips dropping from a limb, two rooted into the ground as pillars
function aerialCurtain(x, z, s, yaw, drop = 9.5) {
  const g = new H.THREE.Group();
  cardIn(branchPiece(7.5, 0.75), ns(), { x: -3.4, y: drop, rz: 0.05, parent: g });
  cardIn(branchPiece(7.5, 0.75), ns(), { x: -3.4, y: drop, rz: 0.05, ry: Math.PI / 2, z: -0.5, parent: g });
  for (let i = 0; i < 5; i++) {
    const px = -2.8 + i * 1.4, pz = (i % 2 ? 0.55 : -0.45);
    const grounded = (i === 1 || i === 3);
    const len = grounded ? drop - 0.15 : drop * (0.5 + (i % 3) * 0.14);
    const piv = new H.THREE.Group(); piv.position.set(px, drop - 0.25, pz); piv.rotation.z = (i % 2 ? -1 : 1) * 0.09; g.add(piv);
    cardMesh(H, aerialRootPiece(len), ns(), { y: -len, rx: Math.PI, parent: piv });
    swayPivots.push({ piv, ph: x * 0.6 + i * 1.6, amp: 0.03, baseRz: piv.rotation.z });
    if (grounded) { // rooted pillar: flared toe foot gripping the ground
      const foot = new H.THREE.Group(); foot.position.set(px, 0, pz); foot.rotation.y = i * 1.3; g.add(foot);
      cardIn(rootFinPiece(2.0, 0.85), ns(), { parent: foot });
      cardIn(rootFinPiece(2.0, 0.85), ns(), { ry: Math.PI / 2, parent: foot });
    }
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, drop * s, { yaw, sway: 0.2, solid: 0.8 * s });
}
function fernAt(x, z, s, yaw) {
  const g = new H.THREE.Group();
  cardIn(fernPiece(3, 2), ns(), { parent: g });
  cardIn(fernPiece(3, 2), ns(), { ry: Math.PI / 2, parent: g });
  cardIn(fernPiece(2.2, 1.6), ns(), { x: 0.5, y: 0.25, rz: 0.15, parent: g });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 2.2 * s, { yaw, sway: 0.35, solid: 0.7 * s });
}
function hangingLantern(parent, x, y, z, s, ph) {
  const piv = new H.THREE.Group(); piv.position.set(x, y, z); parent.add(piv);
  cardIn([rectPts(0.06, 1.5, -1.5), (P) => { P.gradient('#4a3826', '#33241a', 0.5); }], ns(), { z: 0.06, parent: piv, back: 'kraft' });
  cardIn(lanternPiece(0.62), ns(), { y: -3.05, rx: -0.5, parent: piv });
  piv.scale.setScalar(s);
  lanternPivots.push({ piv, ph });
  return piv;
}
function stakeLantern(x, z, s, yaw) {
  const g = new H.THREE.Group();
  cardIn([rectPts(0.18, 3.4), woodKraft()], ns(), { parent: g, back: 'kraft' });
  cardIn([rectPts(1.7, 0.16, 2.9), woodKraft()], ns(), { x: 0.6, parent: g, back: 'kraft' });
  hangingLantern(g, 1.25, 3.05, 0.1, 0.9, x + z);
  g.scale.setScalar(s);
  H.glowing(g);
  return nodePopup(g, x, z, 3.6 * s, { yaw, sway: 0.15, solid: 0.5 * s });
}

// ---- build ----
let linhFig, shellHalo, crackHalo, wrapGrp;
const smokePivs = [];
if (flags.TEST) {
  H.popup(...leafClusterPiece(7, 4), { x: 0, z: -6, yaw: 0.2, scale: 1.3 });
  H.popup(...banyanTrunkPiece(9, 13), { x: 1, z: -7.5, yaw: 0.1, scale: 1.1 });
  const slabG = new H.THREE.Group();
  cardIn(rootSlabPiece(4.6, 5.8), ns(), { parent: slabG });
  cardIn(crackSeamPiece(3.0, 0.6), ns(), { y: 0.9, z: 0.32, parent: slabG });
  nodePopup(slabG, 4.2, -3.2, 5.8, { yaw: -0.55, solid: 1.2 });
  H.popup(...drumPiece(1.05), { x: -3.4, z: -1.5, yaw: 0.4, scale: 1.3 });
  fernAt(-2.6, 0.8, 1.1, 0.4); fernAt(3.2, 0.6, 1.0, -0.5);
  H.popup(...jossBundlePiece(1.3, 1.7), { x: 2.6, z: -1.2, scale: 1.2 });
  stakeLantern(-3.6, 1.8, 1, 0.3);
} else {
  // backdrop: big moon low behind the back row + far canopy trees + village fence edge (left)
  H.popup(...moonPiece(5.2), { x: 14, z: -27, scale: 1.8, res: 0.7 });
  canopyTree(-15.5, -17, 1.5, 0.3); canopyTree(16, -18, 1.65, -0.4);
  canopyTree(-20, -8, 1.3, 0.8); canopyTree(20.5, -10, 1.35, -0.7);
  canopyTree(-12.5, -22, 1.8, 0.1);
  canopyTree(-7, -25, 1.9, 0.5); canopyTree(3, -27, 2.1, -0.2); canopyTree(11, -24, 1.75, 0.3);
  { // low village fence, far left background
    const g = new H.THREE.Group();
    for (let i = 0; i < 6; i++) cardIn([rectPts(0.24, 2.3), woodKraft()], ns(), { x: -3.4 + i * 1.35, parent: g, back: 'kraft' });
    cardIn([rectPts(8.2, 0.18, 1.25), woodKraft()], ns(), { x: 0.1, parent: g, back: 'kraft' });
    cardIn([rectPts(8.2, 0.18, 1.85), woodKraft()], ns(), { x: 0.1, parent: g, back: 'kraft' });
    nodePopup(g, -14.5, -13.5, 2.6, { yaw: 0.35, solid: 1.2 });
  }
  bambooClump(-11, -9, 1.25, 0.4); bambooClump(12.5, -10, 1.15, -0.5); bambooClump(-12.5, 1.5, 1.4, 1.0);
  bananaPalm(10.8, -6.5, 1.35, -0.6); bananaPalm(-10.5, -13, 1.45, 0.5); bananaPalm(13.5, 1.5, 1.15, -1.0);

  // ==== THE GREAT BANYAN ====
  const banyan = new H.THREE.Group();
  // trunk cross: front + side planes
  cardIn(banyanTrunkPiece(12, 12.5), ns(), { z: 0.7, parent: banyan });
  cardIn(banyanTrunkPiece(12, 12.5), ns(), { ry: Math.PI / 2, z: -0.4, parent: banyan });
  cardIn(banyanTrunkPiece(12, 12.5), ns(), { ry: Math.PI, z: -1.6, parent: banyan });
  // buttress fins radiating on the camera semicircle + sides
  for (const ry of [-0.35, -0.85, -1.35, -1.85, -2.35, -2.8]) {
    const piv = new H.THREE.Group(); piv.rotation.y = ry; banyan.add(piv);
    cardIn(rootFinPiece(6.8, 3.3), ns(), { parent: piv });
  }
  // two great fins: SE fin reaches past the seal slab, SW fin anchors the trunk base wide
  for (const [ry, ln, ht] of [[-0.55, 9.2, 4.3], [-2.62, 8.2, 3.9]]) {
    const piv = new H.THREE.Group(); piv.rotation.y = ry; banyan.add(piv);
    cardIn(rootFinPiece(ln, ht), ns(), { parent: piv });
  }
  // great limbs out of the crown
  for (const [rz, ry, len] of [[0.5, 0.2, 9], [2.55, -0.3, 8], [0.95, 1.2, 7.5], [2.1, -1.1, 7]]) {
    const piv = new H.THREE.Group(); piv.position.set(0, 9.8, 0); piv.rotation.y = ry; banyan.add(piv);
    cardIn(branchPiece(len, 1.15), ns(), { rz, parent: piv });
  }
  // canopy clusters (crossed pairs) low enough to enter the wide frame, top still cropped close
  const canopyPts = [[-5.5, 11.4, 8.6], [0, 12.4, 10], [5.5, 11.2, 8.6], [-2.8, 10.4, 7], [3, 10.6, 7.4], [7.8, 10.2, 6.8]];
  for (const [cx, cy, cw] of canopyPts) {
    const cg = new H.THREE.Group(); cg.position.set(cx, cy, (cx % 3) - 1); banyan.add(cg);
    cardIn(leafClusterPiece(cw, cw * 0.52), ns(), { parent: cg });
    cardIn(leafClusterPiece(cw, cw * 0.52), ns(), { ry: Math.PI / 2, parent: cg });
  }
  // aerial roots hanging from the canopy rim sides (kept off the trunk face centre)
  for (let i = 0; i < 8; i++) {
    const a = Math.PI * (0.62 + i * 0.21);
    const piv = new H.THREE.Group(); piv.position.set(Math.sin(a) * 7.4, 10.8, Math.cos(a) * 3.2 - 0.8); piv.rotation.z = (i % 2 ? -1 : 1) * 0.13; banyan.add(piv);
    const len = 3.4 + (i % 3) * 1.1;
    cardMesh(H, aerialRootPiece(len), ns(), { y: -len, rx: Math.PI, parent: piv });
    swayPivots.push({ piv, ph: i * 1.4, amp: 0.025, baseRz: piv.rotation.z });
  }
  // paper lanterns hanging from the south limbs over the approach
  hangingLantern(banyan, -4.4, 10.2, 3.6, 1.05, 1.2);
  hangingLantern(banyan, 5.6, 9.8, 3.2, 0.95, 3.4);
  banyan.scale.setScalar(1.12);
  nodePopup(banyan, TRUNK[0], TRUNK[1], 15, { yaw: 0.12, solid: 2.6 });

  // ==== SEAL SLAB: standing buttress fin with the glowing crack, offerings at its foot ====
  const slabG = new H.THREE.Group();
  cardIn(rootSlabPiece(4.6, 5.8), ns(), { parent: slabG });
  cardIn(rootSlabPiece(4.6, 5.8), ns(), { ry: Math.PI / 2, z: -0.5, x: -0.4, parent: slabG });
  cardIn(crackSeamPiece(3.0, 0.62), ns(), { y: 0.95, z: 0.34, px: 54, parent: slabG, name: 'seal crack' });
  crackHalo = cardIn(glowStarPiece(1.35), ns(), { y: 2.3, z: 0.18, parent: slabG, name: 'crack halo' });
  // mossy arch root joining slab top back toward the trunk
  const archPiv = new H.THREE.Group(); archPiv.position.set(0.6, 3.4, -0.7); archPiv.rotation.y = 2.5; slabG.add(archPiv);
  cardIn(rootFinPiece(6.2, 2.4), ns(), { rz: -0.35, parent: archPiv });
  // buttress roots widening around the glowing crack: fins gripping out from the slab base
  for (const [ry, ln, ht] of [[-0.75, 5.6, 2.3], [-1.55, 6.0, 2.5], [-2.35, 5.6, 2.3], [0.15, 5.2, 2.1], [-3.05, 4.6, 1.9]]) {
    const piv = new H.THREE.Group(); piv.rotation.y = ry; slabG.add(piv);
    cardIn(rootFinPiece(ln, ht), ns(), { parent: piv });
  }
  nodePopup(slabG, SLAB[0], SLAB[1], 5.8, { yaw: -0.58, solid: 1.3 });
  H.glowing(slabG); H.lamp(SLAB[0] - 0.6, 2.4, SLAB[1] + 1.2, 0.95, 12);
  // offerings: joss bundles + incense sticks + smoke at the slab foot
  for (const [ox, oz, s2, ry] of [[4.1, -3.5, 1.15, 0.3], [3.3, -3.9, 0.9, -0.2], [4.9, -3.1, 0.8, 0.7]]) {
    H.popup(...jossBundlePiece(1.15, 1.5), { x: ox, z: oz, yaw: ry, scale: s2 });
  }
  {
    const inc = new H.THREE.Group(); inc.position.set(4.45, 0, -3.9); H.scene.add(inc);
    cardIn([rectPts(0.55, 0.5), (P) => { P.gradient('#6e3a22', '#46230f', 0.4); P.felt(0.5); }], ns(), { parent: inc, back: 'kraft' });
    for (let i = 0; i < 3; i++) {
      const piv = new H.THREE.Group(); piv.position.set(-0.14 + i * 0.14, 0.45, 0); piv.rotation.z = -0.18 + i * 0.18; inc.add(piv);
      cardIn([rectPts(0.05, 1.35), (P) => { P.gradient(BC.jossRed, '#7e1f16', 0.4); }], ns(), { parent: piv, back: 'kraft' });
      cardIn([ell(0, 0.04, 0.045, 0.045, 10), (P) => { P.fill('#ffb45a'); }], ns(), { y: 1.35, parent: piv });
    }
    for (let i = 0; i < 3; i++) {
      const piv = new H.THREE.Group(); piv.position.set(4.15 + (i - 1) * 0.3, 1.1 + i * 0.32, -3.55 + (i % 2) * 0.15); H.scene.add(piv);
      cardIn(smokeCurlPiece(0.34 + i * 0.07), ns(), { parent: piv });
      smokePivs.push({ piv, ph: i * 2.1, baseY: piv.position.y, baseRy: 0 });
    }
  }
  // bronze drum (Dong Son) ritual object left of the slab
  H.popup(...drumPiece(1.05), { x: 2.2, z: -4.9, yaw: -0.35, scale: 1.45 });
  H.lamp(2.2, 2.4, -4.9, 0.3, 8);
  // lanterns hanging from low banyan limbs over the approach (warm accents in the band)
  stakeLantern(-3.6, 5.6, 1.05, 0.4);
  stakeLantern(6.9, 0.8, 1.0, -0.5);
  stakeLantern(-5.4, -4.6, 0.95, 0.7);

  // foreground fly-through trees at the frame edges (camera passes between them)
  fgTree(-8.2, 3.4, 1.15, 0.5, 0.1);
  fgTree(9.0, 2.4, 1.05, -0.6, -0.09);
  fgTree(-10.5, -4.5, 0.95, 0.9, 0.06);
  // aerial-root curtains: foreground pair the fly-through threads between, trunk-face pillars
  aerialCurtain(-7.6, 3.8, 1.12, 0.55, 9.2);
  aerialCurtain(8.6, 1.8, 1.08, -0.65, 9.6);
  aerialCurtain(-3.9, -7.4, 1.02, 0.25, 10.2);
  aerialCurtain(9.4, -8.0, 0.98, -0.35, 10.2);
  aerialCurtain(0.1, -8.8, 0.92, 0.08, 10.6);

  // mid-ground fill: ferns, stones, mushrooms (sharp band density)
  fernAt(-3.2, -7.2, 1.25, 0.4); fernAt(7.6, -8.2, 1.35, -0.5); fernAt(-4.8, -2.2, 1.1, 0.9);
  fernAt(8.2, -1.6, 1.2, -0.3); fernAt(-6.2, 3.8, 1.3, 1.2); fernAt(7.8, 4.2, 1.15, -0.9);
  fernAt(-1.8, -10.2, 1.0, 0.2); fernAt(10.5, -5.5, 1.3, -1.2);
  fernAt(-2.8, -3.6, 1.25, 0.6); fernAt(-4.4, 2.0, 1.5, -0.4);
  for (const [sx, sz, ss, ry] of [[-1.4, 13.5, 1.5, 0.3], [0.6, 9.2, 1.3, -0.4], [-0.9, 5.2, 1.45, 0.8], [1.6, 1.2, 1.25, 0.1], [3.4, -2.2, 1.1, -0.7], [-4.6, -8.6, 1.5, 0.5], [9.8, -3.4, 1.3, -0.2], [-8.8, -6.8, 1.4, 0.9], [4.8, 0.4, 1.2, 0.5], [-3.4, -4.8, 1.1, -0.3]]) {
    const sg = new H.THREE.Group();
    cardIn(stoneSlabPiece(2.2, 1.05), ns(), { rx: -1.12, y: 0.34, parent: sg }); // stepping stone lying near-flat
    nodePopup(sg, sx, sz, 0.5 * ss, { yaw: ry, solid: 0.8 * ss });
  }
  for (const [mx, mz, ms, ry] of [[-1.6, -8.2, 1.2, 0.3], [-2.3, -7.4, 0.8, -0.4], [7.9, -7.6, 1.05, 0.9], [-4.2, -5.6, 0.9, 0.2]]) {
    H.popup(...mushroomPiece(0.55), { x: mx, z: mz, yaw: ry, scale: ms });
  }
  // (low root toes removed in round 3: they read as pale fallen planks across the clearing)
}

// ==== LINH (canonical s04 figure) with the turtle shell in both hands ====
wrapGrp = new H.THREE.Group(); H.scene.add(wrapGrp);
linhFig = flags.TEST
  ? makeModernFigure(H, { seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock', scaleF: 1.4 })
  : makeModernFigure(H, { seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock', scaleF: 1.5 });
{
  const p = linhFig.userData.parts;
  p.armL.rotation.set(-1.32, 0, 0.18);   // both hands raised forward, holding the shell up
  p.armR.rotation.set(-1.36, 0, -0.18);
  p.headG.rotation.set(-0.28, -0.32, 0); // face up toward the glowing crack, still 3/4 to camera
  // the shell rides on the body between the hands (hand height ~y1.9 z~0.9), face tilted up
  cardMesh(H, shellPiece(0.95), ns(), { x: 0.1, y: 1.82, z: 0.78, rx: -0.18, px: 62, parent: p.body, name: 'turtle shell' });
  shellHalo = cardMesh(H, glowStarPiece(0.98), ns(), { x: 0.1, y: 1.95, z: 0.5, rx: -0.3, px: 48, parent: p.body, name: 'shell halo' });
  H.glowing(p.body);
}
{
  const h = nodePopup(linhFig, 0, 0, 5.2, { yaw: 0.78, solid: 0.9 });
  wrapGrp.add(h.group || linhFig);
  wrapGrp.position.set(flags.TEST ? 0.2 : LINH_A[0], 0, flags.TEST ? -0.8 : LINH_A[1]);
  H.lamp(flags.TEST ? 0.2 : LINH_B[0], 3.2, (flags.TEST ? -0.8 : LINH_B[1]) + 1.2, 0.85, 9);
}
// (lanterns now hang from the banyan's own south limbs, added in the banyan group above)

// ---- life: fireflies, falling banyan leaves, gold dust at the crack, mist ----
if (!flags.TEST) {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 103, wind: [0.5, 0.35] });
  life.flyers({ count: 8, colors: ['#ffd98a', '#d8f0a0'], size: 0.05, glow: 1, anchors: [[0, -1], [4.5, -4], [-4, -6], [1.5, -9]], roam: 2.6, height: [0.7, 2.0], night: 1 });
  life.fallers({ count: 26, cut: 'leaf', colors: ['#5d7d42', '#6d8f52', '#a8944e', '#446636'], size: [0.2, 0.32], fall: [0.6, 1.0], height: [6, 13], night: 1 });
  life.motes({ count: 22, colors: ['#ffd98a', '#ffe9b8'], size: [0.04, 0.09], speed: [0.15, 0.4], height: [0.4, 3.2], rise: 0.35, glow: 1, night: 1 });
  life.mist({ count: 5, size: [7, 10], y: 0.5, alpha: 0.08, drift: 0.16, color: '#9db08a', night: 1.3 });
  life.setNight(1); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
} else {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 103, wind: [0.5, 0.35] });
  life.motes({ count: 16, colors: ['#ffd98a'], size: [0.04, 0.08], glow: 1, night: 1 });
  life.setNight(1); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- film wiring: fly-through dolly between the foreground trees, Linh's last steps ----
const glide = glideSchedule({ duration: 5, fps: 60, holdStart: 0.3, easeIn: 0.85, easeOut: 1.2, holdEnd: 0.4 });
const camAt = (t) => {
  const u = glide(Math.min(5, Math.max(0, t)));
  const tgt = [lerp(0, 1.35, u), lerp(3.4, 2.8, u), lerp(-3.5, -2.7, u)];
  const azim = lerp(-0.4, 0.12, u), dist = lerp(48, 15.5, u), pitch = lerp(44, 38, u);
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.12 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(5, Math.max(0, t))); return { pos: c.pos, dist: lerp(48, 15.5, u), pitchDeg: lerp(44, 38, u) }; }, { duration: 5, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = glide(Math.min(5, Math.max(0, t)));
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(lerp(0, 1.9, u), lerp(3.2, 2.9, u), lerp(-4, -3.3, u)); // focus travels clearing -> Linh/shell + crack
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0, () => { for (const h of popupHandles) { try { h.reset(1); } catch (e) { /* already settled */ } } }); // already risen
H.cue(1.25, () => H.recordFlap({ size: 0.22, up: true, pan: -0.15, distance: 7, key: 'shellLift' }));
H.cue(3.3, () => H.recordFlap({ size: 0.3, up: true, pan: 0.2, distance: 6, key: 'crackFlare' }));

const WALK_DIST = Math.hypot(LINH_B[0] - LINH_A[0], LINH_B[1] - LINH_A[1]);
H.onStep((t) => {
  const u = glide(Math.min(5, Math.max(0, t)));
  const p = linhFig.userData.parts;
  if (!flags.TEST) {
    // Linh walks her last steps toward the slab (pure function of the glide), legs by distance
    const travelled = u * WALK_DIST;
    const phase = travelled / 0.95 * Math.PI;
    const env = Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, u))), 0.7);
    wrapGrp.position.x = lerp(LINH_A[0], LINH_B[0], u);
    wrapGrp.position.z = lerp(LINH_A[1], LINH_B[1], u);
    wrapGrp.position.y = Math.abs(Math.sin(phase)) * 0.09 * env;
    p.legs[0].rotation.x = -0.5 * Math.sin(phase) * env;
    p.legs[1].rotation.x = 0.5 * Math.sin(phase) * env;
    p.armL.rotation.x = -1.32 + Math.sin(t * 1.7) * 0.045 - env * 0.05 * Math.sin(phase);
    p.armR.rotation.x = -1.36 + Math.sin(t * 1.7 + 0.5) * 0.045 + env * 0.05 * Math.sin(phase);
    p.body.rotation.x = 0.05 + env * 0.04 + Math.sin(t * 1.3) * 0.015;
  }
  p.headG.rotation.x = -0.28 + Math.sin(t * 0.9) * 0.045 - pulse(t, 3.3, 0.5) * 0.08;
  p.headG.rotation.y = -0.32 + Math.sin(t * 0.6) * 0.06;
  // shell + crack glows breathe, grow as she closes in, flare when the seal answers (~3.3 s)
  const flare = pulse(t, 3.3, 0.55);
  if (shellHalo) {
    shellHalo.rotation.z = t * 0.35;
    const s3 = (0.55 + 0.28 * u) * (1 + 0.3 * flare + 0.05 * Math.sin(t * 3));
    shellHalo.scale.setScalar(s3);
  }
  if (crackHalo) {
    crackHalo.rotation.z = -t * 0.22;
    crackHalo.scale.setScalar((0.5 + 0.32 * u) * (1 + 0.28 * flare + 0.04 * Math.sin(t * 2.4 + 1)));
  }
  for (const s2 of swayPivots) { s2.piv.rotation.x = Math.sin(t * 0.8 + s2.ph) * s2.amp; s2.piv.rotation.z = (s2.baseRz || 0) + Math.sin(t * 0.63 + s2.ph * 1.3) * s2.amp * 0.7; }
  for (const l2 of lanternPivots) { l2.piv.rotation.x = Math.sin(t * 1.05 + l2.ph) * 0.07; l2.piv.rotation.z = Math.sin(t * 0.85 + l2.ph * 1.4) * 0.055; }
  for (const s3 of smokePivs) { s3.piv.rotation.y = Math.sin(t * 0.7 + s3.ph) * 0.3; s3.piv.position.y = s3.baseY + Math.sin(t * 0.5 + s3.ph) * 0.1; }
});

H.start();
