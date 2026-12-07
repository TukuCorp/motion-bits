// hbt-s02 "Đêm Trăng & Lời Bà Kể" — Hai Bà Trưng flat-vector motion comic, Shot 2.
// 1920x1080, 24 fps, 6.0 s. Deterministic: randomness is seeded at init only;
// window.renderAt(t) is a pure function of t (no Math.random anywhere below init).
// Homage to ref #04 (elder in a top-down spotlight on dark indigo): Grandmother
// cradles 5-year-old Linh in crimson/sage blankets inside a single warm cone,
// golden An Dương Vương crossbow + white goose feathers drift in the beam above.
// Slow tender push-in scale 1.00 -> 1.12 about (960,560).
import {
  PALETTE as P, mulberry32, clamp, lerp, easeInOutCubic,
  drawBlurredLayer, drawCornerBadge,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const SERIF = '"Times New Roman","Georgia","Times",serif'; // Times carries Ề/Ắ/Ề glyphs headless Georgia lacks
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const BG = '#0d131a';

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
function label(c, txt, x, y, { size = 36, color = P.parchment, shadow = 'rgba(4,8,12,0.6)', align = 'center', alpha = 1, weight = 700 } = {}) {
  // NFC-normalize every label and NEVER apply canvas letterSpacing: Chrome splits
  // Vietnamese vowel+tone clusters under letter-spacing (seen on MỎ/ẮC/HỒ in s01 rev1).
  txt = String(txt).normalize('NFC');
  c.save(); c.globalAlpha = alpha; c.font = `${weight} ${size}px ${SERIF}`;
  c.textAlign = align; c.textBaseline = 'middle';
  try { c.letterSpacing = '0px'; } catch (e) { /* older canvas */ }
  c.fillStyle = shadow; c.fillText(txt, x + 2, y + 2.5);
  c.fillStyle = color; c.fillText(txt, x, y);
  c.restore();
}

// ---------------- seeded init detail (never inside renderAt) ----------------
const stars = [];
{
  const rng = mulberry32(20261207);
  for (let i = 0; i < 90; i++) stars.push({ x: rng() * 2000 - 40, y: rng() * 1020, r: 0.9 + rng() * 1.6, ph: rng() * 6.28 });
}
const dust = [];
{
  const rng = mulberry32(73117);
  for (let i = 0; i < 85; i++) {
    const y0 = 30 + rng() * 830;
    const f = y0 / 980;
    const x0 = lerp(lerp(770, 370, f), lerp(1150, 1550, f), rng());
    dust.push({ x: x0, y: y0, r: 1.2 + rng() * 2.6, ph: rng() * 6.28, sp: 6 + rng() * 16 });
  }
}
const feathers = [
  { x: 718, y: 178, len: 112, rot: 0.55, ph: 0.0, sp: 7 },
  { x: 778, y: 272, len: 88, rot: 0.9, ph: 1.3, sp: 10 },
  { x: 1202, y: 172, len: 104, rot: -0.55, ph: 2.1, sp: 8 },
  { x: 1152, y: 278, len: 82, rot: -0.95, ph: 3.4, sp: 11 },
  { x: 688, y: 322, len: 78, rot: 0.75, ph: 4.2, sp: 9 },
  { x: 1222, y: 326, len: 74, rot: -0.45, ph: 5.1, sp: 12 },
];

// ---------------- shared character bits ----------------
function drawEye(c, ex, ey, ew, eh, gazeDx, gazeDy) {
  c.save();
  const almond = [[ex - ew, ey], [ex - ew * 0.3, ey - eh], [ex + ew * 0.55, ey - eh * 0.7], [ex + ew, ey], [ex + ew * 0.35, ey + eh * 0.8], [ex - ew * 0.42, ey + eh * 0.8]];
  traceSmooth(c, almond);
  c.fillStyle = '#fff9ea'; c.fill(); c.strokeStyle = 'rgba(30,20,10,0.8)'; c.lineWidth = 2; c.stroke();
  c.save(); traceSmooth(c, almond); c.clip();
  ell(c, ex + gazeDx, ey + gazeDy - eh * 0.25, ew * 0.38, eh * 1.15, '#33200f', 1);
  ell(c, ex + gazeDx - ew * 0.14, ey + gazeDy - eh * 0.7, 3.2, 3.2, '#ffffff', 0.95);
  c.restore();
  c.beginPath(); c.moveTo(ex - ew - 2, ey - 1);
  c.quadraticCurveTo(ex, ey - eh * 1.6, ex + ew + 3, ey - eh * 0.4);
  c.strokeStyle = '#17110a'; c.lineWidth = 4.2; c.lineCap = 'round'; c.stroke();
  c.beginPath(); c.moveTo(ex - ew * 0.82, ey - eh * 1.75);
  c.quadraticCurveTo(ex, ey - eh * 2.3, ex + ew * 0.82, ey - eh * 1.6);
  c.strokeStyle = 'rgba(146,84,44,0.5)'; c.lineWidth = 2; c.stroke();
  c.restore();
}
function brow(c, x1, y1, x2, y2, x3, y3, w = 8, col = '#5d554a') {
  // tapered kite-shaped brow (thick in the middle, pointed ends) — no pill strokes
  fillShape(c, [[x1, y1], [x2, y2 - w * 0.62], [x3, y3], [x2, y2 + w * 0.52]], col, { stroke: null, smooth: true });
}
function fingerCurl(c, pts) {
  // three soft finger arcs over a blanket edge
  for (const [x, y, a] of pts) {
    c.save(); c.translate(x, y); c.rotate(a);
    ell(c, 0, 0, 17, 8.5, P.skinLight, 1, 0, '#6b4a2a', 2.2);
    c.restore();
  }
}

// ---------------- night background ----------------
function drawNightBg(c, t) {
  const g = c.createLinearGradient(0, -260, 0, H + 260);
  g.addColorStop(0, '#101a26'); g.addColorStop(0.45, BG); g.addColorStop(1, '#070b10');
  c.fillStyle = g; c.fillRect(-320, -320, W + 640, H + 640);
  for (const s of stars) {
    const a = 0.10 + 0.16 * (0.5 + 0.5 * Math.sin(t * 0.8 + s.ph));
    ell(c, s.x, s.y, s.r, s.r, '#dfe9f2', a);
  }
  // small muted crescent, top-left outside the beam (no halo: it silhouetted the occluding disc)
  const mx = 212, my = 142;
  c.save(); c.globalAlpha = 0.5;
  ell(c, mx, my, 40, 40, '#e9e4c8');
  ell(c, mx + 20, my - 9, 35, 35, '#0e151f');
  c.restore();
}

// ---------------- spotlight cone + pool ----------------
function conePath(c, shrink, yBot) {
  const tx0 = lerp(960, 770, shrink), tx1 = lerp(960, 1150, shrink);
  const bx0 = lerp(960, 355, shrink), bx1 = lerp(960, 1565, shrink);
  c.beginPath(); c.moveTo(tx0, -30); c.lineTo(tx1, -30); c.lineTo(bx1, yBot); c.lineTo(bx0, yBot); c.closePath();
}
function drawSpotlightBack(c, t) {
  const pulse = 0.5 + 0.5 * Math.sin(t * 0.9);
  // soft outer cone on a blurred layer (Gaussian DOF edge)
  drawBlurredLayer(c, 16, () => {
    conePath(c, 1, 1010);
    const g = c.createLinearGradient(0, -30, 0, 1010);
    g.addColorStop(0, 'rgba(251,245,217,0.34)');
    g.addColorStop(0.55, 'rgba(246,221,166,0.16)');
    g.addColorStop(1, 'rgba(241,187,134,0.06)');
    c.fillStyle = g; c.fill();
  });
  // crisper inner cones, shrinking toward the axis
  for (const [shrink, a0, a1] of [[0.78, 0.24, 0.05], [0.52, 0.20, 0.04], [0.28, 0.16, 0.03]]) {
    conePath(c, shrink, 990);
    const g = c.createLinearGradient(0, -30, 0, 990);
    g.addColorStop(0, `rgba(251,245,217,${a0})`);
    g.addColorStop(1, `rgba(241,187,134,${a1})`);
    c.fillStyle = g; c.fill();
  }
  // two faint volumetric rays breathing inside the cone
  c.save(); c.globalAlpha = 0.05 + 0.025 * pulse;
  c.fillStyle = '#fff3cf';
  c.beginPath(); c.moveTo(830, -20); c.lineTo(900, -20); c.lineTo(760, 900); c.lineTo(560, 900); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(1030, -20); c.lineTo(1100, -20); c.lineTo(1380, 900); c.lineTo(1180, 900); c.closePath(); c.fill();
  c.restore();
  // source glow at the top aperture
  const sg = c.createRadialGradient(960, -10, 10, 960, -10, 330);
  sg.addColorStop(0, 'rgba(255,246,205,0.55)'); sg.addColorStop(0.5, 'rgba(251,230,170,0.18)'); sg.addColorStop(1, 'rgba(251,230,170,0)');
  c.fillStyle = sg; c.fillRect(620, -40, 680, 400);
  // warm pool on the floor + grounding shadow under the seated figure (soft-edged)
  const shg = c.createRadialGradient(960, 952, 40, 960, 952, 600);
  shg.addColorStop(0, 'rgba(5,8,12,0.5)'); shg.addColorStop(1, 'rgba(5,8,12,0)');
  c.save(); c.translate(960, 952); c.scale(1, 0.28); c.translate(-960, -952);
  c.fillStyle = shg; c.fillRect(330, 320, 1260, 1260); c.restore();
  const pg = c.createRadialGradient(960, 920, 40, 960, 920, 620);
  pg.addColorStop(0, `rgba(251,230,178,${0.30 + 0.04 * pulse})`);
  pg.addColorStop(0.6, 'rgba(241,187,134,0.12)');
  pg.addColorStop(1, 'rgba(241,187,134,0)');
  c.save(); c.translate(960, 920); c.scale(1, 0.32); c.translate(-960, -920);
  c.fillStyle = pg; c.fillRect(300, 250, 1320, 1340); c.restore();
}

// ---------------- golden motifs in the beam ----------------
function drawCrossbow(c, t) {
  // smaller and higher than rev1: clears the bun, sits inside the narrow top of the beam
  const x = 960 + Math.sin(t * 0.45) * 10;
  const y = 112 + Math.sin(t * 0.6 + 1.2) * 6;
  const a = 0.74 + 0.15 * Math.sin(t * 1.25);
  c.save(); c.translate(x, y); c.rotate(-0.05 + Math.sin(t * 0.5) * 0.022); c.globalAlpha = a;
  c.shadowColor = 'rgba(230,184,92,0.85)'; c.shadowBlur = 16;
  // side-profile thần crossbow: filled tapered stock pointing right, limbs arcing up/down at the front
  c.lineCap = 'round'; c.lineJoin = 'round';
  // raised trigger claw hanging below the stock centre (the crossbow's signature part)
  c.strokeStyle = P.goldBright; c.lineWidth = 9;
  c.beginPath(); c.moveTo(-14, 8); c.quadraticCurveTo(-24, 50, 0, 68);
  c.quadraticCurveTo(16, 76, 27, 52); c.stroke();
  c.beginPath(); c.moveTo(27, 52); c.lineTo(38, 42); c.stroke();
  // main stock as a filled tapered body (shorter, thicker than rev1's spear-like shaft)
  c.shadowBlur = 0;
  fillShape(c, [[-146, 14], [-52, 0], [104, -6], [146, 0], [118, 12], [-36, 20], [-140, 22]], P.gold, { stroke: '#7d4e24', lw: 3 });
  fillShape(c, [[-146, 14], [-52, 0], [104, -6], [118, -1], [-44, 10], [-142, 17]], '#d8a85e', { stroke: null });
  // limbs (bow arc) + string drawn back to the claw
  c.shadowBlur = 16;
  c.strokeStyle = P.goldBright; c.lineWidth = 10;
  c.beginPath(); c.moveTo(94, -84);
  c.quadraticCurveTo(146, -42, 150, 0);
  c.quadraticCurveTo(146, 42, 94, 84); c.stroke();
  c.strokeStyle = '#ffe9a8'; c.lineWidth = 4;
  c.beginPath(); c.moveTo(94, -84); c.lineTo(52, -1); c.lineTo(94, 84); c.stroke();
  // bolt on the stock, arrowhead right, fletching at the string
  c.strokeStyle = '#fff3cf'; c.lineWidth = 4.5;
  c.beginPath(); c.moveTo(54, -2); c.lineTo(212, -4); c.stroke();
  c.fillStyle = '#ffe9a8';
  c.beginPath(); c.moveTo(212, -4); c.lineTo(188, -13); c.lineTo(190, 6); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(54, -2); c.lineTo(36, -14); c.lineTo(38, 10); c.closePath(); c.fill();
  // grip rings on the rear stock
  c.shadowBlur = 0;
  c.strokeStyle = '#7d4e24'; c.lineWidth = 3.5;
  for (const gx of [-132, -112, -92]) { c.beginPath(); c.moveTo(gx, -4); c.lineTo(gx + 3, 13); c.stroke(); }
  c.restore();
  // soft halo behind the motif
  const hg = c.createRadialGradient(x, y, 20, x, y, 230);
  hg.addColorStop(0, 'rgba(230,184,92,0.13)'); hg.addColorStop(1, 'rgba(230,184,92,0)');
  c.fillStyle = hg; c.fillRect(x - 240, y - 240, 480, 480);
}
function drawFeather(c, x, y, len, rot, alpha) {
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = alpha;
  const w = len * 0.20;
  // vane: two-tone flat leaf
  c.beginPath();
  c.moveTo(0, -len / 2);
  c.quadraticCurveTo(w, -len * 0.18, w * 0.62, len * 0.22);
  c.quadraticCurveTo(w * 0.3, len * 0.42, 0, len / 2);
  c.quadraticCurveTo(-w * 0.3, len * 0.42, -w * 0.62, len * 0.22);
  c.quadraticCurveTo(-w, -len * 0.18, 0, -len / 2);
  c.fillStyle = '#fdf6e3'; c.fill();
  c.strokeStyle = 'rgba(72,74,49,0.65)'; c.lineWidth = 2; c.stroke();
  c.beginPath(); c.moveTo(0, -len * 0.44);
  c.quadraticCurveTo(w * 0.14, 0, 0, len * 0.5);
  c.strokeStyle = '#b59a68'; c.lineWidth = 2.5; c.stroke();
  // barbs
  c.strokeStyle = 'rgba(150,125,80,0.55)'; c.lineWidth = 1.8;
  for (let i = 0; i < 6; i++) {
    const yy = -len * 0.34 + i * len * 0.13;
    const ww = w * (0.82 - i * 0.09);
    c.beginPath(); c.moveTo(0, yy); c.lineTo(ww, yy + len * 0.07); c.stroke();
    c.beginPath(); c.moveTo(0, yy); c.lineTo(-ww, yy + len * 0.07); c.stroke();
  }
  c.restore();
}
function drawDriftingMotifs(c, t) {
  drawCrossbow(c, t);
  for (const f of feathers) {
    const yy = f.y + Math.sin(t * 0.5 + f.ph) * 9 + t * f.sp * 0.55;
    const xx = f.x + Math.sin(t * 0.62 + f.ph * 1.7) * 13;
    const rr = f.rot + Math.sin(t * 0.55 + f.ph) * 0.16;
    drawFeather(c, xx, yy, f.len, rr, 0.88);
  }
}

// ---------------- GRANDMOTHER ----------------
function drawGrandmotherHead(c, t) {
  // head group pivots at the neck; a slow tender nod toward Linh (viewer-right)
  const nod = 0.018 * Math.sin(t * 0.55) + 0.03 * ss(1.2, 4.2, t);
  c.save(); c.translate(958, 492); c.rotate(nod); c.translate(-958, -492);
  // back hair mass: bottom edge tucks BEHIND the chin (mid-edge hidden by the face),
  // so it tapers beside the jaw instead of hanging as a curtain over the neck (rev1 hood fix)
  fillShape(c, [[856, 512], [842, 396], [856, 306], [900, 252], [970, 240], [1024, 270], [1052, 340], [1054, 430], [1038, 498], [990, 468], [930, 466], [872, 512]], '#b3a992', { stroke: '#6e6650', lw: 3.5, smooth: true });
  fillShape(c, [[1006, 280], [1024, 270], [1052, 340], [1054, 430], [1038, 498], [1010, 470], [1012, 380], [1008, 320]], '#948b74', { stroke: null, smooth: true });
  // bun with wrap bands (the rev1 hairpin stick tangled with the crossbow limb — removed)
  ell(c, 974, 240, 55, 42, '#b8ae96', 1, 0.12, '#6e6650', 3);
  ell(c, 956, 226, 34, 20, '#d8cfb8', 0.85, -0.25);
  c.strokeStyle = 'rgba(110,102,84,0.65)'; c.lineWidth = 2.6; c.lineCap = 'round';
  c.beginPath(); c.moveTo(930, 228); c.quadraticCurveTo(974, 246, 1018, 232); c.stroke();
  c.beginPath(); c.moveTo(934, 250); c.quadraticCurveTo(976, 264, 1016, 254); c.stroke();
  // face: 3/4 turn down toward the child — tapered jaw, chin right of centre
  const face = [[874, 360], [888, 298], [936, 278], [992, 288], [1024, 330], [1028, 402], [1014, 452], [986, 480], [950, 490], [916, 478], [884, 448], [866, 404]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[992, 288], [1024, 330], [1028, 402], [1014, 452], [986, 478], [1002, 392], [998, 326]], 'rgba(184,106,66,0.45)', { stroke: null, smooth: true });
  ell(c, 1000, 462, 24, 13, 'rgba(184,106,66,0.28)', 1, -0.2);
  // soft age lines: forehead creases + crow's feet + nasolabial, kept faint and clean
  c.strokeStyle = 'rgba(150,96,56,0.42)'; c.lineWidth = 2; c.lineCap = 'round';
  c.beginPath(); c.moveTo(916, 316); c.quadraticCurveTo(950, 308, 986, 318); c.stroke();
  c.beginPath(); c.moveTo(922, 334); c.quadraticCurveTo(950, 328, 978, 336); c.stroke();
  c.beginPath(); c.moveTo(922, 378); c.lineTo(908, 372); c.stroke();
  c.beginPath(); c.moveTo(922, 388); c.lineTo(906, 388); c.stroke();
  c.beginPath(); c.moveTo(976, 430); c.quadraticCurveTo(964, 448, 952, 452); c.stroke();
  c.restore();
  // silver brows, arched tender (not angry): inner ends slightly raised
  brow(c, 886, 348, 918, 334, 950, 346, 11, '#6e6650');
  brow(c, 964, 344, 996, 332, 1024, 346, 11, '#6e6650');
  // eyes looking down-right at Linh; gentle blink pulses at ~2.3s and ~4.9s
  drawEye(c, 918, 378, 27, 10.5, 4, 8);
  drawEye(c, 994, 378, 29, 11, 4, 8);
  const blink = Math.max(Math.exp(-Math.pow((t - 2.3) * 6, 2)), Math.exp(-Math.pow((t - 4.9) * 6, 2)));
  if (blink > 0.25) {
    c.save(); c.globalAlpha = blink * 0.9; c.strokeStyle = '#2a1c10'; c.lineWidth = 4; c.lineCap = 'round';
    c.beginPath(); c.moveTo(892, 378); c.quadraticCurveTo(918, 388, 946, 378); c.stroke();
    c.beginPath(); c.moveTo(966, 378); c.quadraticCurveTo(994, 388, 1022, 378); c.stroke();
    c.restore();
  }
  // nose + gentle mouth
  strokePts(c, [[958, 392], [950, 426]], 'rgba(160,96,52,0.7)', 3.2, { smooth: false });
  fillShape(c, [[942, 428], [956, 434], [966, 426], [957, 418]], 'rgba(184,106,66,0.45)', { stroke: null, smooth: true });
  strokePts(c, [[936, 448], [958, 454], [982, 447]], '#8a4f2c', 3.6);
  fillShape(c, [[944, 452], [972, 452], [962, 459], [952, 459]], 'rgba(201,123,82,0.75)', { stroke: null, smooth: true });
  // blush of warmth
  ell(c, 900, 418, 22, 12, 'rgba(213,110,80,0.20)', 1, -0.2);
  ell(c, 1012, 414, 18, 10, 'rgba(213,110,80,0.14)', 1, 0.2);
  // front hair: swept hairline (lowered), short tapered side locks ending at the jaw — no chest-length curtain
  fillShape(c, [[858, 372], [866, 296], [910, 258], [972, 250], [1022, 278], [1042, 332], [1036, 380], [1012, 332], [996, 298], [948, 286], [904, 300], [876, 334], [868, 368]], '#c8bda2', { stroke: '#6e6650', lw: 3, smooth: true });
  fillShape(c, [[860, 362], [880, 386], [884, 442], [874, 486], [858, 448], [854, 392]], '#b3a992', { stroke: '#6e6650', lw: 2.5 });
  fillShape(c, [[1028, 362], [1046, 390], [1044, 446], [1034, 490], [1018, 446], [1018, 396]], '#a99f86', { stroke: '#6e6650', lw: 2.5 });
  c.strokeStyle = 'rgba(110,102,84,0.55)'; c.lineWidth = 2.2; c.lineCap = 'round';
  for (const [sx, sy, ex2, ey2] of [[900, 284, 892, 330], [950, 268, 946, 312], [1000, 282, 1006, 324], [868, 400, 872, 470]]) {
    c.beginPath(); c.moveTo(sx, sy); c.quadraticCurveTo(sx + 8, (sy + ey2) / 2, ex2, ey2); c.stroke();
  }
  rimStroke(c, [[1042, 332], [1056, 470], [1036, 548]], 6.5, 0.95);
  rimStroke(c, [[978, 200], [1022, 232]], 5, 0.8);
  c.restore();
}

// ---------------- LINH (5 years old, cradled) ----------------
function drawLinhHead(c, t) {
  const breathe = Math.sin(t * 1.35 + 1.1) * 2.2;
  c.save(); c.translate(0, breathe);
  const hx = 1112, hy = 582;
  // bob hair mass behind the face, down past the chin
  fillShape(c, [[hx - 104, hy + 66], [hx - 108, hy - 28], [hx - 78, hy - 84], [hx - 14, hy - 108], [hx + 56, hy - 100], [hx + 96, hy - 52], [hx + 104, hy + 40], [hx + 88, hy + 88], [hx + 40, hy + 102], [hx - 44, hy + 100], [hx - 88, hy + 86]], '#15161c', { stroke: '#0b0b0c', lw: 3.5, smooth: true });
  // neck sliver into the blanket collar (collar fold drawn over its base at the end — no severed block)
  fillShape(c, [[hx - 26, hy + 78], [hx + 26, hy + 76], [hx + 30, hy + 106], [hx - 30, hy + 108]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  // face: round child face turned up-left toward grandmother, chin left of centre
  const face = [[hx - 72, hy - 6], [hx - 62, hy - 52], [hx - 24, hy - 74], [hx + 30, hy - 72], [hx + 64, hy - 42], [hx + 74, hy + 8], [hx + 62, hy + 52], [hx + 30, hy + 82], [hx - 8, hy + 90], [hx - 44, hy + 76], [hx - 68, hy + 40]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[hx + 30, hy - 72], [hx + 64, hy - 42], [hx + 74, hy + 8], [hx + 62, hy + 52], [hx + 34, hy + 80], [hx + 44, hy + 6], [hx + 40, hy - 40]], 'rgba(184,106,66,0.38)', { stroke: null, smooth: true });
  ell(c, hx - 44, hy + 34, 20, 12, 'rgba(226,120,88,0.28)', 1, -0.3); // warm cheek blush
  c.restore();
  // brows soft arcs
  strokePts(c, [[hx - 52, hy - 14], [hx - 34, hy - 22], [hx - 16, hy - 16]], '#1c1713', 6.5);
  strokePts(c, [[hx + 14, hy - 18], [hx + 34, hy - 24], [hx + 52, hy - 16]], '#1c1713', 6.5);
  // closed listening eyes: serene curved lash lines with tiny lashes
  c.strokeStyle = '#17110a'; c.lineWidth = 5; c.lineCap = 'round';
  c.beginPath(); c.moveTo(hx - 54, hy + 2); c.quadraticCurveTo(hx - 35, hy + 13, hx - 15, hy + 2); c.stroke();
  c.beginPath(); c.moveTo(hx + 13, hy + 1); c.quadraticCurveTo(hx + 33, hy + 12, hx + 53, hy + 1); c.stroke();
  c.lineWidth = 2.4;
  for (const [lx, ly] of [[hx - 48, hy + 8], [hx - 35, hy + 11], [hx - 22, hy + 8], [hx + 20, hy + 8], [hx + 33, hy + 11], [hx + 46, hy + 7]]) {
    c.beginPath(); c.moveTo(lx, ly); c.lineTo(lx - 2, ly + 7); c.stroke();
  }
  // small nose + contented smile
  strokePts(c, [[hx - 2, hy + 14], [hx - 8, hy + 38]], 'rgba(160,96,52,0.7)', 3, { smooth: false });
  strokePts(c, [[hx - 18, hy + 60], [hx - 1, hy + 66], [hx + 17, hy + 59]], '#8a4f2c', 3.6);
  // (no visible ear: the bob covers it — rev1's ear read as a coin on the cheek)
  // front hair: fringe sweep + pointed side locks (same bob as s01 Linh, younger)
  fillShape(c, [[hx - 100, hy - 20], [hx - 92, hy - 74], [hx - 44, hy - 100], [hx + 22, hy - 104], [hx + 76, hy - 84], [hx + 98, hy - 40], [hx + 96, hy + 6], [hx + 74, hy - 34], [hx + 54, hy - 62], [hx + 6, hy - 70], [hx - 42, hy - 62], [hx - 70, hy - 38], [hx - 80, hy - 8]], '#1b1c24', { stroke: '#0b0b0c', lw: 3, smooth: true });
  fillShape(c, [[hx - 102, hy - 6], [hx - 84, hy + 8], [hx - 88, hy + 72], [hx - 96, hy + 96], [hx - 106, hy + 58], [hx - 108, hy + 16]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  fillShape(c, [[hx + 88, hy - 2], [hx + 104, hy + 16], [hx + 102, hy + 78], [hx + 92, hy + 100], [hx + 82, hy + 58], [hx + 84, hy + 16]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  rimStroke(c, [[hx + 74, hy - 88], [hx + 98, hy - 40], [hx + 104, hy + 40]], 6, 0.9);
  // tiny cream bow on the right bob lock
  ell(c, hx + 88, hy - 24, 11, 7, '#f3e2b8', 1, 0.7, '#6b4a2a', 2);
  ell(c, hx + 102, hy - 14, 11, 7, '#f3e2b8', 1, -0.2, '#6b4a2a', 2);
  ell(c, hx + 95, hy - 19, 4.5, 4.5, P.crimsonBright, 1, 0, '#6b4a2a', 1.8);
  // sage inner-garment neckline under the chin (a small V, tucked behind the cream blanket fold below)
  fillShape(c, [[hx - 32, hy + 86], [hx + 32, hy + 84], [hx + 18, hy + 124], [hx - 20, hy + 126]], P.sageLight, { lw: 2.5 });
  strokePts(c, [[hx - 32, hy + 86], [hx - 2, hy + 118], [hx + 32, hy + 84]], '#f3e2b8', 3.5, { smooth: false });
  c.restore();
}

// ---------------- the cradle (grandmother + child) ----------------
function drawCradle(c, t) {
  const breathe = Math.sin(t * 1.05) * 3;
  const rock = Math.sin(t * 0.65) * 0.011;
  c.save(); c.translate(960, 930); c.rotate(rock); c.translate(-960, -930);
  c.save(); c.translate(0, breathe);
  // neck (short, mostly under the chin shadow)
  fillShape(c, [[922, 452], [990, 450], [998, 548], [914, 552]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  fillShape(c, [[922, 452], [990, 450], [994, 496], [918, 500]], P.skinShadow, { stroke: null });
  // torso robe: sage tunic, shoulders high, cropped by the frame bottom
  fillShape(c, [[706, 1092], [728, 760], [772, 600], [840, 536], [1082, 534], [1150, 604], [1192, 770], [1204, 1092], [956, 1092]], P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[1082, 534], [1150, 604], [1192, 770], [1204, 1092], [1088, 1092], [1084, 760], [1076, 620]], P.sageDark, { stroke: null, smooth: true });
  fillShape(c, [[772, 600], [840, 536], [920, 522], [916, 1092], [724, 1092], [728, 760]], '#527a52', { stroke: null, smooth: true });
  rimStroke(c, [[1150, 604], [1192, 770], [1204, 1000]], 7, 0.85);
  // cream inner collar V (wide and shallow, sits under the chin shadow)
  fillShape(c, [[892, 542], [968, 538], [1002, 600], [960, 632], [918, 594]], '#e9dcbc', { lw: 3 });
  // crimson shawl: a band over her right shoulder (viewer-left) tucked under the bundle,
  // continuing narrower below it — rev1's wide triangle read as an apron bib
  fillShape(c, [[782, 592], [882, 548], [948, 622], [986, 760], [952, 1092], [842, 1092], [764, 790]], P.crimsonDark, { lw: 3.5, smooth: true });
  fillShape(c, [[782, 592], [882, 548], [914, 596], [838, 668], [792, 652]], P.crimson, { stroke: null, smooth: true });
  strokePts(c, [[882, 552], [946, 626], [982, 756]], P.gold, 5, { smooth: false });
  strokePts(c, [[860, 900], [852, 1092]], 'rgba(30,10,8,0.5)', 4, { smooth: false });
  // robe folds below the bundle
  strokePts(c, [[780, 900], [772, 1092]], 'rgba(24,36,26,0.55)', 5, { smooth: false });
  strokePts(c, [[1140, 900], [1150, 1092]], 'rgba(24,36,26,0.55)', 5, { smooth: false });
  // supporting arms (sleeves) reaching to cradle the bundle
  fillShape(c, [[762, 566], [832, 548], [848, 700], [818, 838], [756, 812], [738, 668]], P.sageDark, { lw: 4, smooth: true });
  fillShape(c, [[762, 566], [832, 548], [844, 640], [786, 648], [748, 620]], P.sageGreen, { stroke: null, smooth: true });
  rimStroke(c, [[762, 566], [748, 700]], 6, 0.8);
  fillShape(c, [[1112, 556], [1182, 596], [1214, 720], [1180, 830], [1122, 780], [1106, 654]], P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[1112, 556], [1182, 596], [1200, 680], [1140, 676], [1108, 620]], P.sageLight, { stroke: null, smooth: true });
  rimStroke(c, [[1182, 596], [1214, 720]], 6, 0.8);
  // grandmother head over the hair mass / torso
  drawGrandmotherHead(c, t);
  // ---- the blanket bundle: crimson body, sage fold over the legs ----
  const bundle = [[842, 692], [930, 624], [1064, 616], [1164, 652], [1212, 726], [1196, 818], [1108, 878], [968, 890], [870, 858], [822, 782]];
  fillShape(c, bundle, P.crimson, { lw: 4.5, smooth: true });
  c.save(); traceSmooth(c, bundle); c.clip();
  fillShape(c, [[842, 692], [930, 624], [1000, 610], [996, 890], [968, 890], [870, 858], [822, 782]], P.crimsonBright, { stroke: null, smooth: true });
  fillShape(c, [[1120, 640], [1164, 652], [1212, 726], [1196, 818], [1108, 878], [1050, 800], [1058, 700]], P.crimsonDark, { stroke: null, smooth: true });
  // cream diamond motif rows on the crimson blanket
  c.fillStyle = 'rgba(251,245,217,0.75)';
  for (let r = 0; r < 3; r++) {
    for (let i = 0; i < 6; i++) {
      const dx = 880 + i * 52 + (r % 2) * 24, dy = 688 + r * 58;
      c.save(); c.translate(dx, dy); c.rotate(Math.PI / 4); c.fillRect(-6, -6, 12, 12); c.restore();
    }
  }
  // sage fold over the child's legs: a flat diagonal band in LIGHT sage so it stays
  // distinct from grandmother's darker sage forearm crossing below it (rev2 fix)
  fillShape(c, [[1006, 768], [1116, 738], [1196, 782], [1184, 832], [1104, 866], [1018, 836]], P.sageLight, { lw: 3.5, smooth: true });
  fillShape(c, [[1006, 768], [1116, 738], [1152, 762], [1072, 802], [1014, 806]], '#8ab87e', { stroke: null, smooth: true });
  c.fillStyle = 'rgba(251,245,217,0.55)';
  for (const [dx, dy] of [[1072, 786], [1130, 796], [1102, 828], [1160, 824]]) { c.beginPath(); c.arc(dx, dy, 5, 0, Math.PI * 2); c.fill(); }
  // blanket top edge fold tucked under Linh's chin
  fillShape(c, [[986, 652], [1064, 630], [1140, 648], [1132, 696], [1058, 714], [992, 700]], '#f3e2b8', { lw: 3, smooth: true });
  c.restore();
  rimStroke(c, [[930, 624], [1064, 616], [1164, 652]], 6, 0.7);
  // Linh's small hand peeking from the blanket opening, left of the sage fold
  ell(c, 992, 752, 27, 17, P.crimsonDark, 1, -0.3, null);
  ell(c, 996, 754, 20, 13, P.skinLight, 1, -0.35, '#6b4a2a', 2.4);
  strokePts(c, [[984, 746], [996, 753], [1008, 747]], 'rgba(120,70,36,0.6)', 2.4);
  strokePts(c, [[986, 758], [998, 764], [1009, 758]], 'rgba(120,70,36,0.5)', 2);
  // Linh's head resting against grandmother's chest
  drawLinhHead(c, t);
  // grandmother's FOREARMS in front of the bundle (she cradles from underneath):
  // sleeve bands run over the blanket to the hands — rev1's gold cuffs drawn over the
  // hands read as brown cards held in mid-air, so cuffs are now bands BEHIND the hands
  fillShape(c, [[796, 782], [862, 826], [920, 858], [900, 898], [824, 864], [780, 822]], P.sageDark, { lw: 3.5, smooth: true });
  fillShape(c, [[796, 782], [862, 826], [892, 848], [838, 838], [792, 812]], P.sageGreen, { stroke: null, smooth: true });
  fillShape(c, [[1162, 830], [1228, 808], [1224, 724], [1168, 726], [1158, 788]], P.sageGreen, { lw: 3.5, smooth: true });
  fillShape(c, [[1162, 830], [1228, 808], [1226, 764], [1172, 768], [1160, 800]], P.sageDark, { stroke: null, smooth: true });
  // gold wrist bands, drawn before the hands so the hands overlap them
  fillShape(c, [[886, 836], [922, 854], [912, 878], [876, 860]], P.gold, { lw: 2.5 });
  fillShape(c, [[1170, 712], [1222, 708], [1224, 732], [1172, 736]], P.gold, { lw: 2.5 });
  // hands supporting the bundle from below-left and steadying its right edge
  ell(c, 922, 868, 31, 20, P.skinLight, 1, 0.2, '#6b4a2a', 3);
  fingerCurl(c, [[900, 852, 0.45], [922, 858, 0.2], [942, 866, 0.0]]);
  ell(c, 1198, 718, 29, 19, P.skinLight, 1, -0.45, '#6b4a2a', 3);
  fingerCurl(c, [[1178, 704, -0.8], [1196, 712, -0.6], [1212, 722, -0.4]]);
  c.restore();
  c.restore();
}

// ---------------- warm wash over the figures (front of cone) ----------------
function drawLightWash(c, t) {
  conePath(c, 0.86, 1000);
  const g = c.createLinearGradient(0, -30, 0, 1000);
  g.addColorStop(0, 'rgba(255,242,196,0.16)');
  g.addColorStop(0.6, 'rgba(251,230,178,0.05)');
  g.addColorStop(1, 'rgba(251,230,178,0.01)');
  c.fillStyle = g; c.fill();
  // drifting dust motes inside the beam, in front of the figures
  for (const d of dust) {
    const yy = 40 + ((d.y - 40 + t * d.sp) % 830);
    const xx = d.x + Math.sin(t * 0.6 + d.ph) * 9;
    const a = 0.25 + 0.45 * (0.5 + 0.5 * Math.sin(t * 1.4 + d.ph * 2));
    ell(c, xx, yy, d.r, d.r, '#ffe9a8', a);
  }
}

// ---------------- blurred foreground (rack-focus DOF layer) ----------------
function drawForegroundDOF(c, t) {
  drawBlurredLayer(c, 10, () => {
    // out-of-focus hanging leaves, top corners (deep green, a touch lighter than the night so the DOF layer reads)
    c.save(); c.globalAlpha = 0.95; c.fillStyle = '#162a1c';
    for (const [x, y, r] of [[30, -16, 185], [205, -34, 135], [1885, -20, 190], [1725, -28, 130]]) {
      c.beginPath(); c.ellipse(x, y, r, r * 0.52, 0.4, 0, Math.PI * 2); c.fill();
    }
    // trailing vines from the top corners
    c.strokeStyle = '#162a1c'; c.lineWidth = 15; c.lineCap = 'round';
    c.beginPath(); c.moveTo(70, -30); c.quadraticCurveTo(98 + Math.sin(t * 0.5) * 6, 120, 80, 250); c.stroke();
    c.beginPath(); c.moveTo(1860, -30); c.quadraticCurveTo(1832 + Math.cos(t * 0.55) * 6, 120, 1852, 240); c.stroke();
    // foreground reeds + corner mounds along the bottom
    c.fillStyle = '#14261a';
    c.beginPath(); c.ellipse(60, 1105, 190, 60, 0, 0, Math.PI * 2); c.fill();
    c.beginPath(); c.ellipse(1870, 1105, 190, 60, 0, 0, Math.PI * 2); c.fill();
    c.strokeStyle = '#14261a'; c.lineWidth = 10;
    for (let i = 0; i < 7; i++) {
      const x0 = 26 + i * 34, sway = Math.sin(t * 0.8 + i * 1.4) * 8;
      c.beginPath(); c.moveTo(x0, 1120); c.quadraticCurveTo(x0 + 8 + sway * 0.4, 1000, x0 + 16 + sway, 922 + (i % 3) * 26); c.stroke();
    }
    for (let i = 0; i < 7; i++) {
      const x0 = 1900 - i * 34, sway = Math.sin(t * 0.75 + i * 1.7) * 8;
      c.beginPath(); c.moveTo(x0, 1120); c.quadraticCurveTo(x0 - 8 + sway * 0.4, 1005, x0 - 16 + sway, 932 + (i % 3) * 24); c.stroke();
    }
    c.restore();
  });
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = BG; ctx.fillRect(0, 0, W, H);
  const push = lerp(1.00, 1.12, easeInOutCubic(clamp(tt / 6, 0, 1)));
  ctx.save();
  ctx.translate(960, 560); ctx.scale(push, push); ctx.translate(-960, -560);
  drawNightBg(ctx, tt);
  drawSpotlightBack(ctx, tt);
  drawDriftingMotifs(ctx, tt);
  drawCradle(ctx, tt);
  drawLightWash(ctx, tt);
  drawForegroundDOF(ctx, tt);
  ctx.restore();
  // vignette
  const vg = ctx.createRadialGradient(960, 540, 560, 960, 540, 1320);
  vg.addColorStop(0, 'rgba(4,7,11,0)'); vg.addColorStop(1, 'rgba(4,7,11,0.52)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  // whispered caption, fading in as bà begins the story
  const capA = ss(2.2, 3.4, tt);
  if (capA > 0.02) {
    label(ctx, 'Đêm trăng, lời bà kể…', 92, 992, { size: 36, align: 'left', alpha: capA * 0.92, weight: 400 });
  }
  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
