// Shot 04 "Mâm Lễ Rơi Xuống Hồ / The Fallen Offering by the Lake" — Tưởng Giới papercraft.
// Paper spec: BRIEF modern Hanoi home interior at dusk on the giỗ day, open-front dollhouse room
// (altar cabinet back-left, kitchen right) giving way through a wide back door to a yard path and
// a lotus lake. Linh drops the golden offering tray in the foreground, recoils back through the
// door and falls into the lake. SUBJECT centre: Linh (white tee, jeans, bob) — tray foreground,
// parents far by the altar. PALETTE row: incense red, offering gold, porcelain white, lake teal,
// night-dark shore; dusk mood (warm lamps inside, blue evening over the lake).
// LENS fov 26, pitch 46->38, one fly-through glide past foreground layers (lanterns, tray table,
// door pillars) to the lakeshore. GROUND printed terrazzo tiles inside, dirt yard, teal lake with
// lotus print. MOTION autoOpen (shot opens already risen); tray tips ~1.4 s, shards scatter,
// Linh recoils 2-5 s and splashes ~5.2 s; only the rice spill pops up and the splash rings grow.
// LIFE fireflies over the lake, moths at the lanterns, incense smoke curls, lake mist.
// TYPES modern figures are T-cross card models (local-pieces); altar/table/door are printed
// cards; tray/lotus/splash rings lie flat; palms crossed fronds. SOUND paper flaps on the crash
// and the splash. QA stills t=0.8/3.0/5.8 + clip timeline 6 s 60 fps, measure --profile dusk.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';
import { C, rectPts, trap, moonPiece, jarPiece, flamePiece, sunStar, bird } from '../../shared/pieces.js';
import { LC, cardMesh, makeModernFigure, altarCabinetPiece, offeringTablePiece, trayPiece, bowlPiece, fruitPiece, shardPiece, ricePilePiece, incensePiece, smokeCurlPiece, lanternPiece, lotusLeafPiece, lotusFlowerPiece, reedPiece, palmPiece, frondPiece, dropPiece, splashRingPiece, stoolPiece, photoFramePiece } from './local-pieces.js';

const LINH0 = [0.8, 7.0];           // Linh start (x,z), behind the offering table
const LAKE_PT = [-0.5, -11.2];      // splash point
const H = createHarness({
  ground: '#3d4a42', stock: '#efe6d2', mood: 'dusk',
  moods: { dusk: { key: '#ffc890', ki: 3.1, dir: [-0.866, 0.45, 0.5], fill: '#7a86b8', fi: 1.25, sky: '#b8b4d8', skyG: '#5a5a78', si: 0.9, leak: '#5a6a9a', glow: 1.0, lamp: 6, post: { exposure: 1.04, tint: [1.01, 0.99, 1.0], saturation: 1.06, haze: '#8a94b8', hazeStart: 30, hazeEnd: 90, hazeAmount: 0.22, vignette: 0.1, vignetteColor: '#1a1430', shadowTint: '#2a3a5e' } } },
  bounds: { x0: -46, x1: 46, z0: -46, z1: 28 },
  view: { pitch: 44, dist: 40, fov: 26, target: [0, 2, 2] },
  testView: { dist: 19, target: [0.4, 2.6, 8.2] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 24, subject: LINH0,
});
const { flags } = H;
let seedN = 400; const ns = () => (seedN += 13);
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
function keyLerp(u, keys) { // keys [[u,v],...]
  for (let i = 1; i < keys.length; i++) {
    if (u <= keys[i][0]) { const [u0, v0] = keys[i - 1], [u1, v1] = keys[i]; return lerp(v0, v1, sm((u - u0) / (u1 - u0))); }
  }
  return keys[keys.length - 1][1];
}

// ---- printed ground: terrazzo room, yard path, lotus lake ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = '#356f74'; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#3f838a', '#2b6468', '#4d979c'], {});
    // printed lotus pads scattered over the lake (flat print detail in the end frame's band)
    for (let k = 0; k < 46; k++) {
      const x = -38 + rnd() * 76, z = -40 + rnd() * 28, r = (0.9 + rnd() * 1.6) * ppu;
      g.fillStyle = P2.rgba(rnd() < 0.5 ? '#4c6d38' : '#5d7d42', 0.75);
      g.beginPath(); g.ellipse(X(x), Z(z), r, r * 0.72, rnd() * 3, 0.4, 5.6); g.lineTo(X(x), Z(z)); g.closePath(); g.fill();
      g.strokeStyle = P2.rgba('#33491f', 0.55); g.lineWidth = 0.05 * ppu;
      for (let v = 0; v < 5; v++) { const a = rnd() * 6; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x) + Math.cos(a) * r * 0.8, Z(z) + Math.sin(a) * r * 0.6); g.stroke(); }
    }
    // lake ripple arcs + moon glints (north half)
    for (let k = 0; k < 1100; k++) {
      const x = -44 + rnd() * 88, z = -44 + rnd() * 33;
      g.strokeStyle = P2.rgba(rnd() < 0.5 ? '#9fd0d8' : '#e2f2f0', 0.28 + rnd() * 0.3);
      g.lineWidth = (0.07 + rnd() * 0.09) * ppu;
      g.beginPath(); g.arc(X(x), Z(z), (0.5 + rnd() * 1.7) * ppu, rnd() * 3, rnd() * 3 + 1.8); g.stroke();
    }
    for (let k = 0; k < 320; k++) { // moon glint dashes toward the far shore centre-right
      const x = 6 + (rnd() - 0.5) * (4 + rnd() * 12), z = -12 - rnd() * 26;
      g.strokeStyle = P2.rgba('#f2f6fa', 0.5 + rnd() * 0.35); g.lineWidth = 0.09 * ppu;
      g.beginPath(); g.moveTo(X(x - 1.1), Z(z)); g.lineTo(X(x + 1.1), Z(z)); g.stroke();
    }
    // yard dirt band with a wavy south edge into the lake
    const yardPts = [];
    for (let x = -46; x <= 46; x += 4) yardPts.push([x, -9.2 + Math.sin(x * 0.35) * 0.9]);
    for (let x = 46; x >= -46; x -= 4) yardPts.push([x, -2.4 + Math.sin(x * 0.3 + 2) * 0.5]);
    torn(yardPts, P2.rgba('#5c6148', 0.95), P2.rgba('#8a9070', 0.5));
    // pale sand shore strip along the waterline
    const shorePts = [];
    for (let x = -46; x <= 46; x += 4) shorePts.push([x, -10.6 + Math.sin(x * 0.35) * 0.9]);
    for (let x = 46; x >= -46; x -= 4) shorePts.push([x, -8.6 + Math.sin(x * 0.35) * 0.9]);
    torn(shorePts, P2.rgba('#a89a7c', 0.8), P2.rgba('#cbb98f', 0.45));
    washes(['#6e7254', '#565e40'], {});
    // house terrazzo tile floor (the room), jittered cells + dense speckle
    const cell = 2.3;
    for (let gz = -2.4; gz < 19; gz += cell) for (let gx = -18; gx < 18; gx += cell) {
      const jx = (rnd() - 0.5) * 0.18, jz = (rnd() - 0.5) * 0.18;
      g.fillStyle = P2.rgba(rnd() < 0.5 ? LC.tileA : LC.tileB, 0.5 + rnd() * 0.3);
      g.beginPath();
      const cs = [[gx + jx, gz + jz], [gx + cell - 0.15 + jx, gz + jz], [gx + cell - 0.15 + jx, gz + cell - 0.15 + jz], [gx + jx, gz + cell - 0.15 + jz]];
      cs.forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z))));
      g.closePath(); g.fill();
    }
    for (let k = 0; k < 2600; k++) {
      const x = -18 + rnd() * 36, z = -2 + rnd() * 21;
      g.fillStyle = P2.rgba(rnd() < 0.5 ? '#8a9480' : '#d8dcc8', 0.5);
      g.beginPath(); g.ellipse(X(x), Z(z), (0.05 + rnd() * 0.1) * ppu, (0.04 + rnd() * 0.07) * ppu, rnd() * 3, 0, 7); g.fill();
    }
    // woven chiếu mat under the offering table: bordered rectangle with a sun-star centre print
    g.fillStyle = P2.rgba('#b39a68', 0.95); g.fillRect(X(-5.5), Z(8.2), 11 * ppu, 7.4 * ppu);
    g.strokeStyle = P2.rgba('#8a4a2c', 0.9); g.lineWidth = 0.22 * ppu; g.strokeRect(X(-5.2), Z(8.5), 10.4 * ppu, 6.8 * ppu);
    g.lineWidth = 0.07 * ppu;
    for (let mx = -5.3; mx < 5.4; mx += 0.55) { g.strokeStyle = P2.rgba('#8a6f42', 0.5); g.beginPath(); g.moveTo(X(mx), Z(8.3)); g.lineTo(X(mx), Z(15.5)); g.stroke(); }
    for (let mz = 8.4; mz < 15.5; mz += 0.55) { g.beginPath(); g.moveTo(X(-5.4), Z(mz)); g.lineTo(X(5.4), Z(mz)); g.stroke(); }
    g.fillStyle = P2.rgba('#7e1f16', 0.75);
    for (const [mx, mz] of [[-4.6, 9.1], [4.6, 9.1], [-4.6, 14.7], [4.6, 14.7]]) { g.save(); g.translate(X(mx), Z(mz)); g.rotate(0.6); g.fillRect(-0.35 * ppu, -0.16 * ppu, 0.7 * ppu, 0.32 * ppu); g.restore(); }
    // diamond motif rows woven into the mat (print detail in the start frame's sharp band)
    for (let mx = -4.4; mx <= 4.5; mx += 1.1) for (const mz of [9.8, 14.0]) {
      g.save(); g.translate(X(mx), Z(mz)); g.rotate(Math.PI / 4);
      g.fillStyle = P2.rgba('#8a4a2c', 0.65); g.fillRect(-0.3 * ppu, -0.3 * ppu, 0.6 * ppu, 0.6 * ppu);
      g.fillStyle = P2.rgba('#e8d9ae', 0.8); g.fillRect(-0.13 * ppu, -0.13 * ppu, 0.26 * ppu, 0.26 * ppu);
      g.restore();
    }
    // stepping-stone path: door -> shore -> water's edge
    for (let k = 0; k < 7; k++) {
      const z = -3 - k * 1.05, x = -0.5 + Math.sin(k * 1.3) * 0.8;
      g.fillStyle = P2.rgba('#b5ad97', 0.9);
      g.beginPath(); g.ellipse(X(x), Z(z), 0.95 * ppu, 0.62 * ppu, 0.2, 0, 7); g.fill();
      g.strokeStyle = P2.rgba('#7d7663', 0.8); g.lineWidth = 0.07 * ppu; g.stroke();
    }
    // grass tufts + pebbles in the yard, dense detail along Linh's retreat path
    for (let k = 0; k < 700; k++) {
      const x = -20 + rnd() * 40, z = -9 + rnd() * 6.5;
      if (rnd() < 0.55) { g.strokeStyle = P2.rgba('#3e5228', 0.6); g.lineWidth = 0.06 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 0.5), Z(z - 0.5 - rnd() * 0.4)); g.stroke(); }
      else { g.fillStyle = P2.rgba('#9a9278', 0.65); g.beginPath(); g.ellipse(X(x), Z(z), (0.08 + rnd() * 0.12) * ppu, (0.06 + rnd() * 0.09) * ppu, rnd() * 3, 0, 7); g.fill(); }
    }
    for (let k = 0; k < 500; k++) { // fine marks inside the room so the sharp band is never bare tile
      const x = -12 + rnd() * 24, z = -1 + rnd() * 17;
      g.strokeStyle = P2.rgba(rnd() < 0.5 ? '#7d8672' : '#c9cdb6', 0.5); g.lineWidth = 0.05 * ppu;
      g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 1.1), Z(z + (rnd() - 0.5) * 1.1)); g.stroke();
    }
    // Đông Sơn sun-star medallion printed into the tiles before the altar
    const star = (cx, cz, r, col, a) => {
      g.save(); g.globalAlpha = a; g.fillStyle = col;
      g.beginPath();
      for (let i = 0; i < 28; i++) { const ang = i / 28 * Math.PI * 2, rr = (i % 2 ? r * 0.42 : r) * ppu; const x = X(cx) + Math.cos(ang) * rr, y = Z(cz) + Math.sin(ang) * rr; i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.closePath(); g.fill();
      g.strokeStyle = col; g.lineWidth = r * 0.16 * ppu;
      g.beginPath(); g.arc(X(cx), Z(cz), r * 1.45 * ppu, 0, 7); g.stroke();
      for (let i = 0; i < 6; i++) { const ang = i / 6 * Math.PI * 2 + 0.5; g.save(); g.translate(X(cx) + Math.cos(ang) * r * 1.45 * ppu, Z(cz) + Math.sin(ang) * r * 1.45 * ppu); g.rotate(ang + 1.9); g.scale(ppu, ppu); bird(g, 0, 0, r * 0.24, 0); g.restore(); }
      g.restore();
    };
    star(-8.5, 2.6, 1.2, '#8a6a3a', 0.4);
    star(0, 15.5, 1.0, '#7d8672', 0.35);
    drifts((x, y) => {
      if (rnd() < 0.55) { g.fillStyle = P2.rgba('#cfd6bd', 0.55); g.beginPath(); g.ellipse(x, y, 2 + rnd() * 2.5, 1.4 + rnd() * 1.6, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#e8f2ee', 0.5); g.lineWidth = 1.2; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.stroke(); }
    }, { n: 2600 });
  });
}

// ---- shared paint helpers ----
const plasterPaint = (P) => {
  P.gradient('#e0cdaa', '#bfae8c', 0.35); P.felt(0.75);
  P.marks('dot', { color: P2.shade('#e0cdaa', -0.3), alpha: 0.3, size: 0.05, density: 0.45 });
  P.draw((g) => { g.fillStyle = P2.shade('#c9b48e', -0.2); g.fillRect(-40, 0, 80, 0.5); });
};
const woodPaint = (c0 = '#7a4a28', c1 = '#4e2c14') => (P) => {
  P.gradient(c0, c1, 0.4); P.felt(0.65);
  P.marks('hatch', { color: P2.shade(c0, -0.4), alpha: 0.4, size: 0.05, angle: 0.12 });
};

// crossed palm: trunk card + 6 frond cards fanned on a crown pivot
function palmTree(x, z, s = 1, yaw = 0, dark = false) {
  const g = new H.THREE.Group();
  cardMesh(H, palmPiece(5.4), ns(), { parent: g, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.y = 5.3; g.add(crown);
  for (let i = 0; i < 6; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 6 * Math.PI * 2 + 0.4; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.95 - (i % 3) * 0.24; piv.add(tilt);
    cardMesh(H, frondPiece(2.9), ns(), { parent: tilt });
  }
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 6.2 * s, { yaw, sway: 0.3, solid: 0.7 * s });
}
// reed clump standing in shallow water / at the shore
function reedClump(x, z, s = 1, yaw = 0) {
  const g = new H.THREE.Group();
  cardMesh(H, reedPiece(1.7, 3.4), ns(), { parent: g });
  cardMesh(H, reedPiece(1.4, 2.6), ns(), { x: 0.7, z: -0.25, ry: 0.5, parent: g });
  cardMesh(H, reedPiece(1.2, 2.1), ns(), { x: -0.65, z: 0.2, ry: -0.4, parent: g });
  g.scale.setScalar(s);
  return nodePopup(g, x, z, 3.4 * s, { yaw, sway: 0.4, solid: 0.5 * s });
}

const flames = [], smokePivs = [], lanternPivs = [], drops = [], rings = [];
let linhFig, linhMover, fatherFig, motherFig, trayGroup, ricePiles = [], shardMovers = [];
const TABLE = { x: -0.5, z: 11.3, top: 2.05 };

if (flags.TEST) {
  linhMover = new H.THREE.Group(); H.scene.add(linhMover);
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.45, mood: 'shock' });
  linhMover.add(linhFig);
  nodePopup(linhMover, LINH0[0], LINH0[1], 5.2, { yaw: 0.12, solid: 0.9 });
  const table = new H.THREE.Group();
  cardMesh(H, offeringTablePiece(6.4, 1.7), ns(), { parent: table });
  nodePopup(table, TABLE.x, TABLE.z, 2.0, { solid: 0.9 });
  trayGroup = new H.THREE.Group(); trayGroup.position.set(TABLE.x, TABLE.top, TABLE.z); H.scene.add(trayGroup);
  cardMesh(H, trayPiece(1.9), ns(), { rx: -Math.PI / 2, parent: trayGroup });
  cardMesh(H, bowlPiece(1.1, 0.55), ns(), { y: 0.08, z: -0.4, parent: trayGroup });
  cardMesh(H, fruitPiece(0.34), ns(), { x: 0.9, y: 0.35, z: 0.2, parent: trayGroup });
  fatherFig = makeModernFigure(H, { seed: 7, scaleF: 1.2, hair: 'short', top: '#5a6e8a', bottom: '#4a4238', skin: '#eec898', mood: 'scold' });
  nodePopup(fatherFig, -3.4, 3.6, 4.6, { yaw: 0.4, solid: 0.8 });
  palmTree(4.6, 5.2, 1.1, 0.3);
  const pad = new H.THREE.Group();
  cardMesh(H, lotusLeafPiece(1.5), ns(), { rx: -Math.PI / 2, parent: pad });
  nodePopup(pad, -4.2, 12.6, 0.4, { yaw: 0.4 });
} else {
  // ===== house shell: back wall with wide door, side walls, front pillars + beam =====
  const backPaint = (side) => (P) => {
    plasterPaint(P);
    P.draw((g) => { // painted timber windows with slatted shutters on each segment
      g.fillStyle = '#93714a';
      for (const wx of (side < 0 ? [-9.5, -4.2] : [4.2, 9.5])) {
        g.fillRect(wx - 1.15, 2.6, 2.3, 2.5);
        g.fillStyle = '#2e3a3a'; g.fillRect(wx - 0.95, 2.8, 1.9, 2.1);
        g.strokeStyle = '#a8804e'; g.lineWidth = 0.07;
        for (let yy = 3.0; yy < 4.9; yy += 0.32) { g.beginPath(); g.moveTo(wx - 0.95, yy); g.lineTo(wx + 0.95, yy); g.stroke(); }
        g.fillStyle = '#93714a';
      }
      g.fillStyle = '#7a4a28'; g.fillRect(-30, 6.35, 60, 0.45); // top beam
      g.fillStyle = '#5a3a20'; g.fillRect(-30, 0, 60, 0.4);
    });
  };
  H.popup(rectPts(13.8, 6.8), backPaint(-1), { x: -10.1, z: -2.3, yaw: 0, res: 0.8 });
  H.popup(rectPts(13.8, 6.8), backPaint(1), { x: 10.1, z: -2.3, yaw: 0, res: 0.8 });
  // door lintel with Đông Sơn sun-star + pillars
  // thin high lintel (only the top sliver of the door frame; never slices the flight path)
  H.popup(rectPts(7.4, 0.8, 6.0), (P) => {
    P.gradient(LC.woodRed, '#4e2412', 0.4); P.felt(0.65);
    P.draw((g) => {
      g.fillStyle = LC.goldPale; sunStar(g, 0, 6.4, 0.3, 14);
      g.strokeStyle = LC.goldTray; g.lineWidth = 0.07; g.beginPath(); g.arc(0, 6.4, 0.48, 0, 7); g.stroke();
      g.fillStyle = LC.goldTray;
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; bird(g, Math.cos(a) * 2.1, 6.4 + Math.sin(a) * 0.22, 0.22, a + 1.85); }
    });
  }, { x: 0, z: -2.15, yaw: 0, res: 0.85 });
  for (const sx of [-1, 1]) {
    H.popup(rectPts(0.75, 5.2), woodPaint('#8a5a34', '#5f3a1e'), { x: sx * 3.35, z: -2.05, yaw: 0, res: 0.9 });
    H.popup(rectPts(0.8, 7), woodPaint('#8a5a34', '#5f3a1e'), { x: sx * 15.8, z: 15.8, yaw: 0, res: 0.9 });
  }
  // (no front beam / roof cap: open dollhouse front so the fly-through never slices the frame)
  // side walls (dollhouse cutaway, plaster cards facing inward)
  H.popup(rectPts(20, 5.2), plasterPaint, { x: -17.2, z: 7.8, yaw: Math.PI / 2, res: 0.8 });
  H.popup(rectPts(15, 5.2), plasterPaint, { x: 17.2, z: 10.2, yaw: -Math.PI / 2, res: 0.8 });

  // ===== ancestral altar (back-left) + parents far beside it =====
  H.popup(...altarCabinetPiece(7.6, 4.2), { x: -8.6, z: -1.3, yaw: 0, scale: 1.05, res: 0.85 });
  const altarTop = new H.THREE.Group(); altarTop.position.set(-8.6, 4.45, -1.3); H.scene.add(altarTop); // dressing on the altar top
  cardMesh(H, photoFramePiece(1.1, 1.5), ns(), { x: -2.4, y: 0, z: 0.15, parent: altarTop });
  cardMesh(H, photoFramePiece(1.1, 1.5), ns(), { x: -1.0, y: 0, z: 0.05, parent: altarTop });
  cardMesh(H, incensePiece(1.2, 1.6), ns(), { x: 0.5, y: 0, z: 0.2, parent: altarTop });
  cardMesh(H, bowlPiece(1.4, 0.6), ns(), { x: 2.2, y: 0, z: 0.2, parent: altarTop });
  cardMesh(H, fruitPiece(0.36), ns(), { x: 1.9, y: 0.55, z: 0.25, parent: altarTop });
  cardMesh(H, fruitPiece(0.36), ns(), { x: 2.55, y: 0.55, z: 0.25, parent: altarTop });
  cardMesh(H, jarPiece(0.7, 1.5), ns(), { x: 3.3, y: 0, z: 0.1, parent: altarTop }); // flower vase
  const altarFlame = new H.THREE.Group(); altarFlame.position.set(1.3, 0.75, 0.3); altarTop.add(altarFlame);
  cardMesh(H, flamePiece(0.5, 1.0), ns(), { parent: altarFlame }); flames.push(altarFlame);
  H.lamp(-8.6, 4.2, 0.8, 1.1, 13);
  // parents (far) scolding by the altar
  fatherFig = makeModernFigure(H, { seed: 7, scaleF: 1.22, hair: 'short', top: '#5a6e8a', bottom: '#4a4238', skin: '#eec898', mood: 'scold', shoe: '#33241a' });
  nodePopup(fatherFig, -7.6, 1.6, 4.6, { yaw: 0.55, solid: 0.8 });
  motherFig = makeModernFigure(H, { seed: 9, scaleF: 1.14, hair: 'bun', top: '#9a4a56', bottom: '#5c4a3a', skin: '#f2d2a8', mood: 'worried', shoe: '#33241a' });
  nodePopup(motherFig, -5.7, 2.1, 4.3, { yaw: 0.25, solid: 0.8 });
  { const p = fatherFig.userData.parts; p.armR.rotation.x = -1.25; p.armR.rotation.z = -0.15; p.armL.rotation.x = 0.15; }
  { const p = motherFig.userData.parts; p.armL.rotation.x = -0.42; p.armR.rotation.x = -0.42; p.armL.rotation.z = 0.18; p.armR.rotation.z = -0.18; }

  // ===== foreground offering table + the tray that falls =====
  H.popup(...offeringTablePiece(6.6, 2.0), { x: TABLE.x, z: TABLE.z, yaw: 0, res: 0.9 });
  trayGroup = new H.THREE.Group(); trayGroup.position.set(TABLE.x, TABLE.top, TABLE.z); H.scene.add(trayGroup);
  cardMesh(H, trayPiece(2.0), ns(), { rx: -Math.PI / 2, y: 0.02, parent: trayGroup });
  cardMesh(H, bowlPiece(1.15, 0.55), ns(), { x: -0.8, y: 0.1, z: -0.35, parent: trayGroup });
  cardMesh(H, bowlPiece(1.15, 0.55), ns(), { x: 0.75, y: 0.1, z: -0.5, parent: trayGroup });
  cardMesh(H, bowlPiece(1.0, 0.5), ns(), { x: 0.1, y: 0.1, z: 0.55, parent: trayGroup });
  cardMesh(H, fruitPiece(0.36), ns(), { x: -0.2, y: 0.38, z: -0.15, parent: trayGroup });
  cardMesh(H, fruitPiece(0.36), ns(), { x: 0.45, y: 0.38, z: 0.25, parent: trayGroup });
  cardMesh(H, fruitPiece(0.36), ns(), { x: -1.25, y: 0.38, z: 0.3, parent: trayGroup });
  cardMesh(H, incensePiece(0.85, 1.15), ns(), { x: -0.1, y: 0.1, z: -0.75, parent: trayGroup });
  // shards + rolling oranges: movers starting on the tray, ending scattered on the floor
  const shardDefs = [
    { piece: shardPiece(0.6), to: [-2.3, 12.9, 0.7], flat: true },
    { piece: shardPiece(0.5), to: [-0.7, 13.4, 2.2], flat: true },
    { piece: shardPiece(0.65), to: [0.9, 12.7, 4.0], flat: true },
    { piece: shardPiece(0.45), to: [1.9, 13.3, 1.1], flat: true },
    { piece: shardPiece(0.55), to: [-1.7, 14.1, 5.2], flat: true },
    { piece: bowlPiece(1.1, 0.5), to: [0.4, 12.5, 0.4], flat: false },   // overturned bowl (upside-down lean)
    { piece: fruitPiece(0.37), to: [-1.1, 13.8, 0], flat: false },
    { piece: fruitPiece(0.37), to: [1.4, 14.0, 0], flat: false },
    { piece: fruitPiece(0.37), to: [2.5, 12.9, 0], flat: false },
  ];
  shardDefs.forEach((d, i) => {
    const m = cardMesh(H, d.piece, ns(), { parent: H.scene });
    const from = new H.THREE.Vector3(TABLE.x + (i % 3 - 1) * 0.8, TABLE.top + 0.35, TABLE.z + (i % 2 ? 0.4 : -0.4));
    shardMovers.push({ m, from, to: d.to, flat: d.flat, delay: i * 0.045, yaw: d.to[2] });
    m.position.copy(from);
  });
  // rice piles: start as heaps ON the tray, land as spills on the mat after the crash
  for (const [x, z, s] of [[-1.5, 12.9, 1.15], [0.7, 13.5, 0.85], [-0.3, 14.3, 0.7]]) {
    const m = cardMesh(H, ricePilePiece(1.7, 0.6), ns(), { parent: H.scene });
    m.scale.setScalar(s);
    ricePiles.push({ m, tx: x, tz: z, fx: TABLE.x + (x + 0.5), fz: TABLE.z - 0.3 });
    m.position.set(ricePiles[ricePiles.length - 1].fx, TABLE.top + 0.22, ricePiles[ricePiles.length - 1].fz);
  }
  // incense smoke curls over the tray + altar (movers)
  for (const [x, y, z, sc] of [[TABLE.x, TABLE.top + 0.9, TABLE.z - 0.7, 0.8], [-8.1, 5.4, -1.0, 0.95], [-8.3, 5.9, -1.1, 0.6]]) {
    const piv = new H.THREE.Group(); piv.position.set(x, y, z); H.scene.add(piv);
    cardMesh(H, smokeCurlPiece(0.65 * sc), ns(), { parent: piv });
    smokePivs.push({ piv, baseY: y, phase: smokePivs.length * 1.7 });
  }

  // ===== Linh (hero) =====
  linhMover = new H.THREE.Group(); H.scene.add(linhMover);
  linhFig = makeModernFigure(H, { seed: 41, scaleF: 1.52, mood: 'shock', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4' });
  linhMover.add(linhFig);
  nodePopup(linhMover, LINH0[0], LINH0[1], 5.3, { yaw: 0.12, solid: 0.9 });

  // ===== room dressing: kitchen right, second table + big water jar left =====
  H.popup(...offeringTablePiece(5.2, 1.6), { x: 10.6, z: 6.8, yaw: -0.35, scale: 0.95, res: 0.85 });
  const cooker = new H.THREE.Group(); cooker.position.set(10.4, 1.75, 6.9); cooker.rotation.y = -0.35; H.scene.add(cooker);
  cardMesh(H, [trap(1.5, 1.25, 0, 1.15), (P) => {
    P.gradient('#d8d2c2', '#a39a86', 0.4); P.felt(0.5);
    P.draw((g) => { g.fillStyle = '#6e6552'; g.fillRect(-0.62, 1.02, 1.24, 0.14); g.fillStyle = '#33241a'; g.beginPath(); g.ellipse(0, 1.18, 0.2, 0.09, 0, 0, 7); g.fill(); g.fillStyle = '#b03024'; g.beginPath(); g.arc(0.38, 0.55, 0.09, 0, 7); g.fill(); });
  }], ns(), { parent: cooker });
  cardMesh(H, bowlPiece(0.9, 0.42), ns(), { x: -1.3, y: -0.05, z: 0.15, parent: cooker });
  cardMesh(H, bowlPiece(0.9, 0.42), ns(), { x: -1.25, y: 0.32, z: 0.12, parent: cooker });
  H.lamp(10.4, 3.6, 7.5, 0.8, 10);
  for (const [x, z, col, yaw] of [[8.6, 10.6, '#3d6ea8', 0.4], [12.2, 9.4, '#b03024', -0.3], [6.4, 12.6, '#3d7a52', 0.9], [-6.8, 13.8, '#b03024', 0.2]]) H.popup(...stoolPiece(1.5, 1.35, col), { x, z, yaw, scale: 1.05, res: 0.9 });
  H.popup(...offeringTablePiece(4.6, 1.5), { x: -9.4, z: 11.6, yaw: 0.3, scale: 0.9, res: 0.85 });
  cardMesh(H, bowlPiece(1.3, 0.6), ns(), { x: -9.7, y: 1.62, z: 11.8, ry: 0.3, parent: H.scene });
  cardMesh(H, fruitPiece(0.38), ns(), { x: -8.7, y: 2.0, z: 11.6, parent: H.scene });
  cardMesh(H, fruitPiece(0.38), ns(), { x: -9.3, y: 2.0, z: 11.9, parent: H.scene });
  H.popup(...jarPiece(2.2, 2.9), { x: -13.4, z: 5.6, yaw: 0.4, scale: 1.15, res: 0.85 });
  H.popup(...jarPiece(1.5, 2.0), { x: -12.2, z: 8.2, yaw: -0.3, scale: 1.05, res: 0.85 });
  H.popup(...jarPiece(1.6, 2.1), { x: 13.8, z: 3.4, yaw: 0.6, scale: 1.1, res: 0.85 });
  // shelf with bowls/jars along the right wall
  const shelf = new H.THREE.Group(); shelf.position.set(16.4, 3.1, 9.5); shelf.rotation.y = -Math.PI / 2; H.scene.add(shelf);
  cardMesh(H, [rectPts(5.4, 0.16), (P) => { P.gradient('#8a5a34', '#5f3a1e', 0.4); P.felt(0.6); }], ns(), { parent: shelf });
  cardMesh(H, bowlPiece(0.95, 0.45), ns(), { x: -1.8, y: 0.18, parent: shelf });
  cardMesh(H, jarPiece(0.85, 1.15), ns(), { x: -0.5, y: 0.18, parent: shelf });
  cardMesh(H, bowlPiece(0.95, 0.45), ns(), { x: 0.9, y: 0.18, parent: shelf });
  cardMesh(H, incensePiece(0.7, 0.95), ns(), { x: 2.0, y: 0.18, parent: shelf });
  // broom leaning by the door + basket near the kitchen table
  const broom = new H.THREE.Group(); broom.position.set(4.6, 0, -1.2); broom.rotation.z = 0.28; H.scene.add(broom);
  cardMesh(H, [trap(0.5, 0.14, 0, 3.1), (P) => { P.gradient('#a8834e', '#7c5c30', 0.5); P.felt(0.7); P.draw((g) => { g.strokeStyle = '#5e4520'; g.lineWidth = 0.06; for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(i * 0.06, 0.15); g.lineTo(i * 0.09, 1.1); g.stroke(); } g.fillStyle = '#b03024'; g.fillRect(-0.14, 1.15, 0.28, 0.16); }); }], ns(), { parent: broom });
  H.popup(...jarPiece(1.7, 1.5), { x: 12.6, z: 11.8, yaw: 0.8, scale: 1.0, res: 0.85 });
  // extra mid-ground dressing inside the sharp band: flower vase, basket, bench, bowl stacks, wall picture
  const vase = new H.THREE.Group();
  cardMesh(H, jarPiece(1.5, 2.3), ns(), { parent: vase });
  cardMesh(H, frondPiece(2.6), ns(), { x: -0.3, y: 2.1, parent: vase });
  cardMesh(H, frondPiece(2.2), ns(), { x: 0.35, y: 2.15, ry: 0.7, parent: vase });
  cardMesh(H, lotusFlowerPiece(0.9), ns(), { x: 0.15, y: 2.5, z: 0.15, parent: vase });
  nodePopup(vase, 7.8, 13.2, 3.4, { yaw: -0.3, solid: 0.8 });
  const basket = new H.THREE.Group();
  cardMesh(H, [trap(1.9, 1.35, 0, 1.25), (P) => {
    P.gradient('#a8834e', '#7c5c30', 0.45); P.felt(0.7);
    P.draw((g) => { g.strokeStyle = '#5e4520'; g.lineWidth = 0.08; for (let yy = 0.18; yy < 1.2; yy += 0.22) { g.beginPath(); g.moveTo(-0.95, yy); g.lineTo(0.95, yy); g.stroke(); } for (let xx = -0.8; xx <= 0.8; xx += 0.4) { g.beginPath(); g.moveTo(xx, 0.05); g.lineTo(xx * 0.72, 1.2); g.stroke(); } g.fillStyle = '#e8dcc2'; g.fillRect(-0.68, 1.12, 1.36, 0.16); });
  }], ns(), { parent: basket });
  cardMesh(H, fruitPiece(0.4), ns(), { x: -0.35, y: 1.35, parent: basket });
  cardMesh(H, fruitPiece(0.4), ns(), { x: 0.32, y: 1.35, parent: basket });
  nodePopup(basket, -7.6, 13.6, 1.8, { yaw: 0.4, solid: 0.8 });
  H.popup(...offeringTablePiece(3.8, 1.7), { x: -5.2, z: 5.2, yaw: 0.5, scale: 0.95, res: 0.85 });
  cardMesh(H, bowlPiece(1.05, 0.48), ns(), { x: -5.9, y: 1.72, z: 5.5, ry: 0.5, parent: H.scene });
  cardMesh(H, fruitPiece(0.34), ns(), { x: -4.5, y: 2.05, z: 5.0, parent: H.scene });
  cardMesh(H, fruitPiece(0.34), ns(), { x: -4.9, y: 2.05, z: 5.3, parent: H.scene });
  for (const [x, z, yaw] of [[5.9, 3.2, 0.7], [6.7, 2.4, -0.4]]) H.popup(...stoolPiece(1.5, 1.35, '#3d6ea8'), { x, z, yaw, scale: 1.15, res: 0.9 });
  // warm practicals at the foreground vases (lights only; the vases carry the foreground)
  H.lamp(-7.6, 3.2, 13.4, 0.7, 9);
  H.lamp(7.8, 3.4, 13.0, 0.7, 9);

  // ===== yard + lakeshore dressing =====
  palmTree(-6.2, -4.6, 1.25, 0.5); palmTree(6.4, -4.9, 1.15, -0.4);
  palmTree(-10.5, -7.6, 1.35, 0.9); palmTree(10.8, -7.9, 1.25, -0.8);
  H.popup(...jarPiece(1.4, 1.9), { x: -4.9, z: -6.4, yaw: 0.3, scale: 1.1, res: 0.85 });
  H.popup(...jarPiece(1.4, 1.9), { x: 5.1, z: -6.7, yaw: -0.5, scale: 1.05, res: 0.85 });
  reedClump(-8.6, -9.8, 1.15, 0.4); reedClump(8.8, -10.1, 1.1, -0.5);
  reedClump(-13.5, -10.6, 1.3, 0.2); reedClump(13.8, -10.8, 1.25, -0.3); reedClump(-6.8, -11.2, 0.85, 0.9); reedClump(7.2, -11.4, 0.9, -0.2);
  // lotus pads + flowers on the lake
  for (const [x, z, s, yaw] of [[-6.5, -14.5, 1.5, 0.4], [5.5, -15.5, 1.7, 1.2], [-11, -17, 1.9, 2.1], [10.5, -18.5, 1.6, 0.8], [-2.5, -19, 1.8, 2.8], [3.2, -13.2, 1.1, 0.2], [-9.5, -12.8, 1.15, 1.6]]) {
    const g = new H.THREE.Group();
    cardMesh(H, lotusLeafPiece(1.35), ns(), { rx: -Math.PI / 2, z: 1.0, parent: g });
    g.scale.setScalar(s);
    nodePopup(g, x, z, 0.5, { yaw });
  }
  for (const [x, z, s] of [[-6.2, -14.2, 1.0], [5.8, -15.2, 1.1], [-2.2, -18.6, 0.95]]) {
    const g = new H.THREE.Group();
    cardMesh(H, lotusLeafPiece(1.2), ns(), { rx: -Math.PI / 2, z: 0.9, parent: g });
    cardMesh(H, lotusFlowerPiece(0.85), ns(), { y: 0.25, z: -0.3, parent: g });
    g.scale.setScalar(s);
    nodePopup(g, x, z, 1.1, { yaw: x });
  }
  // far shore: dark palm line across the lake (shows at the top of the end frame)
  palmTree(-11, -17.5, 1.25, 0.4); palmTree(-5.5, -18.5, 1.15, -0.6); palmTree(0.5, -19, 1.3, 0.9); palmTree(6.5, -18, 1.1, -0.3); palmTree(12, -17.5, 1.2, 0.6); palmTree(-16.5, -16.5, 1.1, -0.9); palmTree(17, -16.5, 1.15, 0.2);
  reedClump(-8, -15.8, 1.15, 0.5); reedClump(9.5, -16, 1.1, -0.4); reedClump(-2.5, -16.8, 1.0, 0.1);

  // splash rings + droplets at the fall point (animated on the clock from t=5.15)
  for (let i = 0; i < 3; i++) {
    const m = cardMesh(H, splashRingPiece(1.15 + i * 0.75), ns(), { parent: H.scene });
    m.position.set(LAKE_PT[0], 0.06 + i * 0.03, LAKE_PT[1]); m.rotation.x = -Math.PI / 2; m.visible = false;
    rings.push(m);
  }
  for (let i = 0; i < 12; i++) {
    const a = i / 12 * Math.PI * 2 + 0.3;
    const m = cardMesh(H, dropPiece(0.2 + (i % 3) * 0.05), ns(), { parent: H.scene });
    m.visible = false;
    drops.push({ m, ang: a, r: 0.9 + (i % 3) * 0.45, phase: (i % 4) * 0.09, h: 1.2 + (i % 3) * 0.4 });
  }
}
printGround();

// ---- life at dusk: fireflies over the lake, moths at lanterns, warm dust inside, lake mist ----
{
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 77, wind: [0.7, 0.4] });
  life.flyers({ count: 14, colors: ['#ffd98a', '#ffe9a8'], size: 0.09, glow: 1, anchors: [[-4, -13], [4, -16], [0, -20]], roam: 3.4, height: [0.7, 2.0], night: 0.85 });
  life.flyers({ count: 8, colors: ['#f0e8d4'], size: 0.15, anchors: [[-6.2, 15.4], [6.2, 15.4], [-8.6, -0.6]], roam: 2.0, height: [2.2, 4.6], night: 0.7 });
  life.motes({ count: 26, colors: ['#ffb45a', '#ffe0a0'], size: [0.04, 0.09], speed: [0.2, 0.5], height: [0.4, 3.4], rise: 0.35, glow: 1, night: 0.7, area: [[-10, 10], [-2, 14]] });
  life.mist({ count: 6, size: [8, 12], y: 0.55, alpha: 0.08, drift: 0.16, color: '#a8b8c4', night: 0.9, area: [[-16, 16], [-22, -12]] });
  life.setNight(0.75); life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}
// ---- smoke / lantern / flame idle (non-test only; TEST has none) ----
if (!flags.TEST) H.onStep((t) => {
  for (const s2 of smokePivs) { s2.piv.position.y = s2.baseY + Math.sin(t * 0.9 + s2.phase) * 0.22; s2.piv.rotation.y = Math.sin(t * 0.6 + s2.phase) * 0.3; s2.piv.rotation.z = Math.sin(t * 0.75 + s2.phase) * 0.08; }
  for (const l2 of lanternPivs) { l2.piv.rotation.z = Math.sin(t * 0.8 + l2.phase) * 0.06; l2.piv.rotation.x = Math.sin(t * 0.63 + l2.phase) * 0.045; }
  flames.forEach((f, i) => { f.rotation.z = Math.sin(t * 7 + i * 1.7) * 0.07; });
});

// ---- film wiring: fly-through glide, Linh's retreat-and-fall, tray crash, splash ----
const DUR = 6;
// Linh's path keys [t, x, z]
const LINH_KEYS = [[0, LINH0[0], LINH0[1]], [1.3, LINH0[0], LINH0[1]], [2.2, 0.5, 5.9], [3.2, -0.7, 2.2], [4.1, -0.9, -3.8], [4.9, LAKE_PT[0], -8.6], [5.35, LAKE_PT[0], -10.4], [6, LAKE_PT[0], LAKE_PT[1]]];
function linhPos(t) {
  for (let i = 1; i < LINH_KEYS.length; i++) {
    if (t <= LINH_KEYS[i][0]) { const [t0, x0, z0] = LINH_KEYS[i - 1], [t1, x1, z1] = LINH_KEYS[i]; const k = sm((t - t0) / (t1 - t0)); return [lerp(x0, x1, k), lerp(z0, z1, k)]; }
  }
  const L = LINH_KEYS[LINH_KEYS.length - 1]; return [L[1], L[2]];
}
const glide = glideSchedule({ duration: DUR, fps: 60, holdStart: 0.55, easeIn: 1.1, easeOut: 1.2, holdEnd: 0.45 });
const camAt = (t) => {
  const u = glide(Math.min(DUR, Math.max(0, t)));
  const [lx, lz] = linhPos(t);
  const follow = sm(u * 1.25); // tray table -> tracking Linh to the lake
  const tgt = [
    keyLerp(u, [[0, -0.5], [0.45, -0.2], [0.75, lx], [1, LAKE_PT[0]]]),
    keyLerp(u, [[0, 1.4], [0.5, 2.4], [1, 1.9]]),
    keyLerp(u, [[0, 10.8], [0.45, 7.6], [0.75, lz + 1.2], [1, LAKE_PT[1] + 0.7]]),
  ];
  const azim = keyLerp(u, [[0, -0.24], [0.5, -0.04], [1, 0.18]]);
  const dist = keyLerp(u, [[0, 27], [0.45, 21], [1, 14.5]]);
  const pitch = keyLerp(u, [[0, 42], [0.5, 39], [1, 36]]);
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.1 }), dist, pitch, u };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); return { pos: c.pos, dist: c.dist, pitchDeg: c.pitch }; }, { duration: DUR, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  const [lx, lz] = linhPos(t);
  ctx.setFocus(lx, 3.2, lz);
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(1.85, () => H.recordFlap({ size: 0.4, up: true, pan: -0.15, distance: 7, key: 'crash' }));
H.cue(5.2, () => H.recordFlap({ size: 0.45, up: true, pan: 0.1, distance: 8, key: 'splash' }));
H.cue(2.6, () => H.recordFlap({ size: 0.18, up: true, pan: 0.2, distance: 9, key: 'step1' }));

H.onStep((t) => {
  // --- Linh: hold tray -> recoil -> back away -> fall into the lake ---
  if (linhFig && linhMover) {
    const p = linhFig.userData.parts;
    const [x, z] = linhPos(t);
    const moving = sm((t - 1.7) / 0.5) * (1 - sm((t - 4.9) / 0.3));
    const bob = Math.abs(Math.sin(t * 6.4)) * 0.16 * moving;
    const sink = sm((t - 5.0) / 0.45) * 1.85;                       // waist-deep at the end
    linhMover.position.set(x - LINH0[0], -sink + bob, z - LINH0[1]);
    const fallK = sm((t - 5.0) / 0.5) * (1 - sm((t - 5.55) / 0.4) * 0.55); // tips back, then settles upright-ish in the water
    linhFig.rotation.x = -fallK * 0.5;
    linhFig.rotation.y = 0.12 - sm((t - 2) / 2) * 0.35;
    const shock = sm((t - 1.3) / 0.35);
    const flail = sm((t - 4.9) / 0.25) * (1 - sm((t - 5.6) / 0.35));
    const wave = Math.sin(t * 15) * 0.28 * flail + Math.sin(t * 6.4) * 0.14 * moving;
    p.armL.rotation.x = lerp(-0.95, -0.45, shock) + wave * 0.6 + flail * 0.35;
    p.armR.rotation.x = lerp(-0.95, -0.2, shock) - wave * 0.6 - flail * 0.25;
    p.armL.rotation.z = lerp(0.28, -2.55, shock) + wave * 0.8 + flail * 0.45; // up-and-out diagonal (2.55 rad from hanging)
    p.armR.rotation.z = lerp(-0.28, 2.15, shock) - wave * 0.8 - flail * 0.45;
    const swing = Math.sin(t * 6.4) * 0.5 * moving;
    p.legs[0].rotation.x = swing; p.legs[1].rotation.x = -swing;
    p.headG.rotation.x = -0.08 - fallK * 0.28 + Math.sin(t * 1.8) * 0.03 * (1 - shock);
    p.headG.rotation.y = Math.sin(t * 0.9) * 0.06 * (1 - shock);
    p.body.rotation.x = 0.05 + shock * 0.1 + Math.sin(t * 2.1) * 0.02;
  }
  // --- parents: father's scolding point pulses, mother clasps then hand-to-mouth ---
  if (fatherFig) {
    const p = fatherFig.userData.parts;
    p.armR.rotation.x = -1.25 + Math.sin(t * 2.6) * 0.16 + sm((t - 1.4) / 0.4) * 0.12;
    p.headG.rotation.x = Math.sin(t * 1.3) * 0.05;
    p.body.rotation.x = 0.06 + Math.sin(t * 1.7) * 0.02;
  }
  if (motherFig) {
    const p = motherFig.userData.parts;
    const alarm = sm((t - 5.1) / 0.4);
    p.armR.rotation.x = lerp(-0.55, -2.0, alarm); p.armR.rotation.z = lerp(-0.5, -0.35, alarm);
    p.headG.rotation.x = -0.05 - alarm * 0.12;
  }
  // --- tray tips and drops ---
  if (trayGroup) {
    const k = sm((t - 1.35) / 0.55);
    trayGroup.rotation.x = -k * 1.25;
    trayGroup.rotation.z = k * 0.16;
    trayGroup.position.set(TABLE.x, TABLE.top - k * 1.05, TABLE.z + k * 1.1);
  }
  // --- shards scatter to the floor ---
  for (const s2 of shardMovers) {
    const k = sm((t - 1.5 - s2.delay) / 0.6);
    const kk = k * k;
    s2.m.position.set(lerp(s2.from.x, s2.to[0], k), lerp(s2.from.y, s2.flat ? 0.07 : 0.38, kk) + Math.sin(k * Math.PI) * 0.5, lerp(s2.from.z, s2.to[1], k));
    s2.m.rotation.set(s2.flat ? -Math.PI / 2 : -0.5 * kk, s2.yaw * k, 0); // flat shards lie on the tray first, then on the floor
  }
  // --- rice heaps ride the tray down and land as spills on the mat ---
  for (const r of ricePiles) {
    const k = sm((t - 1.55) / 0.55);
    r.m.position.set(lerp(r.fx, r.tx, k), lerp(TABLE.top + 0.22, 0.03, k * k) + Math.sin(k * Math.PI) * 0.35, lerp(r.fz, r.tz, k));
    r.m.rotation.set(-0.35 * k, r.tx * 1.7, 0.2 * k);
  }
  // --- splash rings grow, droplets arc ---
  const sk = (t - 5.15) / 0.85;
  rings.forEach((m, i) => {
    const k = Math.min(1, Math.max(0, sk - i * 0.14));
    m.visible = k > 0;
    const sc = 0.5 + sm(k) * 0.85;
    m.scale.set(sc, sc, 1);
  });
  for (const d of drops) {
    const lt = (t - 5.15 - d.phase) / 0.55;
    if (lt < 0 || lt > 1) { d.m.visible = false; continue; }
    d.m.visible = true;
    const rr = lerp(0.5, d.r, lt);
    d.m.position.set(LAKE_PT[0] + Math.cos(d.ang) * rr, Math.sin(lt * Math.PI) * d.h + 0.15, LAKE_PT[1] + Math.sin(d.ang) * rr * 0.8);
    d.m.rotation.set(0, 0.25, Math.sin(lt * Math.PI - 1.2) * 0.5); // keep the tear facing the camera
  }
});

H.start();
