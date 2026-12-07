// hbt-s03 "Lớp Văn & Ngưỡng Cửa Ngày Giỗ" — Hai Bà Trưng flat-vector motion comic.
// 1920x1080, 24 fps, 6.0 s. Deterministic: all variation is seeded at init or a
// pure function of t inside renderAt (no Math.random below init).
// Foreground-framed two-shot: dark blurred doorway beams (blur 7px) frame a crisp
// midground — teen Linh standing in a sunlit Hanoi doorway looking up toward the
// warm ancestral altar, classmates/family silhouettes cropping the edges.
// Slow lateral parallax pan across the 2.5D beams over the full 6 s.
import {
  PALETTE as P, mulberry32, clamp, lerp, easeInOutCubic,
  drawBlurredLayer, drawMeanderBand, drawCornerBadge,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const SERIF = '"Times New Roman","Georgia","Times",serif'; // Times covers Ề/Ỡ glyphs; Georgia splits them
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

const WOOD_DARK = '#2b2113';
const WOOD_MID = '#5d3f1e';
const WOOD_LITE = '#8a5a28';

// ---------------- path helpers ----------------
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
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = cap; c.lineJoin = 'round';
  if (smooth) traceSmooth(c, pts, close);
  else { c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); if (close) c.closePath(); }
  c.stroke(); c.restore();
}
function ell(c, x, y, rx, ry, fill, alpha = 1, rot = 0, stroke = null, lw = 2.5) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill();
  if (stroke) { c.strokeStyle = stroke; c.lineWidth = lw; c.stroke(); }
  c.restore();
}
function rimStroke(c, pts, width = 5, alpha = 0.9) { strokePts(c, pts, P.whiteRim, width, { alpha, smooth: false }); }
function label(c, txt, x, y, { size = 36, color = P.parchment, shadow = 'rgba(20,12,6,0.55)', align = 'center', alpha = 1, weight = 700 } = {}) {
  // NFC-normalize every label and NEVER apply canvas letter-spacing: Chrome splits
  // Vietnamese vowel+tone clusters under letter-spacing (rev1 diacritic splits in s01).
  txt = String(txt).normalize('NFC');
  c.save(); c.globalAlpha = alpha; c.font = `${weight} ${size}px ${SERIF}`;
  c.textAlign = align; c.textBaseline = 'middle';
  try { c.letterSpacing = '0px'; } catch (e) { /* older canvas */ }
  c.fillStyle = shadow; c.fillText(txt, x + 2, y + 2.5);
  c.fillStyle = color; c.fillText(txt, x, y);
  c.globalAlpha = alpha * 0.25; c.fillStyle = '#ffffff'; c.fillText(txt, x - 1, y - 1.5);
  c.restore();
}

// ---------------- seeded init detail ----------------
const dust = [];
{ // sun-shaft dust motes inside the doorway light wedge
  const rng = mulberry32(120707);
  for (let i = 0; i < 70; i++) {
    const u = rng();
    dust.push({ x: 600 + rng() * 560, y: 140 + u * 760, r: 2 + rng() * 3.4, ph: rng() * 6.28, sp: 0.4 + rng() * 0.9 });
  }
}
const smokeSeed = [];
{ // incense smoke columns over the altar bowl
  const rng = mulberry32(4411);
  for (let i = 0; i < 3; i++) smokeSeed.push({ dx: -26 + i * 26 + (rng() - 0.5) * 8, ph: rng() });
}
const plankKnots = [];
{
  const rng = mulberry32(778);
  for (let i = 0; i < 16; i++) plankKnots.push({ x: 80 + rng() * 1760, y: 860 + rng() * 190, r: 4 + rng() * 6 });
}

// ---------------- eyes / brows ----------------
function drawEye(c, ex, ey, ew, eh, gazeDx, gazeDy, blink, iris = '#33200f') {
  c.save();
  const almond = [[ex - ew, ey], [ex - ew * 0.3, ey - eh], [ex + ew * 0.55, ey - eh * 0.7], [ex + ew, ey], [ex + ew * 0.35, ey + eh * 0.8], [ex - ew * 0.42, ey + eh * 0.8]];
  traceSmooth(c, almond);
  c.fillStyle = '#fff9ea'; c.fill(); c.strokeStyle = 'rgba(30,20,10,0.8)'; c.lineWidth = 2; c.stroke();
  c.save(); traceSmooth(c, almond); c.clip();
  ell(c, ex + gazeDx, ey + gazeDy - eh * 0.25, ew * 0.46, eh * 1.25, iris, 1);
  ell(c, ex + gazeDx - ew * 0.13, ey + gazeDy - eh * 0.6, 3.2, 3.2, '#ffffff', 0.95);
  if (blink > 0.03) { // lid closes from the top as blink rises
    c.fillStyle = P.skinMid; c.fillRect(ex - ew - 4, ey - eh - 4, ew * 2 + 8, (eh * 2 + 8) * blink);
  }
  c.restore();
  c.beginPath(); c.moveTo(ex - ew - 2, ey - 1);
  c.quadraticCurveTo(ex, ey - eh * 1.6, ex + ew + 3, ey - eh * 0.4);
  c.strokeStyle = '#17110a'; c.lineWidth = 4.5; c.lineCap = 'round'; c.stroke();
  c.beginPath(); c.moveTo(ex - ew * 0.82, ey - eh * 1.75);
  c.quadraticCurveTo(ex, ey - eh * 2.3, ex + ew * 0.82, ey - eh * 1.6);
  c.strokeStyle = 'rgba(146,84,44,0.55)'; c.lineWidth = 2.2; c.stroke();
  c.restore();
}
function brow(c, x1, y1, x2, y2, x3, y3, w = 8, col = '#1c1713') {
  fillShape(c, [[x1, y1], [x2, y2 - w * 0.62], [x3, y3], [x2, y2 + w * 0.52]], col, { stroke: null, smooth: true });
}
function blinkAt(t) {
  // two soft blinks in 6 s, smooth up/down lids
  const b1 = ss(2.05, 2.22, t) * (1 - ss(2.3, 2.48, t));
  const b2 = ss(4.55, 4.72, t) * (1 - ss(4.8, 4.98, t));
  return Math.max(b1, b2);
}

// ---------------- BACKGROUND: exterior sky + distant Hanoi roofs ----------------
function drawExterior(c, camX) {
  c.save(); c.translate(-camX * 12, 0);
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#d8f2ec'); g.addColorStop(0.42, P.cyanSky);
  g.addColorStop(0.68, '#a8d8c8'); g.addColorStop(1, '#7fae9c');
  c.fillStyle = g; c.fillRect(-320, -60, W + 640, H + 120);
  // afternoon sun glow high in the doorway
  const sun = c.createRadialGradient(830, 180, 40, 830, 180, 620);
  sun.addColorStop(0, 'rgba(255,246,200,0.85)'); sun.addColorStop(0.4, 'rgba(255,240,180,0.30)');
  sun.addColorStop(1, 'rgba(255,240,180,0)');
  c.fillStyle = sun; c.fillRect(120, -220, 1600, 980);
  ell(c, 830, 172, 62, 62, '#fff3c4', 0.95);
  // distant rooftops seen through the doorway (pale cel silhouettes, two tones)
  fillShape(c, [[-200, 760], [-60, 640], [90, 700], [260, 618], [420, 700], [560, 650], [720, 712], [900, 648], [1080, 716], [1240, 660], [1420, 724], [1620, 664], [1800, 720], [2140, 664], [2140, 1080], [-200, 1080]], 'rgba(120,164,146,0.75)', { stroke: null, smooth: true });
  const roof = (x, y, w, col) => {
    fillShape(c, [[x - w, y], [x - w * 0.35, y - 52], [x + w * 0.3, y - 58], [x + w, y - 8], [x + w * 0.94, y + 66], [x - w * 0.9, y + 70]], col, { stroke: 'rgba(60,80,66,0.45)', lw: 2.5 });
  };
  roof(300, 660, 150, '#6f9a84'); roof(760, 690, 180, '#63907c'); roof(1240, 676, 160, '#6f9a84'); roof(1700, 700, 190, '#5d8a74');
  // a far tree crown over the roofs
  ell(c, 1020, 560, 210, 86, 'rgba(106,140,96,0.8)', 1, 0, 'rgba(60,80,60,0.35)', 2.5);
  ell(c, 880, 596, 130, 62, 'rgba(126,158,110,0.8)');
  // nearer Hanoi houses flanking Linh inside the doorway view
  fillShape(c, [[566, 716], [566, 636], [646, 596], [726, 636], [726, 716]], '#e8d9b8', { stroke: 'rgba(90,70,40,0.6)', lw: 2.5 });
  fillShape(c, [[548, 648], [646, 588], [744, 648], [726, 672], [646, 624], [566, 672]], '#b06a42', { stroke: 'rgba(90,50,26,0.6)', lw: 2.5 });
  fillShape(c, [[618, 716], [618, 668], [656, 668], [656, 716]], '#7a4a2a', { stroke: null });
  fillShape(c, [[884, 730], [884, 652], [958, 616], [1032, 652], [1032, 730]], '#dfcfa8', { stroke: 'rgba(90,70,40,0.6)', lw: 2.5 });
  fillShape(c, [[868, 664], [958, 608], [1048, 664], [1032, 686], [958, 642], [884, 686]], '#a85f38', { stroke: 'rgba(90,50,26,0.6)', lw: 2.5 });
  fillShape(c, [[932, 730], [932, 684], [966, 684], [966, 730]], '#7a4a2a', { stroke: null });
  c.restore();
}

// ---------------- INTERIOR WALLS, FLOOR, BLACKBOARD ----------------
function drawInterior(c, camX, t) {
  c.save(); c.translate(-camX * 30, 0);
  const wallG = c.createLinearGradient(0, 0, 0, H);
  wallG.addColorStop(0, '#f3dfae'); wallG.addColorStop(0.55, '#e7c78d'); wallG.addColorStop(1, '#c89a5e');
  c.fillStyle = wallG;
  c.fillRect(-340, -60, 880, 1140);          // left wall (x < 540)
  c.fillRect(1040, -60, 1220, 1140);         // right wall (x > 1040)
  c.fillRect(540, -60, 500, 155);            // lintel over the doorway
  // warm interior shading panel seams + wainscot line
  c.save(); c.globalAlpha = 0.16; c.strokeStyle = '#8a5a28'; c.lineWidth = 3;
  for (const x of [-120, 180, 480, 1180, 1480, 1780]) { c.beginPath(); c.moveTo(x, 60); c.lineTo(x, 830); c.stroke(); }
  c.restore();
  strokePts(c, [[-340, 792], [540, 792]], 'rgba(110,70,30,0.55)', 4, { smooth: false });
  strokePts(c, [[1040, 792], [2260, 792]], 'rgba(110,70,30,0.55)', 4, { smooth: false });
  // crisp inner doorway frame (midground, sharp against the blurred foreground beams)
  fillShape(c, [[520, 80], [572, 80], [572, 1080], [520, 1080]], WOOD_MID, { lw: 3 });
  fillShape(c, [[1008, 80], [1060, 80], [1060, 1080], [1008, 1080]], WOOD_MID, { lw: 3 });
  fillShape(c, [[512, 60], [1068, 60], [1068, 118], [512, 118]], '#6e4a22', { lw: 3 });
  strokePts(c, [[572, 90], [572, 1070]], 'rgba(255,249,234,0.55)', 4, { smooth: false });
  strokePts(c, [[1008, 90], [1008, 1070]], 'rgba(255,249,234,0.4)', 3.5, { smooth: false });
  // floor: warm wood planks with perspective seams
  const fl = c.createLinearGradient(0, 830, 0, 1080);
  fl.addColorStop(0, '#9c6a36'); fl.addColorStop(1, '#6e451f');
  c.fillStyle = fl; c.fillRect(-340, 832, 2600, 310);
  c.save(); c.strokeStyle = 'rgba(52,32,12,0.55)'; c.lineWidth = 3.5;
  for (const [y0, y1] of [[872, 0], [924, 0], [988, 0], [1060, 0]]) {
    c.beginPath(); c.moveTo(-340, y0); c.lineTo(2260, y0); c.stroke();
  }
  for (const x of [120, 420, 720, 1020, 1320, 1620, 1920]) {
    c.beginPath(); c.moveTo(x, 832); c.lineTo(x + (x - 960) * 0.16, 1080); c.stroke();
  }
  c.restore();
  for (const k of plankKnots) ell(c, k.x, k.y, k.r, k.r * 0.6, 'rgba(70,44,18,0.5)');
  // sunlight patch spilling from the doorway onto the floor
  fillShape(c, [[640, 880], [1010, 880], [1240, 1075], [700, 1075]], 'rgba(255,236,170,0.20)', { stroke: null });
  fillShape(c, [[720, 900], [980, 900], [1120, 1060], [780, 1060]], 'rgba(255,244,190,0.14)', { stroke: null });
  drawBlackboard(c, t);
  c.restore();
}
function drawBlackboard(c, t) {
  // classroom board on the left wall — Lớp Văn
  fillShape(c, [[128, 196], [512, 196], [512, 512], [128, 512]], WOOD_MID, { lw: 4 });
  fillShape(c, [[144, 212], [496, 212], [496, 496], [144, 496]], '#2e4a3f', { stroke: OLIVE, lw: 2.5 });
  fillShape(c, [[144, 212], [496, 212], [496, 300], [144, 330]], 'rgba(255,250,225,0.07)', { stroke: null });
  label(c, 'Lớp Văn', 348, 282, { size: 52, color: 'rgba(251,245,217,0.95)', shadow: 'rgba(0,0,0,0)', weight: 700 });
  strokePts(c, [[238, 326], [348, 318], [458, 326]], 'rgba(251,245,217,0.75)', 4);
  label(c, 'Ngày giỗ lớp', 362, 372, { size: 30, color: 'rgba(251,245,217,0.85)', shadow: 'rgba(0,0,0,0)', weight: 400 });
  c.save(); c.globalAlpha = 0.55; c.strokeStyle = 'rgba(251,245,217,0.8)'; c.lineWidth = 2.6;
  for (const y of [416, 448]) { c.beginPath(); c.moveTo(188, y); c.lineTo(452, y - 4); c.stroke(); }
  c.restore();
  // a small chalk flower, bottom-right of the board
  c.save(); c.strokeStyle = 'rgba(255,200,160,0.85)'; c.lineWidth = 3;
  for (let i = 0; i < 5; i++) {
    const a = (i / 5) * Math.PI * 2;
    c.beginPath(); c.ellipse(452 + Math.cos(a) * 13, 466 + Math.sin(a) * 11, 9, 6, a, 0, Math.PI * 2); c.stroke();
  }
  c.beginPath(); c.arc(452, 466, 4, 0, Math.PI * 2); c.stroke();
  c.beginPath(); c.moveTo(452, 478); c.quadraticCurveTo(446, 494, 438, 498); c.stroke(); c.restore();
  // chalk tray
  fillShape(c, [[150, 512], [500, 512], [500, 528], [150, 528]], '#7d5a2e', { lw: 2.5 });
  ell(c, 300, 520, 16, 3.4, '#fbf5d9', 0.9);
}

// ---------------- ANCESTRAL ALTAR (right wall) ----------------
function drawPortrait(c, x, y, w, h, kind) {
  fillShape(c, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], '#4a2c14', { lw: 4 });
  fillShape(c, [[x + 12, y + 12], [x + w - 12, y + 12], [x + w - 12, y + h - 12], [x + 12, y + h - 12]], '#e9d3a0', { stroke: P.gold, lw: 3 });
  c.save();
  c.beginPath(); c.rect(x + 12, y + 12, w - 24, h - 24); c.clip();
  const cx = x + w / 2;
  // shoulders (sepia cel tones)
  fillShape(c, [[cx - 52, y + h], [cx - 44, y + h * 0.62], [cx, y + h * 0.54], [cx + 44, y + h * 0.62], [cx + 52, y + h]], kind === 0 ? '#6b4a2a' : '#7a3b26', { stroke: null, smooth: true });
  // head
  ell(c, cx, y + h * 0.42, 30, 36, '#c98a5a', 1, 0, '#6b4a2a', 2.5);
  if (kind === 0) { // elder with topknot
    ell(c, cx, y + h * 0.30, 20, 13, '#2a2118', 1, 0.1);
    fillShape(c, [[cx - 30, y + h * 0.34], [cx - 26, y + h * 0.20], [cx + 26, y + h * 0.20], [cx + 30, y + h * 0.36], [cx + 16, y + h * 0.28], [cx - 16, y + h * 0.28]], '#2a2118', { stroke: null, smooth: true });
  } else { // elder woman with bun
    ell(c, cx + 4, y + h * 0.16, 17, 15, '#3a2c1e', 1, 0, '#241a10', 2);
    fillShape(c, [[cx - 32, y + h * 0.40], [cx - 28, y + h * 0.22], [cx + 28, y + h * 0.22], [cx + 32, y + h * 0.42], [cx + 18, y + h * 0.30], [cx - 18, y + h * 0.30]], '#3a2c1e', { stroke: null, smooth: true });
  }
  // calm closed eyes + mouth (painted portrait, gentle)
  c.save(); c.strokeStyle = 'rgba(40,24,10,0.8)'; c.lineWidth = 2.4; c.lineCap = 'round';
  c.beginPath(); c.moveTo(cx - 17, y + h * 0.42); c.quadraticCurveTo(cx - 10, y + h * 0.45, cx - 4, y + h * 0.42); c.stroke();
  c.beginPath(); c.moveTo(cx + 5, y + h * 0.42); c.quadraticCurveTo(cx + 12, y + h * 0.45, cx + 18, y + h * 0.42); c.stroke();
  c.beginPath(); c.moveTo(cx - 7, y + h * 0.54); c.quadraticCurveTo(cx, y + h * 0.56, cx + 7, y + h * 0.54); c.stroke();
  c.restore();
  c.restore();
}
function drawFlame(c, x, y, s, t, ph) {
  const fl = 1 + 0.16 * Math.sin(t * 9 + ph) + 0.08 * Math.sin(t * 17 + ph * 2);
  c.save(); c.translate(x, y); c.scale(1, fl); c.translate(-x, -y);
  ell(c, x, y - 8 * s, 9 * s, 15 * s, 'rgba(255,150,50,0.35)');
  fillShape(c, [[x - 7 * s, y], [x - 3 * s, y - 16 * s], [x, y - 26 * s], [x + 4 * s, y - 15 * s], [x + 7 * s, y]], '#e67a1f', { stroke: null, smooth: true });
  fillShape(c, [[x - 3.5 * s, y - 1], [x, y - 13 * s], [x + 3.5 * s, y - 1]], '#ffd76a', { stroke: null, smooth: true });
  c.restore();
}
function drawAltar(c, t) {
  const glowA = 0.30 + 0.05 * Math.sin(t * 7.3) + 0.03 * Math.sin(t * 13.1);
  const glow = c.createRadialGradient(1470, 460, 60, 1470, 460, 520);
  glow.addColorStop(0, `rgba(255,170,70,${glowA})`); glow.addColorStop(0.55, 'rgba(220,110,40,0.16)');
  glow.addColorStop(1, 'rgba(220,110,40,0)');
  c.fillStyle = glow; c.fillRect(900, -40, 1140, 900);
  // hanging plaque
  fillShape(c, [[1286, 174], [1654, 174], [1654, 262], [1286, 262]], '#4f1d15', { lw: 4 });
  fillShape(c, [[1300, 186], [1640, 186], [1640, 250], [1300, 250]], '#5d2418', { stroke: P.gold, lw: 2.5 });
  label(c, 'TỔ TIÊN', 1470, 216, { size: 42, color: '#e6b85c', shadow: 'rgba(0,0,0,0.45)' });
  drawMeanderBand(c, 1320, 280, 300, 24, 'rgba(125,78,36,0.85)', 3);
  // framed ancestor portraits
  drawPortrait(c, 1242, 316, 156, 196, 0);
  drawPortrait(c, 1542, 316, 156, 196, 1);
  // small hanging lantern between the portraits
  const sway = Math.sin(t * 0.9) * 5;
  strokePts(c, [[1470, 262], [1470 + sway * 0.4, 326]], '#4a2c14', 4, { smooth: false });
  ell(c, 1470 + sway, 362, 34, 42, '#b52828', 0.96, 0, '#5d1414', 3);
  ell(c, 1470 + sway - 10, 348, 10, 18, 'rgba(255,214,140,0.65)', 1, 0.3);
  strokePts(c, [[1452 + sway, 342], [1452 + sway, 382]], 'rgba(80,16,16,0.5)', 3, { smooth: false });
  strokePts(c, [[1488 + sway, 342], [1488 + sway, 382]], 'rgba(80,16,16,0.5)', 3, { smooth: false });
  fillShape(c, [[1450 + sway, 404], [1490 + sway, 404], [1482 + sway, 418], [1458 + sway, 418]], P.gold, { lw: 2 });
  // altar table
  fillShape(c, [[1178, 606], [1762, 606], [1762, 644], [1178, 644]], '#6e451f', { lw: 4 });
  fillShape(c, [[1178, 606], [1762, 606], [1762, 618], [1178, 618]], '#8a5a28', { stroke: null });
  fillShape(c, [[1214, 644], [1274, 644], [1274, 812], [1214, 812]], '#4f3013', { lw: 3.5 });
  fillShape(c, [[1666, 644], [1726, 644], [1726, 812], [1666, 812]], '#4f3013', { lw: 3.5 });
  fillShape(c, [[1274, 644], [1666, 644], [1666, 812], [1274, 812]], '#5d3a18', { stroke: OLIVE, lw: 3 });
  // red cloth drape with gold fringe, centre of the table front
  fillShape(c, [[1362, 640], [1578, 640], [1568, 776], [1372, 776]], P.crimson, { lw: 3.5 });
  fillShape(c, [[1362, 640], [1470, 640], [1466, 776], [1372, 776]], '#941f22', { stroke: null });
  c.save(); c.strokeStyle = P.goldBright; c.lineWidth = 3.5;
  for (let x = 1384; x <= 1556; x += 18) { c.beginPath(); c.moveTo(x, 776); c.lineTo(x, 792); c.stroke(); }
  c.restore();
  drawMeanderBand(c, 1286, 726, 368, 34, 'rgba(230,184,92,0.8)', 3.5);
  // offerings on the table top
  // fruit plate (oranges) left
  ell(c, 1330, 596, 62, 14, '#7d4e24', 1, 0, OLIVE, 2.5);
  for (const [fx, fy] of [[1302, 586], [1330, 578], [1358, 586], [1316, 564], [1346, 564]]) {
    ell(c, fx, fy, 17, 17, '#e8821e', 1, 0, '#8a4d10', 2.5);
    ell(c, fx - 5, fy - 6, 5, 4, 'rgba(255,235,190,0.7)');
  }
  // flower vase right (yellow chrysanthemums)
  fillShape(c, [[1636, 606], [1646, 556], [1662, 550], [1678, 556], [1688, 606]], '#31566b', { lw: 3, smooth: true });
  strokePts(c, [[1662, 556], [1632, 512]], '#446a48', 4, { smooth: false });
  strokePts(c, [[1662, 556], [1662, 504]], '#446a48', 4, { smooth: false });
  strokePts(c, [[1662, 556], [1694, 514]], '#446a48', 4, { smooth: false });
  for (const [fx, fy] of [[1630, 506], [1662, 498], [1696, 508]]) {
    for (let i = 0; i < 6; i++) {
      const a = (i / 6) * Math.PI * 2;
      ell(c, fx + Math.cos(a) * 11, fy + Math.sin(a) * 10, 10, 6, '#e6b85c', 1, a, '#8a5a1e', 1.6);
    }
    ell(c, fx, fy, 7, 7, '#c96a1e', 1);
  }
  // incense bowl centre with sticks
  fillShape(c, [[1424, 606], [1436, 574], [1504, 574], [1516, 606]], '#7d2a20', { lw: 3.5, smooth: true });
  ell(c, 1470, 574, 40, 10, '#9c3a28', 1, 0, OLIVE, 2);
  ell(c, 1470, 575, 30, 6, '#3a2413', 1);
  for (const s of smokeSeed) {
    strokePts(c, [[1470 + s.dx, 578], [1470 + s.dx * 1.1, 528]], '#8a4d16', 3.5, { smooth: false });
    ell(c, 1470 + s.dx, 530, 3.6, 3.6, '#ff9a3c', 0.95);
  }
  // rising incense smoke curls (deterministic loop by t)
  for (let i = 0; i < 3; i++) {
    const sd = smokeSeed[i];
    for (let j = 0; j < 6; j++) {
      const u = ((t * 0.16 + j * 0.17 + sd.ph * 0.3) % 1);
      const sy = 522 - u * 205;
      const sx = 1470 + sd.dx + Math.sin(t * 1.3 + j * 1.7 + sd.ph * 6) * (6 + u * 14) + u * 14;
      ell(c, sx, sy, 8 + u * 20, 6 + u * 13, 'rgba(238,232,216,1)', 0.32 * (1 - u) * (0.35 + u));
    }
  }
  // candle holders with flickering flames
  for (const [hx, ph] of [[1246, 0], [1694, 2.2]]) {
    fillShape(c, [[hx - 26, 606], [hx + 26, 606], [hx + 18, 590], [hx - 18, 590]], '#8a5a1e', { lw: 2.5 });
    fillShape(c, [[hx - 8, 590], [hx + 8, 590], [hx + 8, 556], [hx - 8, 556]], '#f3e2b8', { lw: 2.5 });
    drawFlame(c, hx, 554, 0.9, t, ph);
  }
  // two small rice bowls
  for (const bx of [1408, 1532]) {
    fillShape(c, [[bx - 24, 606], [bx + 24, 606], [bx + 16, 584], [bx - 16, 584]], '#e8dcc0', { lw: 2.5, smooth: true });
    ell(c, bx, 584, 16, 5, '#fff9ea', 1);
  }
}

// ---------------- LINH (crisp midground hero, in the doorway) ----------------
function drawLinh(c, t) {
  const breathe = Math.sin(t * 1.25) * 2.2;
  const blink = blinkAt(t);
  const gazeUp = ss(0.4, 3.0, t); // her gaze lifts toward the altar over the first half
  c.save(); c.translate(0, breathe);
  // ---- legs: blue trousers, firm stance, feet apart on the threshold ----
  fillShape(c, [[738, 648], [810, 648], [798, 822], [790, 978], [728, 978], [732, 814]], '#33507a', { lw: 4 });
  fillShape(c, [[812, 648], [882, 652], [894, 822], [894, 978], [828, 978], [820, 816]], '#2a4468', { lw: 4 });
  fillShape(c, [[858, 660], [894, 822], [894, 978], [854, 978], [846, 816]], '#1f3554', { stroke: null });
  // (outer leg rim omitted — reads as a stick against the trouser edge)
  strokePts(c, [[764, 700], [760, 960]], 'rgba(18,30,50,0.5)', 4, { smooth: false });
  // shoes: dark maroon sneakers, cream soles
  fillShape(c, [[722, 978], [794, 978], [800, 1004], [718, 1004]], '#5d1f24', { lw: 3 });
  fillShape(c, [[826, 978], [900, 978], [908, 1004], [822, 1004]], '#5d1f24', { lw: 3 });
  fillShape(c, [[722, 1000], [796, 1000], [796, 1012], [722, 1012]], '#f3e2b8', { stroke: null });
  fillShape(c, [[826, 1000], [904, 1000], [904, 1012], [826, 1012]], '#f3e2b8', { stroke: null });
  strokePts(c, [[742, 990], [776, 990]], '#e6d3ac', 3.5, { smooth: false });
  strokePts(c, [[848, 990], [882, 990]], '#e6d3ac', 3.5, { smooth: false });
  // ---- back hair (bob mass behind neck/shoulders) ----
  fillShape(c, [[686, 514], [682, 360], [706, 258], [772, 220], [848, 228], [892, 282], [902, 400], [900, 514], [846, 540], [786, 546], [722, 540]], '#15161c', { stroke: '#0b0b0c', lw: 3.5, smooth: true });
  // ---- neck (short stub under the chin; the high white collar covers its base) ----
  fillShape(c, [[772, 440], [822, 438], [836, 486], [758, 488]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  fillShape(c, [[772, 440], [822, 438], [828, 462], [766, 464]], P.skinShadow, { stroke: null });
  // ---- torso: white top under an open crimson vest ----
  fillShape(c, [[716, 540], [880, 536], [898, 700], [694, 706]], '#f7efdc', { lw: 4, smooth: true });
  fillShape(c, [[824, 538], [880, 536], [898, 700], [836, 704]], '#e3d3ae', { stroke: null, smooth: true });
  // vest shoulder yoke connecting the panels (reads as one cardigan, not two patches)
  fillShape(c, [[698, 532], [798, 504], [898, 532], [894, 568], [702, 568]], P.crimson, { lw: 4, smooth: true });
  // vest panels (crimson, open at the front, hanging to the hips)
  fillShape(c, [[700, 526], [776, 518], [752, 714], [690, 708], [692, 596]], P.crimson, { lw: 4 });
  fillShape(c, [[820, 518], [900, 526], [908, 708], [844, 714]], P.crimson, { lw: 4 });
  fillShape(c, [[820, 518], [900, 526], [908, 708], [872, 714], [852, 610]], '#641616', { stroke: null });
  // high collar band of the white top, covering the neck base (angular, not an oval)
  fillShape(c, [[752, 474], [842, 470], [846, 512], [798, 526], [750, 510]], '#fbf5d9', { lw: 3 });
  strokePts(c, [[772, 600], [756, 700]], P.gold, 4, { smooth: false });
  strokePts(c, [[824, 600], [840, 700]], P.gold, 4, { smooth: false });
  // ---- right arm (viewer right): hangs firm by her side ----
  fillShape(c, [[872, 562], [920, 630], [928, 740], [900, 780], [868, 720], [858, 622]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[894, 614], [918, 686], [910, 758], [884, 722], [876, 642]], '#641616', { stroke: null, smooth: true });
  // cuff + hand (relaxed mitten with finger separations)
  fillShape(c, [[888, 758], [928, 752], [932, 784], [892, 792]], '#f7efdc', { lw: 3 });
  fillShape(c, [[888, 782], [912, 778], [918, 828], [904, 854], [888, 848], [882, 816]], P.skinLight, { lw: 3, smooth: true });
  strokePts(c, [[896, 824], [898, 846]], 'rgba(120,70,36,0.6)', 2.4, { smooth: false });
  strokePts(c, [[906, 822], [908, 842]], 'rgba(120,70,36,0.6)', 2.4, { smooth: false });
  // ---- left arm (viewer left): bent, holding a Lớp Văn notebook at her waist ----
  fillShape(c, [[724, 556], [678, 618], [688, 706], [728, 724], [756, 666], [756, 580]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[724, 556], [700, 600], [704, 690], [728, 724], [748, 676], [756, 596]], '#641616', { stroke: null, smooth: true });
  // notebook pressed to her waist, teal cover, gold spine
  c.save(); c.translate(742, 706); c.rotate(-0.16);
  fillShape(c, [[-52, -42], [44, -48], [52, 34], [-44, 42]], '#31566b', { lw: 3.5 });
  fillShape(c, [[-52, -42], [-38, -44], [-30, 38], [-44, 42]], P.gold, { stroke: null });
  fillShape(c, [[-22, -18], [30, -22], [27, -8], [-20, -4]], '#fbf5d9', { stroke: null });
  c.restore();
  // left hand cupped under the book's lower edge (one cel mass + finger lines)
  fillShape(c, [[700, 734], [772, 728], [780, 750], [762, 768], [712, 766], [696, 752]], P.skinLight, { lw: 3, smooth: true });
  strokePts(c, [[722, 758], [724, 746]], 'rgba(120,70,36,0.55)', 2.4, { smooth: false });
  strokePts(c, [[740, 760], [742, 748]], 'rgba(120,70,36,0.55)', 2.4, { smooth: false });
  strokePts(c, [[758, 758], [760, 746]], 'rgba(120,70,36,0.55)', 2.4, { smooth: false });
  // ---- HEAD: 3/4 turn up toward the altar (right); gentle lift over the shot ----
  c.save();
  c.translate(798, 516); c.rotate(-0.045 * gazeUp - 0.06 * ss(0, 6, t)); c.translate(-798, -516);
  const face = [[712, 318], [726, 258], [788, 240], [850, 256], [878, 302], [884, 376], [864, 414], [824, 438], [784, 442], [740, 426], [716, 400], [706, 360]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[848, 256], [878, 302], [884, 376], [864, 414], [828, 436], [846, 358], [842, 292]], 'rgba(184,106,66,0.45)', { stroke: null, smooth: true });
  ell(c, 738, 392, 16, 10, 'rgba(216,120,90,0.22)', 1, -0.3); // warm cheek flush
  c.restore();
  // brows raised in reverent attention (thick tapered strokes, close over the eyes),
  // eyes smaller almond, gazing up-right toward the altar
  strokePts(c, [[750, 340], [772, 334], [794, 340]], '#1c1713', 6.5);
  strokePts(c, [[816, 340], [838, 334], [860, 338]], '#1c1713', 7);
  drawEye(c, 772, 358, 20, 9.5, 3, -2 - gazeUp * 1.5, blink);
  drawEye(c, 836, 358, 23, 10.5, 3.5, -2 - gazeUp * 1.5, blink);
  strokePts(c, [[802, 360], [797, 394]], 'rgba(160,96,52,0.75)', 3.5, { smooth: false });
  fillShape(c, [[785, 400], [800, 408], [810, 398], [800, 390]], 'rgba(184,106,66,0.5)', { stroke: null, smooth: true });
  strokePts(c, [[787, 403], [800, 409], [809, 401]], '#8a4f2c', 3.2);
  ell(c, 798, 405, 3.4, 2.5, '#5d3319', 0.9);
  strokePts(c, [[786, 424], [812, 429], [834, 422]], '#7d3327', 4.5); // mouth, softly resolved
  // front hair: bob sweep with a lower hairline, fringe tips, pointed side locks
  fillShape(c, [[706, 340], [712, 260], [750, 224], [818, 214], [866, 240], [888, 294], [886, 348], [858, 320], [842, 300], [826, 314], [804, 300], [786, 312], [762, 300], [744, 312], [716, 310], [714, 328]], '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  const swayL = Math.sin(t * 1.1 + 0.7) * 3;
  fillShape(c, [[704, 330], [726, 346], [724, 452 + swayL], [714, 496], [700, 452], [698, 362]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  fillShape(c, [[868, 330], [892, 354], [890, 462], [880, 500 + swayL], [864, 452], [862, 364]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  // (cream rim deliberately omitted on the hair locks — straight segments read as clips)
  c.restore();
  c.restore();
}

// ---------------- EDGE SILHOUETTES: classmate (left) & grandmother (right) ----------------
// Back-view figures cropping the frame edges — the second plane of the two-shot.
function drawEdgeFigures(c, t) {
  const bobL = Math.sin(t * 1.15 + 1.1) * 3;
  const bobR = Math.sin(t * 0.85 + 2.4) * 2.2;
  c.save(); c.translate(0, bobL);
  // left: classmate boy, back of head + shoulders, cropped by the frame edge
  fillShape(c, [[-120, 1085], [-60, 620], [40, 516], [200, 498], [288, 578], [300, 1085]], '#22384f', { lw: 4, smooth: true });
  fillShape(c, [[200, 498], [288, 578], [300, 1085], [240, 1085], [226, 660]], '#182a3e', { stroke: null, smooth: true });
  ell(c, 165, 388, 104, 116, '#15161c', 1, 0.08, '#0b0b0c', 3.5); // back of head, short hair
  fillShape(c, [[75, 420], [69, 310], [133, 282], [221, 286], [261, 330], [263, 430], [243, 470], [163, 482], [99, 466]], '#1d1a16', { stroke: '#0b0b0c', lw: 3, smooth: true });
  ell(c, 133, 306, 14, 10, '#2e2a22', 0.9, 0.3); // hair sheen
  // flat silhouette tones only — rim strokes here read as floating sticks
  // ear hint
  ell(c, 261, 404, 13, 19, P.skinMid, 0.95, 0, '#6b4a2a', 2);
  c.restore();
  c.save(); c.translate(0, bobR);
  // right: grandmother, back view with grey bun, cropped by the right edge
  fillShape(c, [[1658, 1085], [1666, 660], [1732, 558], [1862, 540], [1980, 610], [2020, 1085]], '#4a2430', { lw: 4, smooth: true });
  fillShape(c, [[1732, 558], [1666, 660], [1658, 900], [1712, 1085], [1772, 720]], '#3a1a24', { stroke: null, smooth: true });
  ell(c, 1748, 414, 96, 108, '#8a7a68', 1, -0.06, '#4a3a2a', 3.5); // grey hair mass
  ell(c, 1758, 300, 42, 34, '#9a8a76', 1, 0.2, '#4a3a2a', 3);      // bun
  strokePts(c, [[1724, 288], [1758, 278], [1790, 288]], 'rgba(60,44,28,0.6)', 4);
  // flat silhouette tones only (see boy note above)
  // (hands omitted — cropped silhouette reads cleaner without floating cel ovals)
  c.restore();
}

// ---------------- SUN SHAFT + DUST ----------------
function drawShaft(c, t, camX) {
  c.save(); c.translate(-camX * 42, 0);
  fillShape(c, [[612, 70], [952, 96], [1240, 1040], [712, 1040]], 'rgba(255,240,185,0.09)', { stroke: null, smooth: true });
  fillShape(c, [[700, 76], [880, 96], [1120, 1030], [800, 1030]], 'rgba(255,246,200,0.08)', { stroke: null, smooth: true });
  for (const d of dust) {
    const dx = Math.sin(t * d.sp + d.ph) * 13, dy = Math.cos(t * d.sp * 0.7 + d.ph * 1.6) * 10;
    ell(c, d.x + dx, d.y + dy, d.r, d.r, 'rgba(255,244,195,1)', 0.35 + 0.3 * (0.5 + 0.5 * Math.sin(t * 1.7 + d.ph * 3)));
  }
  c.restore();
}

// ---------------- FOREGROUND: blurred doorway beams (blur 7px) ----------------
const GRAIN = [
  [[40, 120], [70, 520], [58, 960]], [[130, 200], [150, 620], [138, 980]],
  [[1820, 160], [1850, 560], [1836, 980]], [[1740, 240], [1764, 640], [1752, 960]],
  [[300, 62], [900, 78], [1600, 66]], [[420, 104], [1000, 118], [1500, 106]],
];
function drawForeground(c, camX) {
  drawBlurredLayer(c, 7, (g) => {
    g.save(); g.translate(-camX * 88, 0);
    const wood = '#2b2114';
    // left post (oversized so the blur never reveals a gap at the frame edge)
    fillShape(g, [[-180, -140], [196, -140], [168, 1220], [-180, 1220]], wood, { stroke: '#171207', lw: 4 });
    fillShape(g, [[118, -140], [196, -140], [168, 1220], [96, 1220]], '#3a2c17', { stroke: null });
    // right post
    fillShape(g, [[1744, -140], [2100, -140], [2100, 1220], [1772, 1220]], wood, { stroke: '#171207', lw: 4 });
    fillShape(g, [[1744, -140], [1832, -140], [1820, 1220], [1772, 1220]], '#3a2c17', { stroke: null });
    // top lintel beam
    fillShape(g, [[-180, -140], [2100, -140], [2100, 124], [1744, 148], [196, 136], [-180, 158]], '#332714', { stroke: '#171207', lw: 4 });
    fillShape(g, [[-180, 88], [2100, 88], [2100, 124], [1744, 148], [196, 136], [-180, 158]], '#43341a', { stroke: null });
    // slim diagonal braces tucked into the top corners (homage to ref #06 doorway roof beams)
    fillShape(g, [[120, 128], [250, 128], [186, 330], [110, 348]], '#2b2114', { stroke: '#171207', lw: 4 });
    fillShape(g, [[1820, 138], [1700, 138], [1754, 338], [1830, 352]], '#2b2114', { stroke: '#171207', lw: 4 });
    // wood grain strokes
    g.save(); g.strokeStyle = 'rgba(122,94,52,0.55)'; g.lineWidth = 5; g.lineCap = 'round';
    for (const pts of GRAIN) {
      g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
      g.quadraticCurveTo(pts[1][0], pts[1][1], pts[2][0], pts[2][1]); g.stroke();
    }
    g.restore();
    // pegs / joints
    ell(g, 176, 240, 12, 12, '#171207', 1);
    ell(g, 1776, 250, 12, 12, '#171207', 1);
    ell(g, 320, 118, 12, 12, '#171207', 1);
    ell(g, 1620, 120, 12, 12, '#171207', 1);
    g.restore();
  });
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = '#17120d'; ctx.fillRect(0, 0, W, H);
  // slow lateral parallax pan: near planes travel further than far ones
  const camX = lerp(-1, 1, easeInOutCubic(clamp(tt / 6, 0, 1)));
  drawExterior(ctx, camX);
  drawInterior(ctx, camX, tt); // walls/floor/blackboard carry the -30 parallax internally
  ctx.save(); ctx.translate(-camX * 30, 0); drawAltar(ctx, tt); ctx.restore(); // altar rides the back wall
  drawShaft(ctx, tt, camX); // light wedge + dust BEHIND Linh so motes never spot her face
  ctx.save(); ctx.translate(-camX * 42, 0); drawLinh(ctx, tt); ctx.restore();
  ctx.save(); ctx.translate(-camX * 78, 0); drawEdgeFigures(ctx, tt); ctx.restore(); // rides near the beam plane so the crop holds through the pan
  drawForeground(ctx, camX);
  // gentle vignette to seat the drama frame
  const vg = ctx.createRadialGradient(960, 540, 640, 960, 540, 1380);
  vg.addColorStop(0, 'rgba(24,14,4,0)'); vg.addColorStop(1, 'rgba(24,14,4,0.26)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
