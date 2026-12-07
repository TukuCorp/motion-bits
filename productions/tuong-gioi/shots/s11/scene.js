// Shot 11 "Kéo Ra Lộ Biển Hiệu Tưởng Giới / Pull-Back to the Tưởng Giới Sign" — film row 11 (final shot).
// Paper spec: BRIEF (research.md row 11) toàn cảnh Làng Đa và Cây Đa Lớn từ trên cao; Linh nhỏ bé ở gốc đa,
// cổng làng; camera kéo lên xa, cổng làng bằng giấy hiện biển hiệu "TƯỞNG GIỚI", Linh vẫn ở trong thế giới
// chưa trở về. 5 s, 1920x1080 60 fps, no narration/captions. Palette row: xanh đa (banyan green), vàng trăng
// (moon gold/silver), nâu làng (village browns), trắng biển hiệu (sign white), đỏ chỉ một điểm đèn cúng
// (one red offering lantern at the banyan shrine — the only red in the shot).
// SUBJECT: starts close on Linh (middle third, printed worried face, both hands raising the glowing mai rùa
// at the banyan roots), pull-back rises and retreats over the village — thatched/tiled houses, well, pond,
// fences, big moon — and ends high and wide with the paper village gate in the foreground carrying the
// "TƯỞNG GIỚI" sign board, fully legible and held still for the last 1.5 s (glide holdEnd).
// STOCK cardstock. LIGHT night moon key from the side, cool fill, warm practicals: house windows, gate drum
// lamp, the one red shrine lantern, Linh's shell glow. LENS fov 26, pitch 40 -> 50 (rising to a high vista).
// GROUND printed village earth: winding stone path gate -> well -> banyan roots, grass patches, vegetable
// plots, a lotus pond, Đông Sơn sun-star medallions printed at the gate plaza and the well, dense pebble /
// grass / fallen-leaf detail so the sharp band is never bare. LAYOUT: Great Banyan back-left (crossed trunk,
// arching roots, scalloped canopy, hanging aerial roots), Linh among its roots front-right of the trunk,
// houses in a loose ring, well mid-village, gate south foreground, moon disc back-right at the start.
// MOTION opens already risen (autoOpen, t=0 snap; shots after s01): one slow pull-back/up on the fixed clock
// (dist 17 -> 57, pitch 40 -> 50, target travelling Linh -> village/gate, focus travelling with it,
// checkContinuity), holdEnd 1.5 s on the sign. Idle: canopy + aerial-root sway, lantern + bucket sway,
// sign board micro-sway, Linh breathing with the shell held up, incense curls at the shrine.
// LIFE fireflies (glow flyers at pond/banyan/shrine), gold dust motes, falling banyan leaves, low mist.
// TYPES: houses = boxFold gable folds; banyan = crossed trunk cards + root arches + canopy cluster cards;
// gate = prism posts + sloped tile roof cards + hanging sign board; well = prism ring + frame; figures =
// s04 makeModernFigure T-cross model. SOUND sparse paper flaps (shell lift, sign reveal).
// QA stills t=0.8/2.5/4.9 (+ test/key), clip 5 s 60 fps with --audio --verify-frames 4,
// measure --profile night vs teardown/frames/shot_011.jpg.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import * as P3 from 'papercraft/lib/paperkit-3d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, ell, trap, rectPts, moonPiece, drumPiece, jarPiece, bird } from '../../shared/pieces.js';
import { makeModernFigure, lanternPiece, smokeCurlPiece } from '../s04/local-pieces.js';
import {
  VC, cardMesh, gateSignPiece, makeHouse, makeBanyan, makeBamboo, makePalm, makeWell,
  makeFence, makeHaystack, makeShrub, basketPiece, woodpilePiece, shellPiece, offeringSlabPiece,
} from './local-pieces.js';

const TRUNK = [-12, -15];
const LINH = [-7.2, -9.8];
const GATE = [0, 8];
const H = createHarness({
  ground: '#5d4c34', stock: '#f0e6cc', mood: 'night',
  moods: { night: { key: '#d4e2ff', ki: 2.9, dir: [-0.8, 0.62, 0.55], fill: '#8aa4dc', fi: 1.35, sky: '#4a66bc', skyG: '#3a5230', si: 0.95, leak: '#1d3a2e', wrap: 0.45, glow: 1.4, lamp: 6,
    post: { exposure: 1.38, tint: [1.0, 1.02, 1.03], saturation: 1.08, haze: '#26365e', hazeStart: 40, hazeEnd: 110, hazeAmount: 0.45, vignette: 0.08, vignetteColor: '#12241c', shadowTint: '#1d3a2e', shadowLift: 0.08 } } },
  bounds: { x0: -40, x1: 40, z0: -36, z1: 30 },
  view: { pitch: 44, dist: 52, fov: 26, target: [0, 2.2, -2] },
  testView: { dist: 15, target: [0, 2.6, -1.2] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 28, subject: LINH,
});
const { flags } = H;
// already risen (s02/s10 pattern): snap every popup handle to its open pose on the t=0 cue.
const popupHandles = [];
{ const origPopup = H.popup.bind(H); H.popup = (...a) => { const r = origPopup(...a); if (r && typeof r.reset === 'function') popupHandles.push(r); return r; }; }
let seedN = 31100; const ns = () => (seedN += 13);
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
function cardIn(piece, seed, o = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.06, edgeWidth: 0.04, pxPerUnit: 64, seed, back: o.back || 'mirror', folds: [] });
  if (o.x !== undefined || o.y || o.z) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  if (o.rx || o.ry || o.rz) m.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0);
  m.name = o.name || '';
  if (o.parent) o.parent.add(m);
  return m;
}
const lerp = (a, b, u) => a + (b - a) * u;
const lerp3 = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };

// ---- printed village ground: earth, grass, winding path, pond, plots, Đông Sơn medallions ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = '#5d4c34'; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#6a563c', '#4c4030', '#77683f'], {});
    // grass patches (torn paper regions, several value steps)
    const patch = (cx, cz, r, col) => {
      const pts = Array.from({ length: 26 }, (_, i) => { const a = i / 26 * Math.PI * 2, rr = r * (1 + 0.22 * Math.sin(a * 3 + cx) + 0.13 * Math.sin(a * 7)); return [cx + Math.cos(a) * rr, cz + Math.sin(a) * rr * 0.8]; });
      torn(pts, P2.rgba(col, 0.5), P2.rgba('#2c3d20', 0.45));
    };
    patch(-16, -8, 10, '#46582e'); patch(15, -15, 11, '#4c6034'); patch(-4, 14, 9, '#42542c');
    patch(18, 4, 8, '#46582e'); patch(-18, 6, 8, '#3c5029'); patch(4, -16, 9, '#46582e');
    // dark shade pool under the banyan crown
    patch(TRUNK[0] + 2, TRUNK[1] + 3, 10.5, '#33402a');
    // vegetable plots: dark soil rectangles with crop rows (west + east)
    const plot = (cx, cz, w, d) => {
      g.fillStyle = P2.rgba('#55432c', 0.8); g.fillRect(X(cx - w / 2), Z(cz - d / 2), w * ppu, d * ppu);
      for (let i = 0; i < 6; i++) {
        const zz = cz - d / 2 + d * (i + 0.5) / 6;
        g.strokeStyle = P2.rgba('#4c6636', 0.7); g.lineWidth = 0.1 * ppu; g.lineCap = 'round';
        g.beginPath(); g.moveTo(X(cx - w / 2 + 0.4), Z(zz)); g.lineTo(X(cx + w / 2 - 0.4), Z(zz + 0.3)); g.stroke();
        g.fillStyle = P2.rgba('#5d7d46', 0.65);
        for (let x = cx - w / 2 + 0.8; x < cx + w / 2 - 0.5; x += 1.1) { g.beginPath(); g.ellipse(X(x), Z(zz), 0.22 * ppu, 0.13 * ppu, 0.4, 0, 7); g.fill(); }
      }
    };
    plot(-16.5, 3.5, 8.5, 5.5); plot(17.5, -6, 8, 5);
    // lotus pond, south-east: dark teal ellipse, pads, moon glints
    const pond = (cx, cz, rx, rz, col) => { g.fillStyle = col; g.beginPath(); g.ellipse(X(cx), Z(cz), rx * ppu, rz * ppu, 0, 0, 7); g.fill(); };
    pond(13.5, 7, 6.8, 4.4, '#1d3a40'); pond(13.5, 7, 6.1, 3.8, '#264a50'); pond(12.6, 6.4, 3.4, 2, 'rgba(70,110,110,0.5)');
    for (let i = 0; i < 14; i++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()), px = 13.5 + Math.cos(a) * r * 5.6, pz = 7 + Math.sin(a) * r * 3.4;
      g.fillStyle = P2.rgba('#3f6b3a', 0.9); g.beginPath(); g.ellipse(X(px), Z(pz), (0.5 + rnd() * 0.5) * ppu, (0.32 + rnd() * 0.3) * ppu, rnd() * 3, 0, 7); g.fill();
      g.strokeStyle = P2.rgba('#2c4f2a', 0.8); g.lineWidth = 0.06 * ppu; g.beginPath(); g.moveTo(X(px), Z(pz)); g.lineTo(X(px + 0.4), Z(pz + 0.3)); g.stroke();
    }
    g.strokeStyle = P2.rgba('#cfe0e2', 0.5); g.lineWidth = 0.07 * ppu;
    for (let i = 0; i < 12; i++) { const px = 11 + rnd() * 5, pz = 5.2 + rnd() * 2.6; g.beginPath(); g.moveTo(X(px), Z(pz)); g.lineTo(X(px + 0.8 + rnd()), Z(pz)); g.stroke(); }
    // winding stone path: gate -> well -> banyan roots (leading line, two bends)
    const pathPts = [[0, 17], [0, GATE[1] + 1], [0.8, 6], [2.6, 1], [3.2, -2.6], [1, -5.5], [-2, -7.6], [-5, -9], [-6.8, -10.2]];
    const drawPath = (wMul, col, alpha) => {
      g.strokeStyle = P2.rgba(col, alpha); g.lineWidth = wMul * ppu; g.lineCap = 'round'; g.lineJoin = 'round';
      g.beginPath(); pathPts.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke();
    };
    drawPath(3.1, '#8a7550', 0.55); drawPath(1.9, '#a8946c', 0.5); drawPath(0.9, '#c2b088', 0.35);
    // stepping stones along the path
    for (let i = 0; i < 30; i++) {
      const t = i / 29, seg = Math.min(pathPts.length - 2, Math.floor(t * (pathPts.length - 1))), ft = t * (pathPts.length - 1) - seg;
      const x = lerp(pathPts[seg][0], pathPts[seg + 1][0], ft) + (rnd() - 0.5) * 1.4, z = lerp(pathPts[seg][1], pathPts[seg + 1][1], ft) + (rnd() - 0.5) * 1.2;
      g.fillStyle = P2.rgba(rnd() < 0.5 ? '#8d8578' : '#776f62', 0.55);
      g.beginPath(); g.ellipse(X(x), Z(z), (0.38 + rnd() * 0.28) * ppu, (0.27 + rnd() * 0.2) * ppu, rnd() * 3, 0, 7); g.fill();
    }
    // Đông Sơn ground medallions: sun star + bird ring at the gate plaza and the well
    const groundStar = (cx, cz, r, col, alpha) => {
      g.save(); g.globalAlpha = alpha; g.fillStyle = col;
      g.beginPath();
      for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, rr = (i % 2 ? r * 0.42 : r) * ppu; const x = X(cx) + Math.cos(a) * rr, y = Z(cz) + Math.sin(a) * rr * 0.8; i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.closePath(); g.fill();
      g.strokeStyle = col; g.lineWidth = r * 0.13 * ppu;
      g.beginPath(); g.ellipse(X(cx), Z(cz), r * 1.38 * ppu, r * 1.1 * ppu, 0, 0, 7); g.stroke();
      g.beginPath(); g.ellipse(X(cx), Z(cz), r * 1.66 * ppu, r * 1.32 * ppu, 0, 0, 7); g.stroke();
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + 0.5; g.save(); g.translate(X(cx) + Math.cos(a) * r * 1.52 * ppu, Z(cz) + Math.sin(a) * r * 1.52 * 0.8 * ppu); g.rotate(a + 1.9); g.scale(ppu, ppu * 0.8); bird(g, 0, 0, r * 0.2, 0); g.restore(); }
      g.restore();
    };
    groundStar(0, 5.0, 2.1, C.bronzePale, 0.55);
    groundStar(3.2, -3.5, 1.15, C.bronze, 0.5);
    // fallen banyan leaves under the crown (gold flecks in the shade)
    for (let k = 0; k < 900; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()) * 10, x = TRUNK[0] + 1.5 + Math.cos(a) * r, z = TRUNK[1] + 2.5 + Math.sin(a) * r * 0.85;
      g.fillStyle = P2.rgba(rnd() < 0.3 ? '#8a7440' : (rnd() < 0.5 ? '#4c6636' : '#66522f'), 0.4 + rnd() * 0.25);
      g.beginPath(); g.ellipse(X(x), Z(z), (0.09 + rnd() * 0.13) * ppu, (0.06 + rnd() * 0.09) * ppu, rnd() * 3, 0, 7); g.fill();
    }
    // dense village detail: grass tufts, pebbles, twigs (sharp band is never bare)
    for (let k = 0; k < 2800; k++) {
      const a = rnd() * Math.PI * 2, r = Math.sqrt(rnd()), x = Math.cos(a) * r * 30, z = -3 + Math.sin(a) * r * 20, kind = rnd();
      if (kind < 0.5) { // grass tuft strokes
        g.strokeStyle = P2.rgba(rnd() < 0.5 ? '#4c6636' : '#33491f', 0.45); g.lineWidth = 0.05 * ppu; g.lineCap = 'round';
        for (let b = 0; b < 3; b++) { g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 0.5), Z(z - 0.25 - rnd() * 0.3)); g.stroke(); }
      } else if (kind < 0.8) {
        g.fillStyle = P2.rgba(rnd() < 0.5 ? '#8d8578' : '#5d5342', 0.6);
        g.beginPath(); g.ellipse(X(x), Z(z), (0.08 + rnd() * 0.15) * ppu, (0.06 + rnd() * 0.1) * ppu, rnd() * 3, 0, 7); g.fill();
      } else {
        g.strokeStyle = P2.rgba('#3a2e1e', 0.55); g.lineWidth = 0.05 * ppu;
        g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 1.6), Z(z + (rnd() - 0.5) * 1.6)); g.stroke();
      }
    }
    drifts((x, y) => {
      if (rnd() < 0.8) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#a49c8c' : '#6a6050', 0.65); g.beginPath(); g.ellipse(x, y, 2.2 + rnd() * 3, 1.5 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#dfe8ee', 0.32); g.lineWidth = 1.1; g.beginPath(); g.moveTo(x - 2.2, y); g.lineTo(x + 2.2, y); g.moveTo(x, y - 2.2); g.lineTo(x, y + 2.2); g.stroke(); }
    }, { n: 4200 });
  });
}
printGround();

// ---- shared small builders ----
const swayPivs = []; // {piv, ph, baseRz}
let banyanGroup = null, wellBucket = null, signPivot = null, warmFlames = [];
function shrineLantern(x, y, z, s) {
  // the one red accent: a paper lantern standing on the offering slab at the banyan roots
  const grp = new H.THREE.Group(); grp.position.set(x, y, z); H.scene.add(grp);
  cardIn(lanternPiece(0.55 * s), ns(), { y: 0.15 * s, parent: grp });
  cardIn(lanternPiece(0.55 * s), ns(), { y: 0.15 * s, z: -0.28, ry: -Math.PI / 2, parent: grp });
  cardIn([rectPts(0.16, 0.5, -0.55), (P) => { P.gradient(VC.woodDark, '#3a2814', 0.5); }], ns(), { parent: grp, back: 'kraft' });
  swayPivs.push({ piv: grp, ph: 1.1, baseRz: 0.02 });
  H.lamp(x, y + 0.6 * s, z + 0.5, 0.85, 9);
  H.glowing(grp);
  return grp;
}
function gateGroup() {
  const g = new H.THREE.Group();
  const postPaint = (P) => {
    (function (PP) { PP.gradient(VC.wood, VC.woodDark, 0.45); PP.felt(0.65); })(P);
    P.draw((c) => {
      c.fillStyle = '#3a2814'; c.fillRect(-0.5, 0.2, 1.0, 0.14); c.fillRect(-0.5, 5.9, 1.0, 0.14);
      c.fillStyle = VC.bronzePale; for (const yy of [1.4, 3.6]) for (const xx of [-0.28, 0.28]) { c.beginPath(); c.arc(xx, yy, 0.09, 0, 7); c.fill(); }
      c.strokeStyle = 'rgba(46,30,16,0.55)'; c.lineWidth = 0.05;
      c.beginPath(); c.moveTo(-0.2, 0.3); c.lineTo(-0.2, 6.1); c.moveTo(0.2, 0.3); c.lineTo(0.2, 6.1); c.stroke();
    });
  };
  for (const sx of [-1, 1]) {
    const post = P3.prismFold(P2.shape.ngon(4, 0.62), {
      h: 6.3, roof: 'none', center: true, paper: H.paper, seed: 40 + sx,
      thickness: 0.06, edgeWidth: 0.04, paints: { wall: postPaint }, print: H.cardOpts(GATE[0] + sx * 5.3, GATE[1]),
    });
    post.position.x = sx * 5.3; g.add(post);
    // stone foot blocks
    cardIn([trap(1.5, 1.15, 0, 0.55), (P) => { P.gradient(C.stone, C.stoneDark, 0.4); P.marks('brick', { color: P2.shade(C.stone, -0.4), alpha: 0.5, size: 0.09 }); }], ns(), { x: sx * 5.3, parent: g, back: 'kraft' });
  }
  // top beam the sign hangs from
  cardMesh(H, [rectPts(11.8, 0.5, 5.85), (P) => { P.gradient(VC.woodDark, '#3a2814', 0.4); P.felt(0.6); P.draw((c) => { c.fillStyle = VC.bronzePale; for (let x = -5.4; x <= 5.4; x += 1.35) { c.beginPath(); c.arc(x, 6.1, 0.09, 0, 7); c.fill(); } }); }], ns(), { parent: g, back: 'kraft' });
  // tiled gate roof: two sloped cards with upturned eave ends + ridge beam
  const tilePaint = (P) => {
    (function (PP) { PP.gradient(VC.tile, VC.tileDark, 0.5); PP.felt(0.6); })(P);
    P.marks('scallop', { color: P2.shade(VC.tile, 0.3), alpha: 0.55, size: 0.12 });
    P.draw((c) => {
      c.strokeStyle = 'rgba(46,32,22,0.65)'; c.lineWidth = 0.08;
      for (let x = -7.2; x < 7.2; x += 0.85) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x + 0.2, 3.4); c.stroke(); }
    });
  };
  const slopePts = [[-7.9, 0], [-6.9, 0.35], [6.9, 0.35], [7.9, 0], [7.4, 2.7], [6.6, 2.95], [-6.6, 2.95], [-7.4, 2.7]];
  for (const sd of [1, -1]) {
    const piv = new H.THREE.Group(); piv.position.set(0, 8.0, 0); piv.rotation.x = sd * 0.72; g.add(piv);
    const m = cardIn([slopePts, tilePaint], ns(), { parent: piv, back: 'kraft' });
    m.position.set(0, -2.85, sd * 0.06);
  }
  cardMesh(H, [rectPts(14.2, 0.42, 7.8), (P) => { P.gradient(VC.woodDark, '#3a2814', 0.4); P.draw((c) => { c.fillStyle = VC.tile; c.fillRect(-7.1, 8.03, 14.2, 0.12); }); }], ns(), { parent: g, back: 'kraft' });
  // the sign board hangs at the FRONT EAVE (south of the roof edge, face tilted up to the high camera):
  // from the pull-back's elevated vista the roof no longer occludes it — this is the shot's final read.
  // Reviewer fix: board enlarged (14 x 3.3, ~40% of frame width in the held end framing) and tilted
  // 0.62 rad toward the lens (camera elevation 44 deg => within ~8 deg of flat to the lens).
  cardMesh(H, [rectPts(15.6, 0.34, 6.15), (P) => { P.gradient(VC.woodDark, '#3a2814', 0.4); P.felt(0.6); }], ns(), { z: 2.35, parent: g, back: 'kraft' });
  signPivot = new H.THREE.Group(); signPivot.position.set(0, 6.5, 2.55); signPivot.rotation.x = -0.62; g.add(signPivot); // negative: top toward camera, face up at the 44 deg lens (a positive tilt turns the face down/north under the roof — caught in the reviewer-fix capture)
  cardMesh(H, gateSignPiece(14, 3.3), ns(), { y: -3.1, parent: signPivot, name: 'Tuong Gioi sign' });
  for (const sx of [-1, 1]) {
    cardMesh(H, [rectPts(0.16, 0.55, 0), (P) => { P.fill(VC.inkBrown); }], ns(), { x: sx * 5.2, z: -0.05, parent: signPivot });
    cardMesh(H, [rectPts(0.12, 0.7, 5.95), (P) => { P.fill(VC.inkBrown); }], ns(), { x: sx * 5.2, z: 2.2, ry: 0.5, parent: g });
  }
  return g;
}

// ---- build the world (or the ?test cards) ----
let linhFig = null, shellHalo = null;
const smokePivs = [];
if (flags.TEST) {
  const signGrp = new H.THREE.Group(); signGrp.position.set(-1.2, 0.4, -3.2); H.scene.add(signGrp);
  cardMesh(H, gateSignPiece(11, 2.6), ns(), { y: 1.0, parent: signGrp, name: 'test sign' });
  for (const sx of [-1, 1]) cardMesh(H, [rectPts(0.5, 3.4), (P) => { P.gradient(VC.wood, VC.woodDark, 0.5); P.felt(0.6); }], ns(), { x: sx * 4.2, parent: signGrp, back: 'kraft' });
  linhFig = makeModernFigure(H, { seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'worried', scaleF: 1.4 });
  { const p = linhFig.userData.parts; p.armL.rotation.set(-1.3, 0, 0.22); p.armR.rotation.set(-1.34, 0, -0.22); p.headG.rotation.set(-0.22, -0.18, 0); }
  nodePopup(linhFig, 1.8, -0.6, 5.2, { yaw: 0.25, solid: 0.9 });
  nodePopup(makeHouse(H, { seed: 77, w: 6.4, thatch: true, x: 4.5, z: -6 }), 4.5, -6, 5.5, { yaw: -0.15, solid: 1.6 });
  H.popup(...drumPiece(1.1), { x: -3.4, z: 0.6, yaw: 0.3, scale: 1.4 });
  const bg = makeBanyan(H, 7); bg.scale.setScalar(0.55);
  nodePopup(bg, -4.6, -4.4, 8.5, { yaw: 0.4, solid: 2.2 });
} else {
  // moon disc back-right (leaves frame as the camera rises — the vista takes over)
  H.popup(...moonPiece(5.6), { x: -1, z: -33, scale: 1.35, res: 0.7 });
  // the Great Banyan + Linh at its roots
  banyanGroup = makeBanyan(H, 7);
  nodePopup(banyanGroup, TRUNK[0], TRUNK[1], 15.5, { yaw: 0.4, solid: 3.0 });
  for (const sp of (banyanGroup.userData.swayPivs || [])) swayPivs.push(sp);
  linhFig = makeModernFigure(H, { seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'worried', scaleF: 1.45 });
  {
    const p = linhFig.userData.parts;
    p.armL.rotation.set(-1.3, 0, 0.22); p.armR.rotation.set(-1.34, 0, -0.22); // both hands raise the shell
    p.headG.rotation.set(-0.22, -0.18, 0); // face up toward the rising camera, still 3/4 readable
    const shell = cardMesh(H, shellPiece(0.72), ns(), { x: 0.06, y: 1.92, z: 0.8, rx: -0.55, parent: p.body, name: 'turtle shell' });
    H.glowing(shell);
    shellHalo = shell;
  }
  nodePopup(linhFig, LINH[0], LINH[1], 5.4, { yaw: 0.3, solid: 0.9 });
  H.lamp(LINH[0] + 0.8, 3.4, LINH[1] + 1.6, 0.8, 9);
  // root shrine: offering slab + the ONE red lantern standing on it + small incense curls
  H.popup(...offeringSlabPiece(1.7, 0.95), { x: -8.7, z: -11.9, yaw: 0.35, scale: 1.5 });
  shrineLantern(-8.7, 1.5, -11.9, 1.0);
  // (incense curls removed in fix round 3: pale opaque curl cards read as floating hooks from this high start camera)
  // village houses (thatch + tile, rammed-earth walls)
  const houseAt = (x, z, yaw, thatch, w, seed) => nodePopup(makeHouse(H, { seed, w, thatch, x, z }), x, z, 5.6, { yaw, solid: 1.8 });
  houseAt(6.5, -17.5, -0.06, true, 7.0, 101);
  houseAt(15.5, -11, -0.4, false, 6.4, 102);
  houseAt(-1, -20, 0.04, false, 6.8, 103);
  houseAt(-15.5, -5, 0.45, true, 6.2, 104);
  houseAt(13, 2.5, -0.85, true, 6.0, 105);
  houseAt(-7.5, -18, 0.28, true, 5.4, 106);
  houseAt(3.2, -12.5, 0.12, false, 4.6, 107);
  // the village gate with the TƯỞNG GIỚI sign (south foreground; revealed by the pull-back)
  nodePopup(gateGroup(), GATE[0], GATE[1], 8.4, { yaw: 0, solid: 2.2 });
  H.lamp(GATE[0] - 6.3, 2.6, GATE[1] - 2.2, 0.55, 9); // warm light by the gate drum (amber, not red)
  H.popup(...drumPiece(1.25), { x: -6.4, z: 5.8, yaw: 0.35, scale: 1.55 });
  // the well mid-village
  const well = makeWell(H, 9);
  nodePopup(well, 3.2, -3.5, 3.4, { yaw: 0.5, solid: 1.1 });
  wellBucket = well.userData.bucketPiv;
  // fences along yards and the path
  const fenceAt = (x, z, yaw, len, seed) => nodePopup(makeFence(H, seed, len), x, z, 1.5, { yaw, solid: 0.4 });
  fenceAt(-4.6, 5.5, -0.25, 6, 201); fenceAt(6.8, 6.5, 0.35, 5.5, 202);
  fenceAt(-13, -0.5, 0.95, 6.5, 203); fenceAt(9.5, -6.5, -0.65, 6, 204);
  fenceAt(-16, 8.5, 0.25, 6, 205); fenceAt(2.5, 13.5, 1.35, 7, 206);
  // haystacks, woodpiles, baskets, jars (village dressing in the sharp band)
  nodePopup(makeHaystack(H, 21), -10.5, 3.5, 3.1, { yaw: 0.3, solid: 0.9 });
  nodePopup(makeHaystack(H, 22), 10.5, -7.5, 3.1, { yaw: -0.5, solid: 0.9 });
  H.popup(...woodpilePiece(2.2, 1.15), { x: 9.8, z: -15.5, yaw: -0.3, scale: 1.3 });
  H.popup(...woodpilePiece(2.2, 1.15), { x: -12.5, z: -2.2, yaw: 0.5, scale: 1.25 });
  for (const [x, z, s] of [[4.6, -5.6, 1.2], [2.2, -1.8, 1.05], [8.6, -16.2, 1.3], [-5.8, 9.5, 1.15], [-13.5, -3.2, 1.2]]) H.popup(...basketPiece(1.15, 0.95), { x, z, yaw: x * 0.4, scale: s });
  for (const [x, z, s] of [[5.2, -2.4, 1.5], [6.1, -1.7, 1.1], [9.2, -14.2, 1.6], [-3.4, 11.8, 1.4], [-11.8, -6.8, 1.3], [16.8, 0.8, 1.35]]) H.popup(...jarPiece(1.35, 1.8), { x, z, yaw: x * 0.35, scale: s });
  // bamboo + palms + shrubs fill (Vietnamese planting)
  const bambooAt = (x, z, s, yaw, seed) => { const b = makeBamboo(H, seed); b.scale.setScalar(s); nodePopup(b, x, z, 6.2 * s, { yaw, sway: 0.4, solid: 0.8 * s }); };
  bambooAt(-18, -12, 1.25, 0.4, 301); bambooAt(18, -17, 1.35, -0.5, 302); bambooAt(-17.5, 9.5, 1.4, 0.9, 303); bambooAt(17.5, 12, 1.3, -0.8, 304); bambooAt(9, -20, 1.2, 0.2, 305);
  const palmAt = (x, z, s, yaw, seed) => { const p = makePalm(H, seed); p.scale.setScalar(s); nodePopup(p, x, z, 5.4 * s, { yaw, sway: 0.3, solid: 0.7 * s }); };
  palmAt(-19, -3, 1.15, 0.8, 401); palmAt(19, -2, 1.05, -0.7, 402); palmAt(8, -20.5, 1.25, 0.3, 403); palmAt(-3.2, -15, 0.95, 0.5, 404); palmAt(16.5, 10.5, 1.2, -0.6, 405);
  const shrubAt = (x, z, s, yaw, seed) => { const sh = makeShrub(H, seed, 1.1); sh.scale.setScalar(s); nodePopup(sh, x, z, 1.6 * s, { yaw, solid: 0.6 * s }); };
  for (const [x, z, s, seed] of [[-5.5, -13.5, 1.3, 501], [6.2, -6, 1.1, 502], [-9, 7.5, 1.25, 503], [11, 12, 1.2, 504], [-14.5, -10, 1.15, 505], [4.8, 12.5, 1.1, 506], [14.5, -8, 1.3, 507], [-2.5, -16, 1.05, 508], [-1.5, 4.5, 1.35, 509], [6.8, 3.2, 1.2, 510], [-6.5, -2.5, 1.15, 511]]) shrubAt(x, z, s, x * 0.3, seed);
  bambooAt(-6.5, 13.5, 1.15, 0.6, 306);
  palmAt(-9.5, 12.5, 1.1, 0.9, 406);
  // hay cart parked on the village green (mid-ground density in the sharp band)
  {
    const cart = new H.THREE.Group();
    const bedPaint = (P) => { P.gradient('#8a6a42', '#66502f', 0.4); P.felt(0.65); P.draw((c) => { c.fillStyle = '#4c3418'; for (let x = -1.5; x <= 1.5; x += 0.5) c.fillRect(x, 0.75, 0.16, 1.0); }); };
    cardIn([rectPts(3.4, 1.75, 0.75), bedPaint], ns(), { parent: cart, back: 'kraft' });
    const wheelPaint = (P) => {
      P.gradient('#77683f', '#554a2c', 0.4); P.felt(0.6);
      P.draw((c) => {
        c.strokeStyle = '#3a2c14'; c.lineWidth = 0.11;
        for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; c.beginPath(); c.moveTo(0, 0.95); c.lineTo(Math.cos(a) * 0.82, 0.95 + Math.sin(a) * 0.82); c.stroke(); }
        c.fillStyle = '#4c3418'; c.beginPath(); c.arc(0, 0.95, 0.2, 0, 7); c.fill();
      });
    };
    cardIn([ell(0, 0.95, 0.92, 0.92, 24), wheelPaint], ns(), { x: -1.15, parent: cart, back: 'kraft' });
    cardIn([ell(0, 0.95, 0.92, 0.92, 24), wheelPaint], ns(), { x: 1.15, z: -0.3, parent: cart, back: 'kraft' });
    const hay = makeHaystack(H, 23); hay.scale.setScalar(0.85); hay.position.y = 1.55; cart.add(hay);
    nodePopup(cart, -4.6, 0.8, 3.4, { yaw: 0.85, solid: 1.2 });
  }
  // stepping slabs + stones near the well and shrine
  for (const [x, z, s, ry] of [[1.8, -5.2, 1.4, 0.3], [4.4, -1.6, 1.25, -0.4], [-6.2, -11, 1.5, 0.6], [0.4, 8.8, 1.3, 0.1]]) {
    const sg = new H.THREE.Group();
    cardIn([trap(2.0, 1.7, 0, 0.5), (P) => { P.gradient('#8d8578', '#6a655c', 0.4); P.marks('dot', { color: '#55504a', alpha: 0.5, size: 0.05, density: 0.5 }); }], ns(), { rx: -1.25, y: 0.3, parent: sg });
    nodePopup(sg, x, z, 0.55 * s, { yaw: ry, solid: 0.7 * s });
  }
}

// ---- life: fireflies, falling banyan leaves, gold dust, low mist ----
if (!flags.TEST) {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 311, wind: [0.5, 0.35] });
  life.flyers({ count: 12, colors: ['#ffd98a', '#d8f0a0'], size: 0.09, glow: 1, anchors: [[13.5, 7], [-8, -10], [3, -3], [0, 8]], roam: 2.8, height: [0.7, 2.2], night: 1 });
  life.fallers({ count: 24, cut: 'leaf', colors: ['#5d7d42', '#6d8f52', '#a8944e', '#446636'], size: [0.2, 0.32], fall: [0.6, 1.0], height: [7, 13], night: 1 });
  life.motes({ count: 26, colors: ['#ffd98a', '#ffe9b8'], size: [0.04, 0.09], speed: [0.15, 0.4], height: [0.4, 3.4], rise: 0.35, glow: 1, night: 1 });
  life.mist({ count: 6, size: [7, 11], y: 0.5, alpha: 0.08, drift: 0.16, color: '#9db08a', night: 1.3 });
  life.setNight(1); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
} else {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 311, wind: [0.5, 0.35] });
  life.motes({ count: 16, colors: ['#ffd98a'], size: [0.04, 0.08], glow: 1, night: 1 });
  life.setNight(1); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- film wiring: pull-back and rise, hold on the sign for the last 1.5 s ----
const glide = glideSchedule({ duration: 5, fps: 60, holdStart: 0.3, easeIn: 1.15, easeOut: 1.35, holdEnd: 1.5 });
const camAt = (t) => {
  const u = glide(Math.min(5, Math.max(0, t)));
  const tgt = lerp3([-7.1, 2.9, -9.7], [-0.5, 2.2, -1.0], u); // Linh at the roots -> whole village + gate sign
  const azim = lerp(-0.2, -0.09, u), dist = lerp(13.5, 58, u), pitch = lerp(39, 44, u);
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.06 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(5, Math.max(0, t))); return { pos: c.pos, dist: lerp(13.5, 58, u), pitchDeg: lerp(39, 44, u) }; }, { duration: 5, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = glide(Math.min(5, Math.max(0, t)));
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(...lerp3([LINH[0], 3.6, LINH[1]], [0, 5.0, GATE[1] + 2.6], u)); // roots -> the gate SIGN itself (sharp for the held final 1.5 s)
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0, () => { for (const h of popupHandles) { try { h.reset(1); } catch (e) { /* already settled */ } } }); // already risen
H.cue(1.1, () => H.recordFlap({ size: 0.2, up: true, pan: -0.15, distance: 7, key: 'shellBreathe' }));
H.cue(2.9, () => H.recordFlap({ size: 0.28, up: true, pan: 0.15, distance: 6, key: 'signReveal' }));

// deterministic beats on the fixed clock
H.onStep((t) => {
  const u = glide(Math.min(5, Math.max(0, t)));
  if (linhFig) {
    const p = linhFig.userData.parts;
    p.armL.rotation.x = -1.3 + Math.sin(t * 1.5) * 0.045;
    p.armR.rotation.x = -1.34 + Math.sin(t * 1.5 + 0.5) * 0.045;
    p.body.rotation.x = 0.04 + Math.sin(t * 1.25) * 0.018;
    p.headG.rotation.x = -0.22 + Math.sin(t * 0.9) * 0.04;
    p.headG.rotation.y = -0.18 + Math.sin(t * 0.55) * 0.05;
  }
  if (shellHalo) {
    const s3 = 1 + 0.06 * Math.sin(t * 2.6) + 0.1 * Math.exp(-Math.pow((t - 1.1) / 0.5, 2));
    shellHalo.scale.setScalar(s3);
  }
  for (const sp of swayPivs) {
    sp.piv.rotation.z = sp.baseRz + Math.sin(t * 0.8 + sp.ph) * 0.035;
  }
  if (wellBucket) wellBucket.rotation.x = Math.sin(t * 1.1 + 0.7) * 0.09;
  if (signPivot) signPivot.rotation.z = Math.sin(t * 0.7 + 1.9) * 0.014; // micro-sway; text stays readable in the hold
  for (const sp of smokePivs) {
    sp.piv.position.y = sp.baseY + Math.sin(t * 1.2 + sp.ph) * 0.12;
    sp.piv.rotation.y = Math.sin(t * 0.7 + sp.ph) * 0.3;
  }
  void sm; void warmFlames;
});

H.start();
