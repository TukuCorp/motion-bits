// hbt-s04 "Biến Cố Mâm Lễ — Khoảng Lặng" — Hai Bà Trưng flat-vector motion comic.
// 1920x1080, 24 fps, exactly 6.0 s. Deterministic window.renderAt(t): no Math.random
// inside renderAt (seeded init only). Homage to ref #07 (93.6-99s act-break black +
// high-angle diagonal hall wide): 0.0-1.2 pitch-black act-break fading gently in,
// then a crimson diagonal carpet hall, tiny kneeling Linh + shattered porcelain at
// lower-left, sage-green spirit attendant waiting in a blown-out parchment doorway
// at upper-right, slow somber push-in scale 1.00 -> 1.08 (1.2-6.0s).
import {
  PALETTE as P, mulberry32, clamp, lerp, easeInOutCubic,
  drawBlurredLayer, drawMeanderBand, drawCornerBadge,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

// ---------------- generic path helpers (pattern follows pilot s01) ----------------
function traceSmooth(c, pts, close = true) {
  const n = pts.length; c.beginPath();
  if (!close) {
    c.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < n - 1; i++) c.quadraticCurveTo(pts[i][0], pts[i][1], (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2);
    c.lineTo(pts[n - 1][0], pts[n - 1][1]); return;
  }
  for (let i = 0; i < n; i++) {
    const p = pts[i], q = pts[(i + 1) % n];
    if (i === 0) c.moveTo((p[0] + pts[n - 1][0]) / 2, (p[1] + pts[n - 1][1]) / 2);
    c.quadraticCurveTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2);
  }
  c.closePath();
}
function tracePoly(c, pts) {
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.closePath();
}
function fillShape(c, pts, fill, { stroke = OLIVE, lw = 3.5, smooth = false, alpha = 1 } = {}) {
  c.save(); c.globalAlpha = alpha;
  if (smooth) traceSmooth(c, pts); else tracePoly(c, pts);
  c.fillStyle = fill; c.fill();
  if (stroke && lw > 0) { c.strokeStyle = stroke; c.lineWidth = lw; c.lineJoin = 'round'; c.stroke(); }
  c.restore();
}
function strokePts(c, pts, color, width, { alpha = 1, smooth = true, close = false, cap = 'round' } = {}) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width; c.lineCap = cap; c.lineJoin = 'round';
  if (smooth) traceSmooth(c, pts, close); else { c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); if (close) c.closePath(); }
  c.stroke(); c.restore();
}
function ell(c, x, y, rx, ry, fill, alpha = 1, rot = 0, stroke = null, lw = 2.5) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill();
  if (stroke) { c.strokeStyle = stroke; c.lineWidth = lw; c.stroke(); }
  c.restore();
}
function rimStroke(c, pts, width = 5, alpha = 0.9) { strokePts(c, pts, P.whiteRim, width, { alpha, smooth: false }); }
function hazeEllipse(c, x, y, w, hgt, alpha) {
  c.save(); c.translate(x, y); c.scale(1, hgt / w);
  const g = c.createRadialGradient(0, 0, w * 0.08, 0, 0, w);
  g.addColorStop(0, `rgba(251,238,196,${alpha})`); g.addColorStop(1, 'rgba(251,238,196,0)');
  c.fillStyle = g; c.fillRect(-w, -w, w * 2, w * 2); c.restore();
}

// ---------------- seeded init detail (NOT in renderAt) ----------------
const dust = [];
{
  const rng = mulberry32(41093);
  for (let i = 0; i < 46; i++) {
    const u = rng(); // 0 at doorway, 1 far down the light spill
    dust.push({
      x: lerp(1600, 1020, u) + (rng() - 0.5) * 360 * (0.3 + u),
      y: lerp(300, 830, u) + (rng() - 0.5) * 90,
      r: 1.2 + rng() * 2.2, ph: rng() * 6.28, sp: 0.5 + rng() * 0.8,
    });
  }
}
const floorSpecks = [];
{
  const rng = mulberry32(7717);
  for (let i = 0; i < 70; i++) floorSpecks.push({ x: rng() * 1920, y: 340 + rng() * 720, r: 1 + rng() * 2.6, a: 0.08 + rng() * 0.14 });
}
// shattered porcelain: [x, y, size, rot, kind]  kind 0=shard 1=rim piece 2=tiny chip
const SHARDS = [
  [612, 872, 46, 0.4, 0], [668, 908, 38, -0.5, 0], [580, 930, 34, 1.2, 0], [700, 852, 30, 2.1, 1],
  [540, 982, 40, -1.1, 0], [640, 990, 28, 0.9, 2], [735, 930, 26, 1.7, 2], [500, 905, 24, 2.6, 2],
  [720, 985, 32, -0.2, 1], [590, 845, 20, 0.7, 2], [255, 960, 30, 0.5, 0], [300, 1005, 24, 1.9, 2],
  [755, 875, 18, -1.4, 2], [470, 1010, 22, 0.2, 2],
];
const SHARDS_FRONT = [ // drawn over Linh's robe hem (south side)
  [400, 952, 30, 0.8, 0], [530, 968, 26, -0.7, 2], [335, 985, 20, 1.5, 2],
];

// ---------------- hall floor / wall ----------------
const VP = [1590, 268]; // vanishing point near the doorway
function drawHall(c) {
  // back wall band (deep crimson-brown, cropped colonnade at top)
  const wg = c.createLinearGradient(0, 0, 0, 340);
  wg.addColorStop(0, '#2a1512'); wg.addColorStop(0.7, '#4f1d15'); wg.addColorStop(1, '#571f16');
  c.fillStyle = wg; c.fillRect(-60, -60, W + 120, 400);
  // entablature beam, slight perspective slope
  fillShape(c, [[-60, 92], [1980, 58], [1980, 118], [-60, 152]], '#241109', { stroke: null });
  strokePts(c, [[-60, 152], [1980, 118]], 'rgba(230,184,92,0.28)', 3, { smooth: false });
  // back columns: bases on the horizon line, shafts cropped by the frame top
  for (const [bx, by, bw] of [[150, 318, 74], [520, 306, 66], [880, 296, 58], [1200, 288, 50]]) {
    fillShape(c, [[bx - bw / 2, by - 330], [bx + bw / 2, by - 330], [bx + bw / 2 + 7, by], [bx - bw / 2 - 7, by]], '#33231a', { lw: 3 });
    fillShape(c, [[bx - bw / 2 - 16, by], [bx + bw / 2 + 16, by], [bx + bw / 2 + 24, by + 22], [bx - bw / 2 - 24, by + 22]], '#241812', { lw: 3 });
    strokePts(c, [[bx + bw / 2 - 3, by - 320], [bx + bw / 2 + 4, by - 8]], 'rgba(255,249,234,0.20)', 6, { smooth: false });
    strokePts(c, [[bx - bw / 2 + 2, by - 320], [bx - bw / 2 - 5, by - 8]], 'rgba(0,0,0,0.35)', 7, { smooth: false });
  }
  // floor plane (crimson hall floor, high-angle diagonal)
  const FLOOR = [[-60, 332], [1420, 292], [1980, 308], [1980, 1140], [-60, 1140]];
  const fg = c.createLinearGradient(0, 290, 0, 1080);
  fg.addColorStop(0, '#5d2418'); fg.addColorStop(0.45, '#571f16'); fg.addColorStop(1, '#4f1d15');
  tracePoly(c, FLOOR); c.fillStyle = fg; c.fill();
  c.save(); tracePoly(c, FLOOR); c.clip();
  // alternating plank tone fans converging on VP
  for (let i = 0; i < 11; i++) {
    const x0 = -260 + i * 230;
    if (i % 2 === 0) fillShape(c, [[VP[0], VP[1]], [x0, 1140], [x0 + 230, 1140]], 'rgba(255,214,150,0.045)', { stroke: null });
    else fillShape(c, [[VP[0], VP[1]], [x0, 1140], [x0 + 230, 1140]], 'rgba(0,0,0,0.07)', { stroke: null });
  }
  // longitudinal plank seams to VP
  for (let i = 0; i <= 10; i++) {
    const x0 = -260 + i * 230;
    strokePts(c, [[x0, 1140], [VP[0], VP[1]]], 'rgba(24,10,6,0.42)', 3.2, { smooth: false });
    strokePts(c, [[x0 + 5, 1140], [VP[0] + 4, VP[1]]], 'rgba(255,190,120,0.10)', 2, { smooth: false });
  }
  // transverse board joints, spacing grows toward the viewer (perspective rows)
  for (const y of [352, 392, 446, 518, 614, 740, 896, 1080]) {
    const lift = (y - 320) * -0.028; // rows rise slightly toward the right
    strokePts(c, [[-60, y], [1980, y + lift * 22]], 'rgba(24,10,6,0.38)', 3.4, { smooth: false });
  }
  // wall-base shadow along the horizon
  const sh = c.createLinearGradient(0, 292, 0, 400);
  sh.addColorStop(0, 'rgba(10,4,2,0.55)'); sh.addColorStop(1, 'rgba(10,4,2,0)');
  c.fillStyle = sh; c.fillRect(-60, 288, 2060, 120);
  for (const s of floorSpecks) ell(c, s.x, s.y, s.r, s.r * 0.6, '#fbf5d9', s.a);
  c.restore();
  tracePoly(c, FLOOR); c.strokeStyle = 'rgba(20,8,4,0.6)'; c.lineWidth = 3; c.stroke();
}

// ---------------- crimson carpet (diagonal to the doorway) ----------------
const CARPET = [[150, 1140], [930, 1140], [1745, 330], [1405, 392]]; // BL BR TR TL
function drawCarpet(c) {
  fillShape(c, CARPET, P.crimson, { lw: 4 });
  // darker inner field inset from the borders
  const inset = (p, q, k) => [lerp(p[0], q[0], k), lerp(p[1], q[1], k)];
  const BL = CARPET[0], BR = CARPET[1], TR = CARPET[2], TL = CARPET[3];
  const inner = [
    inset(BL, BR, 0.055), inset(inset(BL, TL, 0.055), inset(BR, TR, 0.055), 0.055),
    inset(inset(BL, TL, 0.055), inset(BR, TR, 0.055), 0.945), inset(inset(BL, TL, 0.945), inset(BR, TR, 0.945), 0.055),
  ];
  // simpler robust inset: shrink toward carpet centroid
  const cx = 1075, cy = 755;
  const shrunk = CARPET.map(([x, y]) => [lerp(cx, x, 0.90), lerp(cy, y, 0.915)]);
  fillShape(c, shrunk, '#6d1618', { stroke: null });
  void inner;
  // gold double trim along both long edges + far edge
  for (const edge of [[BL, TL], [BR, TR], [TL, TR]]) {
    strokePts(c, [edge[0], edge[1]], P.goldBright, 5, { smooth: false, alpha: 0.85 });
    const off1 = [edge[0][0] + (edge[1][0] - edge[0][0]) * 0.02, edge[0][1] + (edge[1][1] - edge[0][1]) * 0.02];
    void off1;
  }
  strokePts(c, [[lerp(BL[0], TL[0], 0.94), lerp(BL[1], TL[1], 0.94)], [lerp(BR[0], TR[0], 0.94), lerp(BR[1], TR[1], 0.94)]], 'rgba(230,184,92,0.5)', 3, { smooth: false });
  // centreline diamond motifs, shrinking with perspective toward the door
  const A = [545, 1140], B = [1575, 360];
  c.save();
  for (let i = 0; i < 7; i++) {
    const u = 0.06 + i * 0.135;
    const x = lerp(A[0], B[0], u), y = lerp(A[1], B[1], u);
    const s = lerp(30, 9, u);
    c.save(); c.translate(x, y); c.rotate(Math.atan2(B[1] - A[1], B[0] - A[0]) + Math.PI / 2);
    tracePoly(c, [[0, -s], [s * 0.62, 0], [0, s], [-s * 0.62, 0]]);
    c.fillStyle = 'rgba(230,184,92,0.42)'; c.fill(); c.strokeStyle = 'rgba(125,78,36,0.7)'; c.lineWidth = 2; c.stroke();
    c.restore();
  }
  c.restore();
  // doorway light spill pooling down the carpet toward the viewer
  for (let i = 0; i < 5; i++) {
    const u = i / 4;
    hazeEllipse(c, lerp(1570, 1130, u), lerp(375, 865, u), lerp(150, 330, u), lerp(52, 105, u), lerp(0.20, 0.05, u));
  }
}

// ---------------- doorway + spirit attendant (upper-right) ----------------
function drawAttendant(c, t) {
  const bob = Math.sin(t * 0.62) * 1.6; // still, waiting; barely-there breath
  c.save(); c.translate(0, bob);
  // halo glow behind her (spirit in golden mist)
  const halo = c.createRadialGradient(1584, 225, 20, 1584, 225, 215);
  halo.addColorStop(0, 'rgba(255,244,196,0.55)'); halo.addColorStop(1, 'rgba(255,244,196,0)');
  c.fillStyle = halo; c.fillRect(1355, -10, 540, 470);
  // robe: sage-green, long straight fall to the threshold
  fillShape(c, [[1522, 374], [1532, 258], [1548, 192], [1584, 178], [1620, 192], [1636, 258], [1648, 374], [1584, 384]], P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[1620, 192], [1636, 258], [1648, 374], [1610, 378], [1606, 268]], P.sageDark, { stroke: null, smooth: true });
  fillShape(c, [[1552, 202], [1562, 190], [1570, 300], [1564, 374], [1526, 372], [1536, 262]], P.sageLight, { stroke: null, smooth: true, alpha: 0.75 });
  rimStroke(c, [[1648, 374], [1636, 258], [1620, 192]], 5, 0.85);
  // waist sash
  fillShape(c, [[1548, 282], [1622, 282], [1626, 302], [1544, 302]], P.sageDark, { lw: 3 });
  strokePts(c, [[1550, 292], [1622, 292]], 'rgba(230,184,92,0.65)', 3, { smooth: false });
  // sleeves converging to hands clasped at her waist-front (waiting, reverent)
  fillShape(c, [[1552, 206], [1544, 264], [1560, 302], [1579, 298], [1570, 240]], P.sageLight, { lw: 3, smooth: true });
  fillShape(c, [[1614, 206], [1624, 264], [1608, 302], [1589, 298], [1598, 240]], P.sageGreen, { lw: 3, smooth: true });
  ell(c, 1584, 302, 17, 13, '#f6d9b0', 1, 0, '#6b4a2a', 2.4); // clasped hands, below the sash line
  strokePts(c, [[1576, 296], [1578, 308]], 'rgba(120,70,36,0.6)', 2, { smooth: false });
  strokePts(c, [[1590, 296], [1592, 308]], 'rgba(120,70,36,0.6)', 2, { smooth: false });
  // neck + head: slight bow, downcast closed eyes
  fillShape(c, [[1573, 164], [1595, 164], [1597, 188], [1571, 188]], '#e8b98a', { stroke: '#6b4a2a', lw: 2 });
  const face = [[1556, 128], [1564, 108], [1584, 102], [1604, 110], [1612, 132], [1608, 156], [1596, 172], [1582, 176], [1566, 168], [1558, 150]];
  fillShape(c, face, '#f6d9b0', { stroke: '#6b4a2a', lw: 2.5, smooth: true });
  strokePts(c, [[1564, 132], [1574, 128], [1582, 133]], '#241a12', 4.5); // brows
  strokePts(c, [[1588, 133], [1598, 128], [1606, 132]], '#241a12', 4.5);
  strokePts(c, [[1566, 142], [1573, 147], [1580, 143]], '#3a2413', 3); // closed eyes (downcast)
  strokePts(c, [[1590, 143], [1597, 147], [1604, 142]], '#3a2413', 3);
  strokePts(c, [[1584, 146], [1582, 158]], 'rgba(160,96,52,0.7)', 2.4, { smooth: false });
  strokePts(c, [[1578, 166], [1584, 163], [1590, 166]], '#8a4f2c', 2.6); // small grieving mouth
  // hair: dark cap + bun, cream rim from the door glare
  fillShape(c, [[1552, 140], [1554, 112], [1572, 96], [1596, 96], [1612, 112], [1614, 142], [1602, 118], [1584, 110], [1568, 116], [1560, 130]], '#1d1a16', { stroke: '#0d0c0a', lw: 2.5, smooth: true });
  ell(c, 1604, 96, 17, 12, '#1d1a16', 1, 0.3, '#0d0d0a', 2.2);
  rimStroke(c, [[1612, 112], [1614, 142]], 4, 0.8);
  // golden mist pooling at her hem / on the threshold step
  const ma = 0.34 + 0.06 * Math.sin(t * 0.7);
  hazeEllipse(c, 1584, 368, 145, 40, ma);
  hazeEllipse(c, 1584, 360, 95, 24, ma * 0.75);
  c.restore();
}
function drawDoorway(c, t) {
  // stone steps descending from the threshold onto the carpet head
  fillShape(c, [[1396, 392], [1776, 362], [1792, 386], [1382, 418]], '#571f16', { lw: 3.5 });
  fillShape(c, [[1412, 362], [1760, 334], [1776, 362], [1396, 392]], '#6d2a1a', { lw: 3.5 });
  // dark outer frame
  fillShape(c, [[1422, 372], [1432, 66], [1752, 30], [1764, 340]], '#2e1f16', { lw: 4 });
  // blown-out parchment interior
  const g = c.createRadialGradient(1600, 165, 40, 1598, 175, 430);
  g.addColorStop(0, '#fffdf2'); g.addColorStop(0.45, '#fbf5d9'); g.addColorStop(1, '#e9c877');
  tracePoly(c, [[1456, 350], [1464, 92], [1728, 58], [1736, 324]]);
  c.fillStyle = g; c.fill();
  c.save(); tracePoly(c, [[1456, 350], [1464, 92], [1728, 58], [1736, 324]]); c.clip();
  // open door leaves at the inner edges (dark against the glare)
  fillShape(c, [[1464, 92], [1518, 85], [1520, 348], [1458, 352]], '#38220f', { alpha: 0.97 });
  fillShape(c, [[1678, 66], [1728, 58], [1736, 324], [1682, 332]], '#38220f', { alpha: 0.97 });
  for (const x of [1478, 1496, 1510]) strokePts(c, [[x, 92], [x + 2, 346]], 'rgba(20,10,4,0.45)', 2.5, { smooth: false });
  for (const x of [1694, 1712, 1724]) strokePts(c, [[x, 66], [x + 4, 326]], 'rgba(20,10,4,0.45)', 2.5, { smooth: false });
  // glare bloom spilling out of the opening
  hazeEllipse(c, 1598, 190, 215, 230, 0.24 + 0.04 * Math.sin(t * 0.55));
  c.restore();
  tracePoly(c, [[1456, 350], [1464, 92], [1728, 58], [1736, 324]]);
  c.strokeStyle = OLIVE; c.lineWidth = 3.5; c.stroke();
  // lintel beam + gold trim over the mouth of the door
  fillShape(c, [[1426, 70], [1748, 34], [1754, 62], [1434, 98]], '#3a2413', { lw: 3.5 });
  strokePts(c, [[1436, 96], [1752, 60]], P.goldBright, 3.5, { smooth: false, alpha: 0.8 });
  // attendant waits in the glare, on the threshold
  drawAttendant(c, t);
  // mist band drifting across the step mouth
  hazeEllipse(c, 1588, 356, 250, 46, 0.20 + 0.05 * Math.sin(t * 0.5 + 1.7));
}

// ---------------- shattered porcelain offering ----------------
function drawShard(c, x, y, s, rot, kind) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, 0.52); // fragments lie flat: foreshortened by the high angle
  ell(c, 3, 6, s * 0.55, s * 0.20, 'rgba(10,4,2,0.35)', 1, 0.4); // contact shadow
  if (kind === 1) {
    // curved bowl-rim piece
    c.beginPath(); c.arc(0, s * 0.5, s * 0.62, Math.PI * 1.08, Math.PI * 1.92); c.closePath();
    c.fillStyle = '#fdf6e0'; c.fill(); c.strokeStyle = OLIVE; c.lineWidth = 2.6; c.stroke();
    c.beginPath(); c.arc(0, s * 0.5, s * 0.62, Math.PI * 1.18, Math.PI * 1.82);
    c.strokeStyle = '#7fa8a0'; c.lineWidth = 3; c.stroke();
  } else if (kind === 2) {
    fillShape(c, [[-s * 0.5, 0], [0, -s * 0.42], [s * 0.5, s * 0.1], [s * 0.15, s * 0.4]], '#f6ecd2', { lw: 2.2, smooth: true });
    ell(c, 0, -2, s * 0.14, s * 0.09, '#8ecbc0', 0.85);
  } else {
    fillShape(c, [[-s * 0.62, s * 0.1], [-s * 0.2, -s * 0.5], [s * 0.45, -s * 0.34], [s * 0.62, s * 0.22], [s * 0.1, s * 0.48]], '#fdf6e0', { lw: 2.8, smooth: true });
    fillShape(c, [[-s * 0.2, -s * 0.5], [s * 0.45, -s * 0.34], [s * 0.3, -s * 0.02], [-s * 0.05, -s * 0.08]], '#cfe4da', { stroke: null, smooth: true });
    ell(c, -s * 0.08, s * 0.05, s * 0.10, s * 0.055, '#5d8a80', 0.75);
    strokePts(c, [[-s * 0.3, s * 0.22], [s * 0.05, s * 0.1], [s * 0.35, s * 0.26]], 'rgba(93,138,128,0.7)', 2.2);
    rimStroke(c, [[-s * 0.2, -s * 0.5], [s * 0.45, -s * 0.34]], 2.6, 0.65);
  }
  c.restore();
}
function drawOfferingDebris(c) {
  // overturned offering bowl + its spilt grain, beside the shard field (east of Linh)
  ell(c, 792, 958, 74, 18, 'rgba(10,4,2,0.4)', 1);
  c.save(); c.translate(792, 944); c.rotate(-0.18);
  c.beginPath(); c.ellipse(0, 0, 64, 46, 0, Math.PI, Math.PI * 2); c.closePath(); // overturned dome
  c.fillStyle = '#fdf6e0'; c.fill(); c.strokeStyle = OLIVE; c.lineWidth = 3.2; c.stroke();
  c.beginPath(); c.ellipse(0, -14, 52, 30, 0, Math.PI * 1.08, Math.PI * 1.92); // painted blue band following the dome
  c.strokeStyle = '#7fa8a0'; c.lineWidth = 4; c.stroke();
  c.beginPath(); c.ellipse(0, 2, 64, 17, 0, 0, Math.PI * 2); // mouth ellipse at the base rim
  c.fillStyle = '#2a1512'; c.fill(); c.strokeStyle = OLIVE; c.lineWidth = 3; c.stroke();
  c.beginPath(); c.ellipse(0, -2, 40, 9, 0, 0, Math.PI * 2);
  c.fillStyle = '#17100d'; c.fill();
  c.restore();
  // spilt rice/grain trail from the bowl toward Linh
  const grains = [[748, 962], [724, 972], [762, 978], [705, 982], [740, 992], [715, 1000], [685, 975], [672, 1002], [700, 1012]];
  for (const [x, y] of grains) ell(c, x, y, 5.5, 2.6, '#e9d28a', 0.95, (x + y) % 3);
  // a crushed incense stick pair in the shards
  strokePts(c, [[600, 905], [648, 928]], '#7d1a16', 4, { smooth: false });
  strokePts(c, [[596, 918], [640, 942]], '#a83226', 3.5, { smooth: false });
  for (const [x, y, s, r, k] of SHARDS) drawShard(c, x, y, s, r, k);
}

// ---------------- LINH kneeling (lower-left, tiny in the wide) ----------------
function drawLinh(c, t) {
  const breathe = Math.sin(t * 1.05) * 1.8; // slow grief breath, shoulders only
  c.save();
  // contact shadow + pooled robe on the carpet
  ell(c, 488, 936, 205, 42, 'rgba(12,4,2,0.45)', 1);
  fillShape(c, [[300, 930], [340, 872], [438, 848], [552, 852], [632, 884], [656, 936], [568, 970], [418, 978], [328, 956]], P.crimsonDark, { lw: 4, smooth: true });
  fillShape(c, [[340, 872], [438, 848], [552, 852], [632, 884], [610, 916], [460, 924], [362, 912]], P.crimson, { stroke: null, smooth: true });
  ell(c, 438, 894, 54, 24, '#641616', 0.85); // knee mounds under the robe
  ell(c, 548, 894, 54, 24, '#641616', 0.85);
  // robe-pool folds radiating from the knees
  strokePts(c, [[420, 862], [392, 922], [380, 948]], 'rgba(30,8,6,0.55)', 4.5);
  strokePts(c, [[486, 858], [482, 928]], 'rgba(30,8,6,0.5)', 4.5);
  strokePts(c, [[552, 864], [578, 930], [592, 952]], 'rgba(30,8,6,0.55)', 4.5);
  strokePts(c, [[342, 916], [386, 902]], 'rgba(255,200,160,0.20)', 4);
  rimStroke(c, [[632, 884], [656, 936], [568, 970]], 5, 0.55);
  // left hand planted on the robe pool beside her knee (supporting the bow)
  // (sleeve drawn with the torso below; hand here so the pool edge stays under it)
  c.save(); c.translate(0, breathe);
  // back hair mass (bun + fall to the shoulders), drawn before torso
  fillShape(c, [[428, 648], [414, 542], [436, 478], [486, 450], [540, 458], [566, 502], [572, 596], [556, 652], [488, 664]], '#15161c', { stroke: '#0b0b0c', lw: 3.5, smooth: true });
  rimStroke(c, [[542, 472], [564, 512], [568, 562]], 4.5, 0.8);
  // torso robe, leaning slightly forward toward the doorway (right)
  fillShape(c, [[448, 850], [440, 725], [458, 640], [512, 610], [560, 626], [584, 720], [578, 848], [512, 860]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[512, 610], [560, 626], [584, 720], [578, 848], [548, 852], [546, 695]], '#641616', { stroke: null, smooth: true });
  // inner robe + cream collar V
  fillShape(c, [[472, 612], [532, 610], [518, 712], [502, 728], [486, 710]], '#7a1a1a', { lw: 3 });
  fillShape(c, [[482, 618], [524, 616], [510, 702], [502, 714], [494, 700]], '#f3e2b8', { lw: 3 });
  // gold waist band with Đông Sơn meander
  fillShape(c, [[448, 782], [578, 782], [578, 816], [446, 816]], P.gold, { lw: 3 });
  c.save(); tracePoly(c, [[448, 782], [578, 782], [578, 816], [446, 816]]); c.clip();
  drawMeanderBand(c, 458, 786, 112, 26, '#6e4519', 3); c.restore();
  // robe fold lines below the belt
  strokePts(c, [[480, 820], [476, 852]], 'rgba(40,14,10,0.5)', 4, { smooth: false });
  strokePts(c, [[546, 818], [554, 850]], 'rgba(40,14,10,0.5)', 4, { smooth: false });
  // left arm: wide sleeve down to the planted hand
  fillShape(c, [[458, 644], [424, 706], [414, 800], [398, 866], [444, 888], [466, 806], [474, 712]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[458, 644], [442, 700], [448, 802], [444, 888], [466, 806], [474, 712]], '#641616', { stroke: null, smooth: true });
  // right arm: sleeve bent in, hand pressed flat to her chest
  fillShape(c, [[556, 634], [592, 702], [578, 770], [544, 778], [532, 712], [534, 652]], P.crimsonBright, { lw: 4, smooth: true });
  rimStroke(c, [[556, 634], [592, 702]], 5.5, 0.85);
  // hand pressed to chest: palm flat, fingers together pointing up-left over the robe
  fillShape(c, [[498, 744], [490, 704], [498, 672], [516, 660], [534, 666], [542, 698], [540, 742], [516, 750]], '#f1bb86', { stroke: '#6b4a2a', lw: 3, smooth: true });
  strokePts(c, [[510, 672], [512, 716]], 'rgba(120,70,36,0.6)', 2.8, { smooth: false });
  strokePts(c, [[524, 670], [526, 714]], 'rgba(120,70,36,0.6)', 2.8, { smooth: false });
  strokePts(c, [[536, 680], [537, 718]], 'rgba(120,70,36,0.5)', 2.6, { smooth: false });
  // planted left hand, fingers spread on the robe pool
  c.save(); c.translate(418, 880); c.rotate(-0.25);
  for (let i = 0; i < 4; i++) {
    const a = -0.5 + i * 0.34;
    c.save(); c.rotate(a); ell(c, 0, -20, 5.5, 19, '#f1bb86', 1, 0, '#6b4a2a', 2.2); c.restore();
  }
  ell(c, 0, 0, 19, 14, '#f1bb86', 1, 0, '#6b4a2a', 2.6);
  c.restore();
  // neck (short shadow sliver under the chin) + HEAD bowed, eyes shut
  fillShape(c, [[490, 600], [516, 598], [518, 626], [488, 628]], P.skinMid, { stroke: '#6b4a2a', lw: 2.2 });
  fillShape(c, [[490, 600], [516, 598], [517, 612], [489, 614]], P.skinShadow, { stroke: null });
  fillShape(c, [[478, 616], [528, 613], [532, 642], [474, 645]], P.crimsonBright, { lw: 3 }); // collar band covers the neck base
  strokePts(c, [[480, 624], [530, 621]], P.gold, 3.5, { smooth: false });
  const face = [[452, 532], [463, 495], [496, 485], [524, 499], [537, 530], [533, 570], [519, 600], [498, 617], [476, 612], [458, 596], [449, 565]];
  fillShape(c, face, '#f1bb86', { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[514, 492], [536, 528], [534, 568], [522, 596], [506, 606], [518, 548]], 'rgba(184,106,66,0.45)', { stroke: null, smooth: true });
  ell(c, 524, 596, 16, 9, 'rgba(184,106,66,0.3)', 1, -0.3);
  c.restore();
  // ear peeking from hair (camera side)
  ell(c, 452, 552, 9, 13, '#e8a878', 1, 0.1, '#6b4a2a', 2.2);
  // somber brows: inner ends raised
  strokePts(c, [[459, 537], [471, 530], [483, 536]], '#1c1713', 6); // far brow, compressed
  strokePts(c, [[497, 535], [513, 528], [527, 535]], '#1c1713', 6.5);
  // eyes shut: gentle downward lash curves + a tear track from the near eye
  strokePts(c, [[461, 549], [470, 555], [481, 550]], '#241209', 4.5); // far shut eye, compressed
  strokePts(c, [[499, 550], [513, 558], [526, 550]], '#241209', 5);
  strokePts(c, [[522, 560], [527, 580], [524, 596]], 'rgba(170,214,205,0.75)', 3.2);
  strokePts(c, [[500, 553], [498, 576], [504, 582]], 'rgba(160,96,52,0.65)', 2.8, { smooth: false }); // nose, shifted to the near side
  strokePts(c, [[490, 601], [503, 596], [516, 601]], '#7d3327', 3.6); // small frowning mouth, under the near eye
  // front hair: hairline sweep, pointed side locks to the chin, topknot bun with gold pin
  fillShape(c, [[446, 542], [448, 498], [472, 472], [506, 466], [532, 482], [542, 518], [536, 548], [526, 512], [512, 494], [488, 490], [466, 500], [456, 524]], '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  fillShape(c, [[448, 538], [462, 552], [458, 612], [450, 640], [444, 606], [444, 562]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  fillShape(c, [[530, 540], [542, 560], [540, 622], [532, 646], [526, 606], [526, 564]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  rimStroke(c, [[532, 482], [542, 518], [536, 548]], 3, 0.45);
  ell(c, 486, 456, 21, 15, '#15161c', 1, 0.25, '#0b0b0c', 2.8);
  c.restore(); // breathe
  c.restore();
}

// ---------------- foreground DOF silhouettes ----------------
function drawForeground(c) {
  // blurred near pillar, far left (rack-focus plane, ref #10 homage)
  drawBlurredLayer(c, 11, () => {
    fillShape(c, [[-30, -30], [148, -30], [118, 1110], [-30, 1110]], '#221812', { stroke: null });
    fillShape(c, [[-30, 96], [140, 88], [138, 150], [-30, 158]], '#33241a', { stroke: null });
    strokePts(c, [[146, -20], [118, 1100]], 'rgba(255,249,234,0.30)', 5, { smooth: false });
  });
  // blurred near pillar sliver, far right edge
  drawBlurredLayer(c, 9, () => {
    fillShape(c, [[1852, -30], [1950, -30], [1950, 1110], [1882, 1110]], '#221812', { stroke: null });
    strokePts(c, [[1856, -10], [1886, 1100]], 'rgba(255,249,234,0.22)', 4.5, { smooth: false });
  });
  // blurred foreground offering-table mass, bottom-right corner
  drawBlurredLayer(c, 15, () => {
    fillShape(c, [[1560, 1110], [1610, 936], [1950, 902], [1950, 1110]], '#1c110a', { stroke: null });
    fillShape(c, [[1610, 936], [1950, 902], [1950, 938], [1632, 972]], '#2b1b10', { stroke: null });
    ell(c, 1785, 918, 52, 20, '#2b1b10', 1, -0.06); // bowl silhouette on the table edge
  });
}

// ---------------- frame ----------------
function drawScene(c, t) {
  drawHall(c);
  drawCarpet(c);
  drawDoorway(c, t);
  drawOfferingDebris(c);
  drawLinh(c, t);
  for (const [x, y, s, r, k] of SHARDS_FRONT) drawShard(c, x, y, s, r, k);
  // dust motes drifting in the doorway light (deterministic function of t)
  for (const d of dust) {
    const dx = Math.sin(t * d.sp + d.ph) * 14, dy = Math.cos(t * d.sp * 0.7 + d.ph) * 9 - (t % 12) * 0.6;
    ell(c, d.x + dx, d.y + dy, d.r, d.r, '#fff3c8', 0.16 + 0.12 * Math.sin(t * 1.3 + d.ph));
  }
  drawForeground(c);
  // somber vignette
  const vg = c.createRadialGradient(960, 540, 600, 960, 540, 1380);
  vg.addColorStop(0, 'rgba(16,6,4,0)'); vg.addColorStop(1, 'rgba(16,6,4,0.34)');
  c.fillStyle = vg; c.fillRect(0, 0, W, H);
}

window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = '#0b0b0c'; ctx.fillRect(0, 0, W, H);
  // slow somber push-in 1.00 -> 1.08 across the revealed wide (1.2-6.0s)
  const push = 1.0 + 0.08 * easeInOutCubic(clamp((tt - 1.2) / 4.8, 0, 1));
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(push, push); ctx.translate(-W / 2, -H / 2);
  drawScene(ctx, tt);
  ctx.restore();
  // act-break: pitch black 0.0-~0.35s, gentle fade-in completing at 1.2s
  const exposure = ss(0.35, 1.2, tt);
  if (exposure < 0.999) { ctx.fillStyle = `rgba(0,0,0,${(1 - exposure).toFixed(3)})`; ctx.fillRect(0, 0, W, H); }
  // corner badge on every drama frame; omitted while the frame is still the black act-break
  if (tt >= 1.2) drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
