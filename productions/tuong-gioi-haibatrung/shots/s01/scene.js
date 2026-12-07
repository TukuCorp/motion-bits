// hbt-s01 "Khai Màn & Bản Đồ Tưởng Giới" — Hai Bà Trưng flat-vector motion comic pilot.
// 1920x1080, 24 fps, 6.0 s. Deterministic: randomness is seeded at init only;
// window.renderAt(t) is a pure function of t (no Math.random anywhere below init).
// 0.0-2.8 hero poster (Linh + Cuội) -> 2.8-3.8 diagonal pattern-wipe -> 3.8-6.0 infographic map.
import {
  PALETTE as P, mulberry32, clamp, lerp, easeInOutCubic,
  createMapPatterns, drawMeanderBand, drawCornerBadge,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const SERIF = '"Times New Roman","Georgia","Times",serif'; // Georgia lacks Ề/Ắ/Ồ glyphs (rev1 diacritic splits); Times covers them
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const PAT = createMapPatterns(ctx);

// ---------------- generic path helpers ----------------
function traceSmooth(c, pts, close = true) {
  const n = pts.length; c.beginPath();
  if (!close) {
    c.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < n - 1; i++) {
      c.quadraticCurveTo(pts[i][0], pts[i][1], (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2);
    }
    c.lineTo(pts[n - 1][0], pts[n - 1][1]); return;
  }
  for (let i = 0; i < n; i++) {
    const p = pts[i], q = pts[(i + 1) % n];
    if (i === 0) c.moveTo((p[0] + pts[n - 1][0]) / 2, (p[1] + pts[n - 1][1]) / 2);
    if (close || i < n - 2) c.quadraticCurveTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2);
  }
  if (!close) c.lineTo(pts[n - 1][0], pts[n - 1][1]); else c.closePath();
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
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = cap; c.lineJoin = 'round';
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
function hazeBand(c, x, y, w, hgt, alpha) {
  c.save(); c.translate(x, y); c.scale(1, hgt / w);
  const g = c.createRadialGradient(0, 0, w * 0.1, 0, 0, w);
  g.addColorStop(0, `rgba(251,238,196,${alpha})`); g.addColorStop(1, 'rgba(251,238,196,0)');
  c.fillStyle = g; c.fillRect(-w, -w, w * 2, w * 2); c.restore();
}
function label(c, txt, x, y, { size = 36, color = P.parchment, shadow = 'rgba(20,12,6,0.55)', align = 'center', alpha = 1, spacing = '0px', weight = 700 } = {}) {
  // NFC-normalize every label and NEVER apply canvas letterSpacing: Chrome splits
  // Vietnamese vowel+tone clusters under letter-spacing (seen on MỎ/ẮC/HỒ in rev1).
  txt = String(txt).normalize('NFC');
  c.save(); c.globalAlpha = alpha; c.font = `${weight} ${size}px ${SERIF}`;
  c.textAlign = align; c.textBaseline = 'middle';
  try { c.letterSpacing = '0px'; } catch (e) { /* older canvas */ }
  c.fillStyle = shadow; c.fillText(txt, x + 2, y + 2.5);
  c.fillStyle = color; c.fillText(txt, x, y);
  c.globalAlpha = alpha * 0.3; c.fillStyle = '#ffffff'; c.fillText(txt, x - 1, y - 1.5);
  c.restore();
}
function catmullSample(pts, perSeg) {
  const out = [];
  const ext = [pts[0], ...pts, pts[pts.length - 1]];
  for (let i = 1; i < ext.length - 2; i++) {
    const p0 = ext[i - 1], p1 = ext[i], p2 = ext[i + 1], p3 = ext[i + 2];
    for (let j = 0; j < perSeg; j++) {
      const u = j / perSeg, u2 = u * u, u3 = u2 * u;
      out.push([
        0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3),
        0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)]);
    }
  }
  out.push(pts[pts.length - 1]); return out;
}

// ---------------- seeded init detail ----------------
const crowd = [];
{
  const rng = mulberry32(120702);
  for (let i = 0; i < 38; i++) crowd.push({ x: rng() * 1940 - 10, y: 918 + rng() * 40, r: 21 + rng() * 13, spear: rng() > 0.5, lean: (rng() - 0.5) * 10 });
}
const hillHatch = [];
{
  const rng = mulberry32(3311);
  for (let i = 0; i < 60; i++) hillHatch.push({ x: 245 + rng() * 260, y: 335 + rng() * 155, a: -0.55 + rng() * 0.45, l: 12 + rng() * 22, al: 0.10 + rng() * 0.16 });
}
const canopyDots = [];
{
  const rng = mulberry32(907);
  for (let i = 0; i < 40; i++) canopyDots.push({ x: 990 + rng() * 240, y: 140 + rng() * 160, r: 3 + rng() * 7, ph: rng() * 6 });
}

// ---------------- shared character bits ----------------
function drawEye(c, ex, ey, ew, eh, gazeDx, iris = '#33200f') {
  c.save();
  const almond = [[ex - ew, ey], [ex - ew * 0.3, ey - eh], [ex + ew * 0.55, ey - eh * 0.7], [ex + ew, ey], [ex + ew * 0.35, ey + eh * 0.8], [ex - ew * 0.42, ey + eh * 0.8]];
  traceSmooth(c, almond);
  c.fillStyle = '#fff9ea'; c.fill(); c.strokeStyle = 'rgba(30,20,10,0.8)'; c.lineWidth = 2; c.stroke();
  // iris clipped inside the almond, top tucked under the lash line
  c.save(); traceSmooth(c, almond); c.clip();
  ell(c, ex + gazeDx, ey - eh * 0.3, ew * 0.38, eh * 1.18, iris, 1);
  ell(c, ex + gazeDx - ew * 0.14, ey - eh * 0.62, 3.4, 3.4, '#ffffff', 0.95);
  c.restore();
  c.beginPath(); c.moveTo(ex - ew - 2, ey - 1);
  c.quadraticCurveTo(ex, ey - eh * 1.6, ex + ew + 3, ey - eh * 0.4);
  c.strokeStyle = '#17110a'; c.lineWidth = 4.5; c.lineCap = 'round'; c.stroke();
  // eyelid crease above the eye
  c.beginPath(); c.moveTo(ex - ew * 0.82, ey - eh * 1.75);
  c.quadraticCurveTo(ex, ey - eh * 2.3, ex + ew * 0.82, ey - eh * 1.6);
  c.strokeStyle = 'rgba(146,84,44,0.55)'; c.lineWidth = 2.2; c.stroke();
  c.beginPath(); c.moveTo(ex - ew * 0.65, ey + eh * 1.35);
  c.quadraticCurveTo(ex, ey + eh * 1.8, ex + ew * 0.65, ey + eh * 1.1);
  c.strokeStyle = 'rgba(146,84,44,0.45)'; c.lineWidth = 2; c.stroke();
  c.restore();
}
function brow(c, x1, y1, x2, y2, x3, y3, w = 8, col = '#1c1713') {
  // tapered kite-shaped brow (thick in the middle, pointed ends) — no pill strokes
  fillShape(c, [[x1, y1], [x2, y2 - w * 0.62], [x3, y3], [x2, y2 + w * 0.52]], col, { stroke: null, smooth: true });
}
function drawOpenHand(c, x, y, s, rot) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  const fingers = [[-22, 38, -0.1], [-7, 46, -0.03], [8, 44, 0.04], [22, 36, 0.11]];
  for (const [fx, len, fr] of fingers) {
    c.save(); c.translate(fx, -10); c.rotate(fr);
    ell(c, 0, -len / 2 + 10, 9, len / 2, P.skinLight, 1, 0, '#6b4a2a', 2.3); c.restore();
  }
  c.save(); c.translate(30, 6); c.rotate(0.95); ell(c, 0, -13, 8, 17, P.skinLight, 1, 0, '#6b4a2a', 2.3); c.restore();
  fillShape(c, [[-32, -12], [24, -20], [38, 6], [24, 40], [-16, 44], [-36, 14]], P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  fillShape(c, [[-30, -10], [-6, -16], [-8, 20], [-28, 12]], 'rgba(225,148,99,0.6)', { stroke: null, smooth: true });
  strokePts(c, [[-16, 8], [4, 16], [24, 10]], 'rgba(120,70,36,0.5)', 2.4, { smooth: false });
  c.restore();
}

// ---------------- POSTER background ----------------
function drawPosterBg(c, t) {
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#f6d47e'); g.addColorStop(0.38, '#dd8a3c'); g.addColorStop(0.68, '#a83a20'); g.addColorStop(1, '#571f16');
  c.fillStyle = g; c.fillRect(-260, -160, W + 520, H + 320);
  const sun = c.createRadialGradient(730, 395, 60, 730, 395, 740);
  sun.addColorStop(0, 'rgba(255,242,185,0.7)'); sun.addColorStop(0.45, 'rgba(246,200,105,0.26)'); sun.addColorStop(1, 'rgba(246,200,105,0)');
  c.fillStyle = sun; c.fillRect(-260, -260, 2200, 1500);
  fillShape(c, [[-260, 770], [180, 645], [520, 705], [900, 625], [1280, 695], [1700, 645], [2200, 745], [2200, 1080], [960, 1080], [-260, 1080]], '#7d3b22', { stroke: null, smooth: true, alpha: 0.65 });
  fillShape(c, [[-260, 815], [300, 730], [820, 772], [1320, 735], [1820, 778], [2200, 750], [2200, 1080], [960, 1080], [-260, 1080]], '#8c3a20', { stroke: null, smooth: true, alpha: 0.45 });
  const banner = (x, y0, y1, col, ph, al = 0.82) => {
    const sw = Math.sin(t * 0.9 + ph) * 10;
    strokePts(c, [[x, y0 - 40], [x, y1 + 30]], '#3a2413', 7, { smooth: false });
    fillShape(c, [[x + 4, y0], [x + 92, y0 + 4 + sw * 0.3], [x + 84, y1 + sw], [x + 46, y1 - 26 + sw], [x + 6, y1 + sw * 0.6]], col, { stroke: OLIVE, lw: 2.5, alpha: al });
    c.save(); c.globalAlpha = al * 0.9; c.strokeStyle = P.goldBright; c.lineWidth = 3;
    c.beginPath(); c.arc(x + 48, y0 + 62, 17, 0, Math.PI * 2); c.stroke(); c.restore();
  };
  banner(1175, 290, 640, '#7c3b2e', 0);
  banner(1745, 250, 560, '#3f5c3a', 2.1, 0.65);
  // banyan mass right
  strokePts(c, [[1810, -40], [1760, 300], [1705, 620], [1690, 900]], '#2e4632', 44, { alpha: 0.85 });
  strokePts(c, [[1760, 180], [1580, 90], [1400, 60]], '#2e4632', 20, { alpha: 0.8 });
  strokePts(c, [[1740, 260], [1560, 200]], '#334f38', 13, { alpha: 0.75 });
  for (let i = 0; i < 9; i++) {
    const x0 = 1420 + i * 52, len = 240 + ((i * 67) % 220), sway = Math.sin(t * 0.7 + i * 1.3) * 9;
    strokePts(c, [[x0, 60 + (i % 3) * 30], [x0 - 18 + sway * 0.4, 60 + len * 0.55], [x0 - 8 + sway, 60 + len]], 'rgba(46,70,50,0.7)', 5.5);
  }
  for (const [x, y, r] of [[1500, 40, 210], [1720, 70, 230], [1920, 50, 240], [1640, -40, 220]]) ell(c, x, y, r, r * 0.62, '#3c5c3c', 0.9, 0, OLIVE, 3);
  ell(c, 1680, 95, 150, 80, '#4d7347', 0.8);
  // distant crowd figures first, then the crowd mass over their lower bodies
  for (const f of crowd) {
    c.save(); c.globalAlpha = 0.8; c.translate(f.x, f.y);
    if (f.spear) strokePts(c, [[f.r * 0.7, 6], [f.r * 0.7 + f.lean, -118]], '#2c1c10', 3.5, { smooth: false });
    ell(c, 0, 0, f.r * 0.82, f.r, '#43301a', 1);
    c.restore();
  }
  fillShape(c, [[-40, 962], [240, 920], [560, 950], [880, 924], [1200, 954], [1520, 928], [1840, 952], [1960, 940], [1960, 1085], [960, 1085], [-40, 1085]], 'rgba(56,36,19,0.52)', { stroke: null, smooth: true });
  hazeBand(c, 520, 800, 760, 120, 0.18);
  hazeBand(c, 1480, 875, 820, 130, 0.15);
  hazeBand(c, 960, 665, 1100, 90, 0.12);
}

// ---------------- LINH (left-center hero) ----------------
function drawShell(c, t) {
  const cx = 415, cy = 378, glow = 0.75 + 0.25 * Math.sin(t * 2.4); // held at shoulder height, rev2
  const rg = c.createRadialGradient(cx, cy, 20, cx, cy, 250 * glow);
  rg.addColorStop(0, 'rgba(255,238,170,0.8)'); rg.addColorStop(0.55, 'rgba(240,190,90,0.28)'); rg.addColorStop(1, 'rgba(240,190,90,0)');
  c.fillStyle = rg; c.fillRect(cx - 270, cy - 270, 540, 540);
  c.save();
  c.beginPath(); c.ellipse(cx, cy, 124, 114, -0.06, 0, Math.PI * 2); c.clip();
  c.fillStyle = '#a86f36'; c.fillRect(cx - 140, cy - 130, 280, 260);
  fillShape(c, [[cx - 124, cy - 28], [cx - 62, cy - 108], [cx + 8, cy - 98], [cx + 2, cy - 26], [cx - 58, cy - 4]], '#c08a44', { stroke: OLIVE, lw: 3 });
  fillShape(c, [[cx + 8, cy - 98], [cx + 82, cy - 82], [cx + 118, cy - 24], [cx + 58, cy + 6], [cx + 2, cy - 26]], '#9c6a30', { stroke: OLIVE, lw: 3 });
  fillShape(c, [[cx - 58, cy - 4], [cx + 2, cy - 26], [cx + 58, cy + 6], [cx + 44, cy + 56], [cx - 44, cy + 56]], '#b97b47', { stroke: OLIVE, lw: 3 });
  fillShape(c, [[cx - 110, cy + 26], [cx - 44, cy + 56], [cx + 44, cy + 56], [cx + 92, cy + 32], [cx + 66, cy + 104], [cx - 66, cy + 104]], '#a8763a', { stroke: OLIVE, lw: 3 });
  ell(c, cx - 54, cy - 60, 48, 24, 'rgba(255,240,190,0.20)', 1, -0.4);
  c.save(); c.globalAlpha = 0.5 + 0.4 * glow; c.strokeStyle = '#ffe9a8'; c.lineWidth = 4; c.lineCap = 'round';
  c.beginPath(); c.moveTo(cx - 18, cy - 76); c.lineTo(cx - 30, cy - 34); c.stroke();
  c.beginPath(); c.moveTo(cx - 30, cy - 34); c.lineTo(cx - 4, cy - 6); c.stroke();
  c.restore();
  c.save(); c.strokeStyle = 'rgba(110,69,25,0.8)'; c.lineWidth = 3;
  c.beginPath(); c.arc(cx + 2, cy + 18, 14, 0, Math.PI * 1.7); c.stroke();
  c.beginPath(); c.arc(cx + 2, cy + 18, 6.5, Math.PI * 0.5, Math.PI * 2.2); c.stroke(); c.restore();
  c.restore();
  c.beginPath(); c.ellipse(cx, cy, 124, 114, -0.06, 0, Math.PI * 2);
  c.strokeStyle = OLIVE; c.lineWidth = 5; c.stroke();
  c.save(); c.strokeStyle = 'rgba(255,249,234,0.8)'; c.lineWidth = 4.5;
  c.beginPath(); c.ellipse(cx, cy, 119, 109, -0.06, Math.PI * 1.08, Math.PI * 1.58); c.stroke(); c.restore();
  for (let i = 0; i < 9; i++) {
    const a = Math.PI * (0.1 + i * 0.1);
    strokePts(c, [[cx + Math.cos(a) * 108, cy + Math.sin(a) * 99], [cx + Math.cos(a) * 122, cy + Math.sin(a) * 112]], '#6e4519', 4, { smooth: false });
  }
}
function drawLinh(c, t) {
  const breathe = Math.sin(t * 1.3) * 2;
  c.save(); c.translate(0, breathe);
  c.translate(720, 1080); c.rotate(0.024); c.translate(-720, -1080); // lean into the dynamic 3/4 angle
  // cloak (straight crop at the bottom edge)
  fillShape(c, [[468, 1085], [480, 800], [522, 640], [612, 562], [822, 558], [932, 632], [968, 825], [972, 1085], [720, 1085]], P.crimsonDark, { lw: 4, smooth: true });
  rimStroke(c, [[932, 632], [968, 825]], 6.5, 0.85);
  // back hair first (neck + torso will cover its centre bottom)
  fillShape(c, [[596, 532], [582, 365], [606, 256], [666, 206], [762, 204], [822, 256], [844, 355], [838, 505], [800, 548], [720, 558], [648, 552], [612, 548]], '#15161c', { stroke: '#0b0b0c', lw: 3.5, smooth: true });
  // neck over the back hair
  fillShape(c, [[676, 458], [748, 456], [758, 562], [666, 565]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  fillShape(c, [[676, 458], [748, 456], [752, 500], [672, 504]], P.skinShadow, { stroke: null });
  // bent raised arm (viewer left): forearm upright, shell held at shoulder height beside the head
  fillShape(c, [[560, 620], [440, 712], [392, 614], [386, 512], [382, 478], [442, 470], [462, 580], [520, 642]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[462, 580], [442, 470], [425, 478], [440, 600], [480, 660], [520, 642]], '#641616', { stroke: null, smooth: true });
  rimStroke(c, [[386, 512], [392, 614], [440, 712]], 6, 0.9);
  // wrist skin + gold cuff band on the upright forearm (shell drawn over the wrist top later)
  fillShape(c, [[384, 492], [440, 486], [438, 468], [388, 472]], P.skinLight, { lw: 2.5 });
  fillShape(c, [[380, 560], [458, 548], [462, 584], [384, 596]], P.gold, { lw: 3 });
  // torso robe
  fillShape(c, [[528, 1085], [545, 795], [602, 628], [682, 578], [802, 576], [884, 638], [922, 805], [928, 1085], [728, 1085]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[802, 576], [884, 638], [922, 805], [928, 1085], [845, 1085], [838, 800], [828, 650]], '#641616', { stroke: null, smooth: true });
  fillShape(c, [[664, 582], [766, 578], [736, 678], [712, 702], [690, 678]], '#f3e2b8', { lw: 3 });
  fillShape(c, [[646, 575], [714, 568], [714, 650], [676, 660], [654, 612]], P.crimsonBright, { lw: 3 });
  fillShape(c, [[784, 572], [716, 566], [716, 650], [754, 660], [776, 610]], P.crimsonBright, { lw: 3 });
  // sloped collar band flowing into the shoulders (leaves a natural neck shadow under the chin)
  fillShape(c, [[650, 494], [770, 492], [838, 598], [712, 618], [592, 600]], P.crimsonBright, { lw: 3 });
  strokePts(c, [[656, 504], [764, 502]], P.gold, 4, { smooth: false });
  // angular gold breastplate, shallow bottom edge (no tongue point)
  const plate = [[602, 652], [826, 652], [848, 770], [836, 896], [770, 918], [714, 926], [660, 916], [596, 888], [578, 766]];
  fillShape(c, plate, P.gold, { lw: 4.5 });
  fillShape(c, [[602, 652], [714, 652], [714, 926], [660, 916], [596, 888], [578, 766]], '#c98f45', { stroke: null });
  fillShape(c, [[826, 652], [714, 652], [714, 926], [770, 918], [836, 896], [848, 770]], '#8a5a28', { stroke: null });
  c.save(); tracePoly(c, plate); c.clip();
  drawMeanderBand(c, 600, 758, 230, 44, '#6e4519', 5);
  c.restore();
  strokePts(c, [[596, 724], [838, 724]], OLIVE, 3.5, { smooth: false });
  strokePts(c, [[610, 876], [822, 876]], OLIVE, 3, { smooth: false });
  strokePts(c, [[714, 660], [714, 918]], 'rgba(26,24,12,0.5)', 3, { smooth: false });
  for (const [sx, sy] of [[658, 845], [774, 845]]) {
    c.save(); c.strokeStyle = '#6e4519'; c.lineWidth = 3.5;
    c.beginPath(); c.arc(sx, sy, 17, 0, Math.PI * 1.7); c.stroke();
    c.beginPath(); c.arc(sx, sy, 8.5, Math.PI * 0.4, Math.PI * 2.1); c.stroke(); c.restore();
  }
  for (const [rx, ry] of [[620, 700], [808, 700]]) ell(c, rx, ry, 5.5, 5.5, '#5d3a14', 1);
  // robe folds below the plate
  strokePts(c, [[630, 950], [622, 1085]], 'rgba(40,14,10,0.55)', 5, { smooth: false });
  strokePts(c, [[800, 945], [810, 1085]], 'rgba(40,14,10,0.55)', 5, { smooth: false });
  strokePts(c, [[715, 955], [716, 1085]], 'rgba(232,120,90,0.35)', 4, { smooth: false });
  // pauldrons: three tapered bands following the shoulder slope
  const pauldron = (bands) => { for (const [pts, col] of bands) fillShape(c, pts, col, { lw: 3.5 }); };
  pauldron([
    [[[518, 642], [658, 588], [664, 630], [532, 688]], P.goldBright],
    [[[530, 680], [662, 626], [666, 666], [546, 724]], P.gold],
    [[[550, 718], [660, 664], [662, 700], [566, 754]], '#a86f36'],
  ]);
  pauldron([
    [[[776, 590], [908, 624], [902, 668], [772, 640]], P.goldBright],
    [[[776, 636], [904, 666], [898, 706], [772, 682]], P.gold],
    [[[776, 678], [898, 704], [892, 740], [776, 722]], '#a86f36'],
  ]);
  rimStroke(c, [[518, 642], [658, 588]], 7, 0.95);
  rimStroke(c, [[776, 590], [908, 624]], 7, 0.95);
  rimStroke(c, [[518, 642], [532, 688], [550, 718]], 5, 0.8);
  rimStroke(c, [[908, 624], [902, 668], [892, 740]], 5, 0.8);
  // lowered right arm + open palm
  fillShape(c, [[858, 698], [948, 762], [1006, 878], [976, 928], [904, 852], [846, 762]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[858, 698], [902, 728], [946, 830], [912, 852], [864, 772]], '#641616', { stroke: null, smooth: true });
  fillShape(c, [[948, 856], [1012, 858], [1018, 902], [954, 906]], P.gold, { lw: 3 });
  drawOpenHand(c, 996, 936, 1.0, -0.55);
  // HEAD: 3/4 turn to her left — sleek tapered jaw (chin right of centre), far eye compressed
  const face = [[632, 314], [648, 258], [702, 240], [762, 254], [796, 298], [803, 378], [790, 434], [762, 462], [728, 473], [692, 465], [655, 438], [632, 402], [625, 362]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[762, 252], [796, 298], [803, 378], [790, 434], [758, 460], [776, 368], [772, 298]], 'rgba(184,106,66,0.5)', { stroke: null, smooth: true });
  ell(c, 764, 444, 28, 15, 'rgba(184,106,66,0.3)', 1, -0.2);
  c.restore();
  strokePts(c, [[655, 334], [681, 325], [703, 340]], '#1c1713', 9);
  strokePts(c, [[741, 340], [765, 324], [791, 333]], '#1c1713', 9.5);
  strokePts(c, [[724, 342], [725, 358]], 'rgba(90,50,25,0.7)', 3.5, { smooth: false });
  drawEye(c, 682, 367, 28, 11, 2);
  drawEye(c, 766, 367, 33, 12.5, 2);
  strokePts(c, [[724, 374], [716, 414]], 'rgba(160,96,52,0.75)', 3.5, { smooth: false });
  fillShape(c, [[705, 421], [722, 428], [733, 419], [724, 410]], 'rgba(184,106,66,0.5)', { stroke: null, smooth: true });
  strokePts(c, [[707, 423], [722, 429], [732, 421]], '#8a4f2c', 3.2);
  ell(c, 714, 425, 3.6, 2.6, '#5d3319', 0.9);
  fillShape(c, [[710, 437], [742, 437], [733, 445], [719, 445]], 'rgba(201,123,82,0.8)', { stroke: null, smooth: true });
  strokePts(c, [[700, 434], [726, 439], [752, 433]], '#7d3327', 4.5);
  // front hair: hairline sweep, three fringe tips, pointed locks
  fillShape(c, [[620, 338], [624, 260], [662, 222], [728, 210], [786, 232], [813, 278], [814, 340], [792, 296], [776, 256], [728, 241], [680, 248], [646, 276], [632, 316]], '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  fillShape(c, [[622, 332], [641, 354], [637, 438], [629, 476], [619, 442], [619, 362]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  fillShape(c, [[801, 332], [822, 360], [819, 452], [808, 484], [796, 442], [796, 368]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  rimStroke(c, [[822, 256], [844, 355], [838, 505]], 7, 0.95);
  // shell + fingers wrapping its lower rim
  drawShell(c, t);
  for (let i = 0; i < 4; i++) {
    const a = Math.PI * (0.3 + i * 0.135);
    const fx = 415 + Math.cos(a) * 107, fy = 378 + Math.sin(a) * 98;
    c.save(); c.translate(fx, fy); c.rotate(a + Math.PI / 2);
    ell(c, 0, 0, 19, 9, P.skinLight, 1, 0, '#6b4a2a', 2.2); c.restore(); // long axis tangent: fingers curling over the rim
  }
  c.restore();
}

// ---------------- CUỘI (right midground) ----------------
function drawCuoi(c, t) {
  const bob = Math.sin(t * 1.1 + 1.2) * 2.5;
  c.save(); c.translate(0, bob);
  c.translate(1440, 1080); c.rotate(-0.035); c.translate(-1440, -1080); // lean toward Linh, dynamic midground angle
  // neck (mostly covered by the raised collar)
  fillShape(c, [[1420, 532], [1484, 530], [1488, 602], [1416, 606]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  // body: sage tunic, high shoulders
  fillShape(c, [[1320, 1085], [1336, 790], [1384, 622], [1442, 588], [1486, 590], [1534, 682], [1550, 1085], [1440, 1085]], P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[1486, 590], [1534, 682], [1550, 1085], [1494, 1085], [1488, 765]], P.sageDark, { stroke: null, smooth: true });
  fillShape(c, [[1388, 624], [1444, 592], [1434, 765], [1414, 1085], [1348, 1085], [1354, 785]], '#527a52', { stroke: null, smooth: true });
  rimStroke(c, [[1534, 682], [1550, 900]], 7, 0.85);
  // collar over the neck base + inner robe V (raised: only a shadow sliver of neck shows)
  fillShape(c, [[1418, 542], [1490, 538], [1482, 632], [1426, 636]], P.sageDark, { lw: 3 });
  fillShape(c, [[1430, 562], [1476, 560], [1456, 706], [1444, 718], [1438, 700]], '#d9e4b8', { lw: 3 });
  // bronze belt band with meander
  fillShape(c, [[1346, 846], [1540, 832], [1546, 892], [1352, 906]], P.gold, { lw: 3.5 });
  c.save(); tracePoly(c, [[1346, 846], [1540, 832], [1546, 892], [1352, 906]]); c.clip();
  drawMeanderBand(c, 1354, 840, 184, 40, '#6e4519', 4); c.restore();
  // left arm hanging (sleeve meets the hand)
  fillShape(c, [[1392, 636], [1344, 756], [1338, 892], [1396, 906], [1420, 772], [1426, 654]], P.sageGreen, { lw: 3.5, smooth: true });
  ell(c, 1368, 900, 20, 16, P.skinLight, 1, 0, '#6b4a2a', 2.4);
  // right arm reaching to the staff
  fillShape(c, [[1510, 642], [1572, 710], [1600, 776], [1560, 796], [1522, 730], [1498, 674]], P.sageLight, { lw: 3.5 });
  rimStroke(c, [[1510, 642], [1572, 710], [1600, 776]], 4, 0.65);
  // staff with pointed leaf spearhead
  strokePts(c, [[1604, 304], [1595, 720], [1589, 992]], '#6b4a2a', 12, { smooth: false });
  strokePts(c, [[1609, 322], [1601, 720]], 'rgba(255,249,234,0.3)', 3.5, { smooth: false });
  fillShape(c, [[1604, 230], [1614, 266], [1609, 308], [1599, 308], [1594, 266]], P.goldBright, { lw: 2.5 });
  strokePts(c, [[1589, 314], [1620, 312]], P.goldShadow, 5, { smooth: false });
  ell(c, 1596, 776, 22, 19, P.skinLight, 1, 0.2, '#6b4a2a', 2.5);
  // head: 3/4 turn toward Linh — tapered jaw (chin left of centre), far eye compressed
  const face = [[1384, 404], [1400, 356], [1444, 344], [1490, 358], [1514, 402], [1516, 458], [1500, 504], [1466, 530], [1424, 534], [1398, 510], [1380, 466], [1374, 434]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[1488, 358], [1514, 402], [1516, 458], [1500, 504], [1470, 528], [1484, 448], [1484, 394]], 'rgba(184,106,66,0.5)', { stroke: null, smooth: true });
  c.restore();
  strokePts(c, [[1396, 413], [1420, 407], [1444, 418]], '#241a12', 8);
  strokePts(c, [[1456, 418], [1480, 407], [1502, 413]], '#241a12', 8);
  drawEye(c, 1416, 444, 25, 11, -4);
  drawEye(c, 1478, 444, 21, 10, -4);
  strokePts(c, [[1443, 448], [1438, 478]], 'rgba(160,96,52,0.7)', 3, { smooth: false });
  strokePts(c, [[1429, 484], [1443, 490], [1454, 482]], '#8a4f2c', 3);
  ell(c, 1435, 486, 3, 2.2, '#5d3319', 0.9);
  fillShape(c, [[1426, 512], [1454, 512], [1447, 519], [1433, 519]], 'rgba(201,123,82,0.8)', { stroke: null, smooth: true });
  strokePts(c, [[1420, 510], [1440, 514], [1460, 508]], '#7d3327', 3.5);
  // hair + topknot, bronze headband high on the forehead
  fillShape(c, [[1370, 438], [1368, 366], [1398, 322], [1450, 308], [1500, 324], [1524, 368], [1524, 442], [1502, 402], [1496, 362], [1450, 348], [1406, 356], [1384, 386], [1381, 432]], '#1d1a16', { stroke: '#0d0c0a', lw: 2.5, smooth: true });
  ell(c, 1452, 302, 35, 24, '#1d1a16', 1, 0.15, '#0d0c0a', 2.5);
  fillShape(c, [[1376, 374], [1522, 368], [1524, 392], [1378, 398]], P.gold, { lw: 3 });
  ell(c, 1450, 382, 8.5, 7.5, P.crimsonBright, 1, 0, OLIVE, 2);
  rimStroke(c, [[1500, 324], [1524, 368], [1524, 442]], 7, 0.9);
  c.restore();
}

function drawPoster(c, t) {
  drawPosterBg(c, t);
  drawCuoi(c, t);
  drawLinh(c, t);
  // foreground crowd: head bumps first, then the mass over their lower halves
  for (let i = 0; i < 11; i++) {
    const x = 55 + i * 185 + ((i * 71) % 85), rr = 34 + ((i * 29) % 27);
    ell(c, x, 1072 + ((i * 37) % 16), rr, rr * 0.9, 'rgba(36,22,12,0.85)', 1);
  }
  fillShape(c, [[-40, 1090], [-40, 1052], [320, 1034], [700, 1054], [1100, 1038], [1500, 1058], [1960, 1044], [1960, 1090], [960, 1090]], 'rgba(36,22,12,0.85)', { stroke: null, smooth: true });
  const vg = c.createRadialGradient(960, 540, 620, 960, 540, 1350);
  vg.addColorStop(0, 'rgba(20,10,4,0)'); vg.addColorStop(1, 'rgba(20,10,4,0.32)');
  c.fillStyle = vg; c.fillRect(0, 0, W, H);
}

// ---------------- MAP (t >= 3.8 underneath the wipe) ----------------
const ISLAND = [[740, 192], [800, 132], [905, 118], [1015, 132], [1085, 182], [1108, 205], [1172, 325], [1158, 465], [1188, 552], [1164, 645], [1150, 760], [1062, 892], [1000, 962], [948, 992], [898, 982], [862, 922], [805, 802], [738, 700], [678, 610], [652, 520], [672, 440], [652, 380], [698, 278]];
const SEA = [[1930, -10], [1128, -10], [1108, 205], [1172, 325], [1158, 465], [1188, 552], [1164, 645], [1190, 780], [1325, 962], [1425, 1090], [1930, 1090]];
const NODES = { lake: [745, 605], burst: [985, 385], mine: [368, 440], banyan: [1108, 365] };
const ROUTE_CTRL = [[745, 605], [838, 475], [985, 385], [735, 322], [548, 340], [368, 440], [590, 342], [798, 238], [995, 268], [1062, 322], [1108, 365]];
const ROUTE_SAMPLES = catmullSample(ROUTE_CTRL, 26);

function drawBurst(c, x, y, t) {
  const rot = t * 0.07, pulse = 1 + 0.035 * Math.sin(t * 2.2);
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(pulse, pulse);
  ell(c, 0, 0, 56, 56, 'rgba(230,184,92,0.30)', 1);
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2, long = i % 2 === 0;
    const r0 = 24, r1 = long ? 78 : 57, hw = long ? 0.3 : 0.24;
    c.beginPath();
    c.moveTo(Math.cos(a - hw) * r0, Math.sin(a - hw) * r0);
    c.lineTo(Math.cos(a) * r1, Math.sin(a) * r1);
    c.lineTo(Math.cos(a + hw) * r0, Math.sin(a + hw) * r0);
    c.closePath();
    c.fillStyle = long ? '#b52828' : '#e6b85c'; c.fill();
    c.strokeStyle = '#7d1a16'; c.lineWidth = 1.6; c.stroke();
  }
  c.beginPath(); c.arc(0, 0, 52, 0, Math.PI * 2); c.strokeStyle = 'rgba(125,78,36,0.55)'; c.lineWidth = 2.5; c.stroke();
  c.beginPath(); c.arc(0, 0, 32, 0, Math.PI * 2); c.fillStyle = P.goldBright; c.fill();
  c.strokeStyle = OLIVE; c.lineWidth = 3.5; c.stroke();
  c.beginPath(); c.arc(0, 0, 17, 0, Math.PI * 2); c.fillStyle = '#b52828'; c.fill();
  c.beginPath(); c.arc(-6, -7, 6, 0, Math.PI * 2); c.fillStyle = '#fff9ea'; c.fill();
  c.restore();
}
function drawBanyan(c, t) {
  const x = 1108, sway = Math.sin(t * 0.8) * 3;
  ell(c, x, 424, 118, 20, 'rgba(37,39,26,0.32)', 1);
  // trunk behind the canopy, root toes at the base
  fillShape(c, [[x - 30, 418], [x - 16, 320], [x - 8, 278], [x + 16, 278], [x + 24, 320], [x + 32, 418]], '#8a5a28', { lw: 3.5, smooth: true });
  fillShape(c, [[x - 16, 392], [x - 56, 430], [x - 14, 424]], '#8a5a28', { stroke: null });
  fillShape(c, [[x + 16, 392], [x + 58, 428], [x + 14, 424]], '#8a5a28', { stroke: null });
  fillShape(c, [[x - 6, 404], [x - 16, 436], [x + 10, 428]], '#8a5a28', { stroke: null });
  // canopy: big flat cel circles, two tones
  const blobs = [[-106, 204, 64, P.sageDark], [-57, 174, 76, P.sageGreen], [2, 166, 86, P.sageGreen], [64, 176, 74, P.sageLight], [110, 206, 60, P.sageGreen], [-22, 140, 66, '#5d8a56'], [45, 138, 56, P.sageDark]];
  for (const [dx, dy, r, col] of blobs) ell(c, x + dx + sway * (r / 86), dy, r, r * 0.76, col, 1, 0, OLIVE, 2.5);
  ell(c, x - 34, 158, 54, 32, 'rgba(255,249,234,0.16)', 1, -0.4);
  // hanging aerial roots from the canopy underside
  for (let i = 0; i < 7; i++) {
    const rx = x - 104 + i * 36, len = 62 + ((i * 41) % 56);
    strokePts(c, [[rx, 228], [rx - 6 + Math.sin(t * 0.9 + i) * 3, 228 + len * 0.6], [rx + Math.sin(t * 0.9 + i * 1.3) * 5, 228 + len]], 'rgba(125,78,36,0.9)', 4.5);
    ell(c, rx + 5, 228 + len * 0.5, 6, 9, P.sageLight, 0.9, 0.5);
  }
  for (const d of canopyDots) ell(c, d.x, d.y, d.r, d.r * 0.7, 'rgba(251,245,217,0.45)', 0.5 + 0.3 * Math.sin(t * 1.6 + d.ph), 0.4);
}
function drawMine(c, t) {
  const x = 368;
  // wide angular ridge with three peaks
  fillShape(c, [[168, 518], [238, 418], [282, 372], [308, 340], [334, 378], [362, 300], [394, 382], [420, 344], [452, 388], [482, 406], [562, 518]], '#4f1d15', { lw: 4 });
  fillShape(c, [[238, 418], [282, 372], [308, 340], [322, 420], [268, 466]], '#571a15', { stroke: null });
  fillShape(c, [[362, 300], [420, 344], [404, 402], [372, 342]], 'rgba(251,245,217,0.18)', { stroke: null });
  for (const hs of hillHatch) {
    c.save(); c.globalAlpha = hs.al; c.strokeStyle = '#fbf5d9'; c.lineWidth = 2;
    c.beginPath(); c.moveTo(hs.x, hs.y); c.lineTo(hs.x + Math.cos(hs.a) * hs.l, hs.y + Math.sin(hs.a) * hs.l); c.stroke(); c.restore();
  }
  // tall mine entrance: dark arch + timber frame
  fillShape(c, [[x - 52, 518], [x - 52, 452], [x, 410], [x + 52, 452], [x + 52, 518]], '#120d0a', { lw: 3 });
  fillShape(c, [[x - 66, 518], [x - 66, 458], [x - 38, 458], [x - 38, 518]], '#7d4e24', { stroke: OLIVE, lw: 2.5 });
  fillShape(c, [[x + 38, 518], [x + 38, 458], [x + 66, 458], [x + 66, 518]], '#7d4e24', { stroke: OLIVE, lw: 2.5 });
  fillShape(c, [[x - 70, 434], [x + 70, 434], [x + 66, 458], [x - 66, 458]], '#8a5a28', { lw: 2.5 });
  const nug = [[-78, 508], [-64, 524], [68, 512], [82, 526], [-36, 530], [40, 532]];
  for (const [dx, dy] of nug) fillShape(c, [[x + dx - 11, dy], [x + dx, dy - 13], [x + dx + 12, dy - 2], [x + dx + 6, dy + 10], [x + dx - 8, dy + 10]], P.goldBright, { lw: 2 });
  // (pick removed in polish pass — it read as clutter at map scale)
}
function drawMap(c, t) {
  const sc = 1.035 - 0.035 * ss(3.8, 6.0, t);
  c.save(); c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2);
  // crimson herringbone land (base) + angular NW highland peaks
  c.fillStyle = PAT.herringbone; c.fillRect(-40, -40, W + 80, H + 80);
  fillShape(c, [[-20, 640], [70, 480], [150, 410], [232, 502], [224, 640]], '#4f1d15', { stroke: null, alpha: 0.85 });
  fillShape(c, [[110, 640], [208, 512], [302, 564], [294, 640]], '#571a15', { stroke: null, alpha: 0.75 });
  fillShape(c, [[1480, -20], [1940, -20], [1940, 190], [1740, 138], [1580, 178]], '#4f1d15', { stroke: null, smooth: true, alpha: 0.45 });
  // navy wave sea on the right
  traceSmooth(c, SEA); c.fillStyle = P.navySea; c.fill();
  traceSmooth(c, SEA); c.fillStyle = PAT.waves; c.fill();
  // main island: yellow dotted polity, blunt rounded south tail
  traceSmooth(c, ISLAND); c.fillStyle = PAT.dots; c.fill();
  c.save(); traceSmooth(c, ISLAND); c.clip();
  ell(c, 825, 295, 230, 160, 'rgba(255,244,190,0.14)', 1, -0.4);
  // winding river flowing through the lake bend
  strokePts(c, [[838, 148], [818, 262], [858, 378], [802, 502], [762, 600], [758, 695], [802, 785], [865, 860]], 'rgba(25,55,85,0.85)', 11);
  c.restore();
  traceSmooth(c, ISLAND); c.strokeStyle = OLIVE; c.lineWidth = 5; c.stroke();
  // lake over the river bend (western node)
  fillShape(c, [[672, 596], [706, 562], [762, 556], [806, 586], [812, 630], [776, 662], [714, 660], [678, 632]], '#6fb3a4', { lw: 3.5, smooth: true });
  strokePts(c, [[700, 606], [732, 598], [762, 608]], 'rgba(18,32,51,0.55)', 3);
  strokePts(c, [[712, 630], [744, 622], [774, 632]], 'rgba(251,245,217,0.7)', 3);
  // features
  drawMine(c, t);
  drawBanyan(c, t);
  drawBurst(c, NODES.burst[0], NODES.burst[1], t);
  // Cổ Loa spiral citadel, south crimson land
  c.save(); c.translate(505, 932); c.scale(1.3, 1.3); c.strokeStyle = '#e6b85c'; c.lineWidth = 5; c.lineCap = 'round';
  for (const r of [58, 42, 26]) { c.beginPath(); c.arc(0, 0, r, 0.4, Math.PI * 1.75); c.stroke(); }
  c.strokeStyle = 'rgba(251,245,217,0.8)'; c.lineWidth = 3;
  c.beginPath(); c.arc(0, 0, 34, Math.PI * 1.1, Math.PI * 2.3); c.stroke(); c.restore();
  ell(c, 505, 932, 8, 8, '#b52828', 1, 0, OLIVE, 2);
  // journey path: golden dotted route, revealed 4.15 -> 5.6
  const frac = ss(4.15, 5.6, t);
  if (frac > 0.01) {
    const upto = Math.max(2, Math.floor(ROUTE_SAMPLES.length * frac));
    const seg = ROUTE_SAMPLES.slice(0, upto);
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath(); seg.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])));
    c.strokeStyle = 'rgba(30,22,10,0.6)'; c.lineWidth = 9; c.stroke();
    c.setLineDash([0.1, 21]); c.strokeStyle = '#e6b85c'; c.lineWidth = 6.5; c.stroke();
    c.setLineDash([]);
    const loopU = ((t - 4.15) * 0.13) % 1;
    if (loopU < frac && t > 4.15) {
      const p = ROUTE_SAMPLES[Math.floor(loopU * (ROUTE_SAMPLES.length - 1))];
      const pr = 1 + 0.18 * Math.sin(t * 6);
      ell(c, p[0], p[1], 19 * pr, 19 * pr, 'rgba(255,233,168,0.5)', 1);
      ell(c, p[0], p[1], 10 * pr, 10 * pr, '#ffe9a8', 1, 0, OLIVE, 2.5);
    }
    c.restore();
  }
  // pulsing node rings
  for (const [key, r] of [['lake', 54], ['burst', 98], ['mine', 70], ['banyan', 62]]) {
    const [nx, ny] = NODES[key], ph = key.length * 1.7;
    const rr = r + Math.sin(t * 1.8 + ph) * 4;
    c.save(); c.globalAlpha = 0.55 + 0.3 * Math.sin(t * 1.8 + ph);
    c.strokeStyle = '#ffe9a8'; c.lineWidth = 3; c.setLineDash([8, 7]);
    c.beginPath(); c.arc(nx, ny, rr, 0, Math.PI * 2); c.stroke(); c.restore();
  }
  // compass rose on the sea
  c.save(); c.translate(1722, 202); c.globalAlpha = 0.88;
  c.beginPath(); c.arc(0, 0, 50, 0, Math.PI * 2); c.strokeStyle = '#9fe0d4'; c.lineWidth = 2.5; c.stroke();
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2, r1 = i % 2 ? 28 : 46;
    c.beginPath(); c.moveTo(Math.cos(a + 0.16) * 7, Math.sin(a + 0.16) * 7);
    c.lineTo(Math.cos(a) * r1, Math.sin(a) * r1);
    c.lineTo(Math.cos(a - 0.16) * 7, Math.sin(a - 0.16) * 7); c.closePath();
    c.fillStyle = i % 2 ? 'rgba(230,184,92,0.7)' : '#e6b85c'; c.fill();
  }
  c.restore();
  label(c, 'BẮC', 1722, 134, { size: 26, color: '#9fe0d4', alpha: ss(4.3, 4.8, t), spacing: '0px' });
  // labels, staggered fade-in
  const aTitle = ss(3.95, 4.45, t);
  label(c, 'TƯỞNG GIỚI', 92, 118, { size: 58, align: 'left', alpha: aTitle, spacing: '6px' });
  if (aTitle > 0.02) strokePts(c, [[96, 162], [96 + 380 * aTitle, 162]], '#e6b85c', 4, { smooth: false, alpha: aTitle });
  label(c, 'BIỂN ĐÔNG', 1635, 620, { size: 46, color: 'rgba(251,245,217,0.92)', alpha: ss(4.15, 4.65, t) * 0.9, spacing: '10px' });
  label(c, 'MỎ KIM TIỀN', NODES.mine[0], 218, { size: 37, alpha: ss(4.25, 4.75, t), spacing: '0px' });
  label(c, 'CÂY ĐA LỚN', 1322, 348, { size: 32, alpha: ss(4.35, 4.85, t), spacing: '0px' });
  label(c, 'XỨ THANH GIANG', 1022, 522, { size: 34, color: '#25271a', shadow: 'rgba(251,245,217,0.85)', alpha: ss(4.45, 4.95, t), spacing: '4px' });
  label(c, 'LÀNG ĐA', 1022, 564, { size: 22, color: '#7d1a16', shadow: 'rgba(251,245,217,0.8)', alpha: ss(4.5, 5.0, t), spacing: '4px' });
  label(c, 'HỒ', 852, 704, { size: 27, color: '#25271a', shadow: 'rgba(251,245,217,0.85)', alpha: ss(4.55, 5.05, t), spacing: '0px' });
  label(c, 'CỔ LOA', 505, 1028, { size: 28, alpha: ss(4.65, 5.15, t), spacing: '5px' });
  c.save(); c.globalAlpha = ss(3.9, 4.5, t) * 0.4; c.strokeStyle = '#fbf5d9'; c.lineWidth = 2;
  c.strokeRect(20, 20, W - 40, H - 40); c.restore();
  c.restore();
}

// ---------------- pattern-wipe ----------------
const WIPE_ANGLE = Math.atan2(0.55, 1);
function drawWipeBands(c, front) {
  c.save(); c.translate(W / 2, H / 2); c.rotate(WIPE_ANGLE);
  const strip = (x0, wdt, fill) => { c.fillStyle = fill; c.fillRect(x0, -1200, wdt, 2400); };
  strip(front - 560, 170, '#841a1c');
  strip(front - 390, 130, PAT.herringbone);
  strip(front - 260, 105, PAT.waves);
  strip(front - 155, 115, PAT.dots);
  strip(front - 40, 26, '#e6b85c');
  strip(front - 14, 14, P.crimsonBright);
  c.fillStyle = '#e6b85c';
  for (let y = -1180; y < 1200; y += 56) {
    c.beginPath(); c.moveTo(front, y); c.lineTo(front + 26, y + 28); c.lineTo(front, y + 56); c.closePath(); c.fill();
  }
  strokePts(c, [[front - 150, -1200], [front - 150, 1200]], 'rgba(37,39,26,0.5)', 3, { smooth: false });
  c.restore();
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = '#17120d'; ctx.fillRect(0, 0, W, H);
  drawMap(ctx, tt); // map lives underneath from the start; the wipe uncovers it
  if (tt < 3.85) {
    const push = 1.10 + 0.07 * easeInOutCubic(clamp(tt / 2.8, 0, 1)); // waist-up heroic framing, rev2
    ctx.save();
    let front = null;
    if (tt > 2.8) {
      const p = clamp((tt - 2.8) / 1.0, 0, 1), e = p * (2 - p);
      front = lerp(-1320, 1320, e);
      ctx.translate(W / 2, H / 2); ctx.rotate(WIPE_ANGLE);
      ctx.beginPath(); ctx.rect(front, -1200, 2800, 2400); ctx.clip();
      ctx.rotate(-WIPE_ANGLE); ctx.translate(-W / 2, -H / 2);
    }
    ctx.translate(760, 540); ctx.scale(push, push); ctx.translate(-760, -540);
    drawPoster(ctx, tt);
    ctx.restore();
    if (front !== null && tt < 3.8) drawWipeBands(ctx, front);
  }
  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
