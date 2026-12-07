// hbt-s09 "Cuội & Cây Đa Lớn (Cyan Sky Heroic Tableau)" — Tưởng Giới teaser shot 9.
// 1920x1080, 24 fps, 6.0 s. Deterministic: window.renderAt(t) is a pure function
// of t; all randomness is seeded at init via mulberry32 (outside renderAt).
// 0.0-2.2 s crisp profile CU of Linh (ref #14) against pale cyan sky, arm raised
// holding the glowing gold Tortoise Shell -> HARD CUT at 2.2 s ->
// 2.2-6.0 s wide low-angle heroic tableau (ref #19): Linh + Chú Cuội resolute
// before the monumental Banyan (Cây Đa Lớn) under a luminous white sun,
// golden light radiating from the root seal at the trunk base.
import {
  PALETTE as P, mulberry32, clamp, lerp, easeInOutCubic,
  drawMeanderBand, drawCornerBadge, drawBlurredLayer,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
canvas.width = W; canvas.height = H;
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const CYAN = '#caebe4';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

// ---------------- generic path helpers (house style, cf. s01) ----------------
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
function rimStroke(c, pts, width = 6, alpha = 0.9, smooth = false) {
  strokePts(c, pts, P.whiteRim, width, { alpha, smooth });
}
function puffPath(c, cx, cy, rx, ry, ph) {
  // scalloped canopy puff: radius modulated around the ellipse so blobs never read as plain ovals
  c.beginPath();
  const N = 28, pts = [];
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2;
    const f = 1 + 0.13 * Math.sin(3 * a + ph) + 0.08 * Math.sin(5 * a + ph * 1.7) + 0.045 * Math.sin(8 * a + ph * 3.1);
    pts.push([cx + Math.cos(a) * rx * f, cy + Math.sin(a) * ry * f]);
  }
  traceSmooth(c, pts);
}
function fillPuff(c, cx, cy, rx, ry, col, ph, lw = 3.5) {
  c.save(); puffPath(c, cx, cy, rx, ry, ph);
  c.fillStyle = col; c.fill();
  c.strokeStyle = OLIVE; c.lineWidth = lw; c.lineJoin = 'round'; c.stroke();
  c.restore();
}

// ---------------- seeded init detail (never inside renderAt) ----------------
const goldMotes = [];
{
  const rng = mulberry32(20261209);
  for (let i = 0; i < 26; i++) {
    goldMotes.push({
      bx: 260 + rng() * 980, by: 120 + rng() * 560,
      r: 2 + rng() * 4.5, ph: rng() * Math.PI * 2, sp: 0.5 + rng() * 0.9,
    });
  }
}
const sealMotes = [];
{
  const rng = mulberry32(771202);
  for (let i = 0; i < 34; i++) {
    sealMotes.push({
      off: rng(), spread: (rng() - 0.5) * 2, r: 2 + rng() * 4,
      sp: 0.14 + rng() * 0.16, ph: rng() * Math.PI * 2,
    });
  }
}
const canopyLeafDots = [];
{
  const rng = mulberry32(4509);
  for (let i = 0; i < 46; i++) {
    canopyLeafDots.push({ x: 330 + rng() * 1300, y: 60 + rng() * 210, r: 3 + rng() * 7, ph: rng() * 6 });
  }
}

// ---------------- shared character bits ----------------
function drawEye(c, ex, ey, ew, eh, gazeDx, gazeDy = 0, iris = '#33200f') {
  c.save();
  const almond = [[ex - ew, ey], [ex - ew * 0.3, ey - eh], [ex + ew * 0.55, ey - eh * 0.7], [ex + ew, ey], [ex + ew * 0.35, ey + eh * 0.8], [ex - ew * 0.42, ey + eh * 0.8]];
  traceSmooth(c, almond);
  c.fillStyle = '#fff9ea'; c.fill(); c.strokeStyle = 'rgba(30,20,10,0.8)'; c.lineWidth = 2; c.stroke();
  c.save(); traceSmooth(c, almond); c.clip();
  ell(c, ex + gazeDx, ey + gazeDy - eh * 0.25, ew * 0.4, eh * 1.25, iris, 1);
  ell(c, ex + gazeDx - ew * 0.15, ey + gazeDy - eh * 0.7, 3.2, 3.2, '#ffffff', 0.95);
  c.restore();
  c.beginPath(); c.moveTo(ex - ew - 2, ey - 1);
  c.quadraticCurveTo(ex, ey - eh * 1.7, ex + ew + 3, ey - eh * 0.4);
  c.strokeStyle = '#17110a'; c.lineWidth = 4.5; c.lineCap = 'round'; c.stroke();
  c.beginPath(); c.moveTo(ex - ew * 0.8, ey - eh * 1.8);
  c.quadraticCurveTo(ex, ey - eh * 2.3, ex + ew * 0.8, ey - eh * 1.6);
  c.strokeStyle = 'rgba(146,84,44,0.5)'; c.lineWidth = 2; c.stroke();
  c.restore();
}
function browKite(c, pts, col = '#1c1713') {
  fillShape(c, pts, col, { stroke: null, smooth: true });
}
function drawShellAt(c, cx, cy, rx, ry, t, phase = 0) {
  const glow = 0.78 + 0.22 * Math.sin(t * 2.6 + phase);
  const R = Math.max(rx, ry);
  const rg = c.createRadialGradient(cx, cy, R * 0.2, cx, cy, R * 2.3 * glow);
  rg.addColorStop(0, 'rgba(255,238,170,0.75)');
  rg.addColorStop(0.5, 'rgba(240,190,90,0.26)');
  rg.addColorStop(1, 'rgba(240,190,90,0)');
  c.save(); c.fillStyle = rg; c.fillRect(cx - R * 2.4, cy - R * 2.4, R * 4.8, R * 4.8); c.restore();
  c.save();
  c.beginPath(); c.ellipse(cx, cy, rx, ry, -0.06, 0, Math.PI * 2); c.clip();
  c.fillStyle = '#a86f36'; c.fillRect(cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, ry * 2.4);
  const u = rx, v = ry;
  fillShape(c, [[cx - u, cy - v * 0.24], [cx - u * 0.5, cy - v * 0.95], [cx + u * 0.06, cy - v * 0.85], [cx + u * 0.02, cy - v * 0.22], [cx - u * 0.46, cy - v * 0.03]], '#c08a44', { stroke: OLIVE, lw: 3 });
  fillShape(c, [[cx + u * 0.06, cy - v * 0.85], [cx + u * 0.66, cy - v * 0.7], [cx + u * 0.95, cy - v * 0.2], [cx + u * 0.46, cy + v * 0.06], [cx + u * 0.02, cy - v * 0.22]], '#9c6a30', { stroke: OLIVE, lw: 3 });
  fillShape(c, [[cx - u * 0.46, cy - v * 0.03], [cx + u * 0.02, cy - v * 0.22], [cx + u * 0.46, cy + v * 0.06], [cx + u * 0.36, cy + v * 0.48], [cx - u * 0.36, cy + v * 0.48]], '#b97b47', { stroke: OLIVE, lw: 3 });
  fillShape(c, [[cx - u * 0.88, cy + v * 0.24], [cx - u * 0.36, cy + v * 0.48], [cx + u * 0.36, cy + v * 0.48], [cx + u * 0.74, cy + v * 0.28], [cx + u * 0.53, cy + v * 0.9], [cx - u * 0.53, cy + v * 0.9]], '#a8763a', { stroke: OLIVE, lw: 3 });
  ell(c, cx - u * 0.44, cy - v * 0.52, u * 0.39, v * 0.2, 'rgba(255,240,190,0.20)', 1, -0.4);
  c.save(); c.globalAlpha = 0.45 + 0.45 * glow; c.strokeStyle = '#ffe9a8'; c.lineWidth = Math.max(2.5, rx * 0.028); c.lineCap = 'round';
  c.beginPath(); c.moveTo(cx - u * 0.15, cy - v * 0.66); c.lineTo(cx - u * 0.24, cy - v * 0.3); c.stroke();
  c.beginPath(); c.moveTo(cx - u * 0.24, cy - v * 0.3); c.lineTo(cx - u * 0.03, cy - v * 0.05); c.stroke();
  c.restore();
  c.save(); c.strokeStyle = 'rgba(110,69,25,0.8)'; c.lineWidth = Math.max(2, rx * 0.025);
  c.beginPath(); c.arc(cx + u * 0.02, cy + v * 0.16, rx * 0.11, 0, Math.PI * 1.7); c.stroke();
  c.beginPath(); c.arc(cx + u * 0.02, cy + v * 0.16, rx * 0.055, Math.PI * 0.5, Math.PI * 2.2); c.stroke(); c.restore();
  c.restore();
  c.beginPath(); c.ellipse(cx, cy, rx, ry, -0.06, 0, Math.PI * 2);
  c.strokeStyle = OLIVE; c.lineWidth = Math.max(3.5, rx * 0.035); c.stroke();
  c.save(); c.strokeStyle = 'rgba(255,249,234,0.85)'; c.lineWidth = Math.max(3, rx * 0.032);
  c.beginPath(); c.ellipse(cx, cy, rx * 0.96, ry * 0.96, -0.06, Math.PI * 1.08, Math.PI * 1.58); c.stroke(); c.restore();
}
function gripFingers(c, cx, cy, rx, ry, angles, inward = 0.84) {
  // fingers grouped at the gripping hand, curling over the rim onto the shell FACE:
  // centres pulled inward so most of each finger lies on the face, tips crossing the rim
  for (const a of angles) {
    const fx = cx + Math.cos(a) * rx * inward, fy = cy + Math.sin(a) * ry * inward;
    c.save(); c.translate(fx, fy); c.rotate(a);
    ell(c, 0, 0, ry * 0.21, rx * 0.072, P.skinLight, 1, 0, '#6b4a2a', 2.2); c.restore();
  }
}

// ================================================================
// PHASE A (0.0-2.2s): profile CU — Linh fiercely upward, shell raised
// ================================================================
function drawProfileCU(c, t) {
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#bfe9e0'); g.addColorStop(0.45, CYAN); g.addColorStop(0.8, '#e2f6ef'); g.addColorStop(1, '#eefaf2');
  c.fillStyle = g; c.fillRect(-120, -120, W + 240, H + 240);
  const sg = c.createRadialGradient(560, 290, 60, 560, 290, 820);
  sg.addColorStop(0, 'rgba(255,252,230,0.75)'); sg.addColorStop(0.4, 'rgba(255,244,190,0.28)'); sg.addColorStop(1, 'rgba(255,244,190,0)');
  c.fillStyle = sg; c.fillRect(-300, -300, 2400, 1500);
  const hg = c.createRadialGradient(1180, 360, 60, 1180, 360, 620);
  hg.addColorStop(0, 'rgba(255,255,244,0.5)'); hg.addColorStop(1, 'rgba(255,255,244,0)');
  c.fillStyle = hg; c.fillRect(480, -200, 1500, 1300);
  c.save(); c.strokeStyle = 'rgba(72,74,49,0.55)'; c.lineWidth = 3; c.lineCap = 'round';
  for (const [bx, by, s, sp] of [[1480, 240, 16, 10], [1605, 300, 12, 8], [1390, 320, 10, 6]]) {
    const flap = Math.sin(t * 2.2 + bx) * 4, x = bx + t * sp;
    c.beginPath(); c.moveTo(x - s, by + flap * 0.4); c.quadraticCurveTo(x - s * 0.3, by - 7 - flap, x, by);
    c.quadraticCurveTo(x + s * 0.3, by - 7 - flap, x + s, by + flap * 0.4); c.stroke();
  }
  c.restore();

  drawBlurredLayer(c, 5, (cc) => {
    fillShape(cc, [[-120, 990], [260, 920], [640, 962], [1040, 925], [1460, 968], [2040, 930], [2040, 1200], [-120, 1200]],
      'rgba(122,146,120,0.5)', { stroke: null, smooth: true });
    fillShape(cc, [[-120, 1040], [420, 985], [1020, 1022], [1560, 990], [2040, 1028], [2040, 1200], [-120, 1200]],
      'rgba(96,118,96,0.55)', { stroke: null, smooth: true });
  });

  // (trailing wind strands removed in rev3 stills check: uniform strokes read as
  // chopsticks against the sky; the hair mass + bun carry the silhouette cleanly)

  // ---- raised arm: bent two-segment sleeve, shoulder -> elbow -> wrist ----
  // outer edge (rim side): shoulder (948,750) -> elbow (784,563) -> wrist (612,365)
  // inner edge: wrist (538,425) -> elbow (697,635) -> shoulder (852,830)
  fillShape(c, [[948, 750], [784, 563], [612, 365], [572, 338], [538, 425], [697, 635], [852, 830]],
    P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[784, 563], [697, 635], [538, 425], [572, 338], [612, 365]], '#641616', { stroke: null, smooth: true });
  rimStroke(c, [[612, 365], [784, 563], [948, 750]], 7, 0.9);
  // white cuff (near hand) + gold wrist band, bands across the forearm axis
  fillShape(c, [[621, 360], [641, 384], [561, 450], [541, 426]], '#fff3da', { lw: 3 });
  fillShape(c, [[635, 390], [655, 414], [575, 480], [555, 456]], P.gold, { lw: 3 });

  // ---- torso: crimson robe, small white V collar, gold breastplate ----
  fillShape(c, [[815, 1200], [845, 900], [905, 775], [1005, 715], [1155, 710], [1270, 785], [1340, 950], [1355, 1200]],
    P.crimson, { lw: 4.5, smooth: true });
  fillShape(c, [[1155, 710], [1270, 785], [1340, 950], [1355, 1200], [1215, 1200], [1205, 880]], '#641616', { stroke: null, smooth: true });
  rimStroke(c, [[1270, 785], [1340, 950]], 7, 0.85);
  // neck (short, throat slanting back; top edge tucked UNDER the jaw so no sky shows through)
  fillShape(c, [[985, 645], [1108, 618], [1128, 725], [1028, 738]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  fillShape(c, [[985, 645], [1108, 618], [1116, 670], [1005, 685]], P.skinShadow, { stroke: null });
  // white inner robe V opening down the chest (sharp triangle) + crimson collar band
  fillShape(c, [[1035, 725], [1115, 720], [1078, 838]], '#fff6e0', { lw: 3 });
  strokePts(c, [[1035, 725], [1078, 838], [1115, 720]], P.crimsonBright, 9, { smooth: false });
  // pauldron on the raised-arm shoulder (three tapered gold bands on the shoulder slope)
  fillShape(c, [[1002, 722], [858, 788], [865, 832], [998, 772]], P.goldBright, { lw: 3.5 });
  fillShape(c, [[998, 768], [868, 830], [878, 872], [992, 815]], P.gold, { lw: 3.5 });
  fillShape(c, [[990, 812], [882, 870], [895, 908], [982, 855]], '#a86f36', { lw: 3.5 });
  rimStroke(c, [[858, 788], [1002, 722]], 8, 0.95);
  // gold breastplate: curved neckline band, tapering sides, diagonal geometric seams
  const plate = [[945, 888], [1085, 908], [1225, 882], [1288, 1035], [1305, 1200], [930, 1200], [905, 1045]];
  fillShape(c, plate, P.gold, { lw: 4.5 });
  fillShape(c, [[945, 888], [1085, 908], [1090, 1200], [930, 1200], [905, 1045]], '#c98f45', { stroke: null });
  fillShape(c, [[1225, 882], [1085, 908], [1090, 1200], [1305, 1200], [1288, 1035]], '#8a5a28', { stroke: null });
  c.save(); tracePoly(c, plate); c.clip();
  drawMeanderBand(c, 915, 992, 370, 46, '#6e4519', 5.5);
  c.restore();
  strokePts(c, [[945, 888], [1085, 908], [1225, 882]], P.goldBright, 11, { smooth: true });
  strokePts(c, [[910, 970], [1275, 950]], OLIVE, 4, { smooth: false });
  strokePts(c, [[1087, 910], [1090, 1200]], 'rgba(26,24,12,0.45)', 3.5, { smooth: false });
  for (const [rx, ry] of [[975, 932], [1200, 928]]) ell(c, rx, ry, 6, 6, '#5d3a14', 1);

  // ---- HEAD: profile facing LEFT, chin lifted, fierce upward gaze ----
  // back hair mass first (face overlaps its front edge)
  fillShape(c, [[1000, 230], [1070, 200], [1145, 220], [1200, 300], [1215, 440], [1195, 600], [1140, 710], [1085, 722], [1100, 560], [1105, 380], [1075, 275]],
    '#15161c', { stroke: '#0b0b0c', lw: 3.5, smooth: true });
  // topknot bun: flat dome seated low on the hair mass, gold band at its base
  ell(c, 1142, 232, 54, 36, '#15161c', 1, -0.28, '#0b0b0c', 3.5);
  c.save(); c.strokeStyle = P.gold; c.lineWidth = 7;
  c.beginPath(); c.ellipse(1142, 232, 54, 36, -0.28, Math.PI * 1.2, Math.PI * 1.85); c.stroke(); c.restore();

  // face profile (smooth trace; duplicated nose-tip point keeps the tip crisp).
  // Short bridge, lips+chin on one recessed plane ~30px behind the nose tip (no beak slope).
  const face = [
    [1008, 228], [975, 285], [948, 342], [936, 388], [948, 416],
    [902, 452], [878, 480], [878, 480], [912, 508],
    [905, 534], [900, 552], [916, 564], [904, 586],
    [920, 610], [942, 634], [982, 654], [1030, 642],
    [1068, 600], [1088, 505], [1086, 368], [1052, 258],
  ];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[1030, 642], [1068, 600], [1088, 505], [1058, 525], [1040, 618]], 'rgba(184,106,66,0.34)', { stroke: null, smooth: true });
  c.restore();
  // cream rim-light ON the lit profile edge: forehead -> nose, chin
  rimStroke(c, [[948, 342], [936, 388], [902, 452], [878, 480]], 6, 0.95);
  rimStroke(c, [[920, 610], [942, 634], [982, 654]], 5, 0.8);

  // fierce brow (low at nose, driving back-up) + eye gazing UP-LEFT
  browKite(c, [[940, 402], [992, 366], [1046, 378], [994, 400]]);
  drawEye(c, 985, 428, 34, 13, -14, -7);
  // nostril + tense mouth (on the lips/chin plane, ~x905-940)
  strokePts(c, [[906, 498], [922, 504]], 'rgba(120,62,32,0.8)', 3.5, { smooth: false });
  ell(c, 914, 502, 4.5, 3, '#7d3a1e', 0.9, 0.5);
  fillShape(c, [[912, 564], [934, 563], [926, 578], [914, 576]], 'rgba(150,52,40,0.85)', { stroke: null, smooth: true });
  strokePts(c, [[900, 554], [918, 565], [938, 560]], '#6e2418', 5);
  strokePts(c, [[918, 586], [936, 584]], 'rgba(160,70,45,0.7)', 3.5, { smooth: false });

  // front hair cap + sideburn lock (hair covers the ear in profile)
  fillShape(c, [[970, 268], [1005, 215], [1065, 202], [1120, 230], [1155, 305], [1162, 382], [1112, 335], [1080, 268], [1025, 252], [985, 272]],
    '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  fillShape(c, [[1078, 335], [1102, 430], [1094, 548], [1072, 522], [1072, 410]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  // crimson headband following the crown, front end tucked back ON the hair mass + gold edge
  strokePts(c, [[985, 278], [1022, 242], [1085, 240], [1135, 290]], P.crimsonBright, 19, { smooth: true });
  strokePts(c, [[992, 266], [1028, 232], [1088, 230], [1134, 282]], P.goldBright, 4, { smooth: true });
  // cream rim along the back-hair outline only (crown rim follows the bun arc above)
  rimStroke(c, [[1200, 300], [1215, 440], [1195, 600]], 7, 0.85);

  // ---- Tortoise Shell raised high, glowing; palm behind its lower-right rim,
  // fingers grouped at that hand, curling onto the shell face ----
  ell(c, 552, 348, 50, 31, P.skinLight, 1, -0.55, '#6b4a2a', 3);
  drawShellAt(c, 470, 245, 155, 138, t, 0);
  gripFingers(c, 470, 245, 155, 138, [0.22, 0.48, 0.74, 1.0], 0.85);

  for (const m of goldMotes) {
    const x = m.bx + Math.sin(t * m.sp + m.ph) * 22, y = m.by + Math.cos(t * m.sp * 0.8 + m.ph) * 16 - t * 4;
    ell(c, x, y, m.r, m.r, '#ffe9a8', 0.35 + 0.3 * (0.5 + 0.5 * Math.sin(t * 2.4 + m.ph * 2)));
  }

  // foreground rack-focus plane: blurred root/foliage along the bottom edge
  drawBlurredLayer(c, 9, (cc) => {
    fillShape(cc, [[-60, 1200], [-60, 1010], [300, 985], [560, 1030], [820, 1005], [820, 1200]],
      'rgba(42,69,46,0.85)', { stroke: null, smooth: true });
    fillShape(cc, [[1560, 1200], [1620, 1035], [1900, 1000], [1980, 1050], [1980, 1200]],
      'rgba(42,69,46,0.8)', { stroke: null, smooth: true });
    ell(cc, 180, 990, 130, 55, 'rgba(58,92,58,0.85)', 1, 0.3);
    ell(cc, 1780, 1010, 150, 60, 'rgba(58,92,58,0.85)', 1, -0.3);
  });
}

// ================================================================
// PHASE B (2.2-6.0s): low-angle heroic tableau + monumental Banyan
// ================================================================
function drawRootSeal(c, t, lt) {
  const cx = 960, cy = 972;
  const pulse = 0.5 + 0.5 * Math.sin(lt * 2.2);
  const rg = c.createRadialGradient(cx, cy, 10, cx, cy, 300);
  rg.addColorStop(0, `rgba(255,233,168,${0.36 + 0.16 * pulse})`);
  rg.addColorStop(0.55, `rgba(240,190,90,${0.15 + 0.07 * pulse})`);
  rg.addColorStop(1, 'rgba(240,190,90,0)');
  // pool clipped to an ellipse (a fillRect left a hard horizontal edge across the trunk)
  c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = rg;
  c.beginPath(); c.ellipse(cx, cy, 310, 190, 0, 0, Math.PI * 2); c.fill(); c.restore();
  c.save(); c.fillStyle = 'rgba(230,184,92,0.13)';
  c.beginPath(); c.ellipse(cx, cy, 138, 38, 0, 0, Math.PI * 2); c.fill(); c.restore();
  const rings = [[138, 38, '#b97b47', 5.5], [102, 28, '#e6b85c', 4.5], [66, 18, '#ffe9a8', 4]];
  for (const [rx, ry, col, lw] of rings) {
    c.save(); c.strokeStyle = col; c.lineWidth = lw;
    c.beginPath(); c.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); c.stroke(); c.restore();
  }
  c.save(); c.strokeStyle = '#7d4e24'; c.lineWidth = 4.5; c.lineCap = 'round';
  c.beginPath(); c.ellipse(cx, cy, 46, 13, 0, Math.PI * 0.15, Math.PI * 1.55); c.stroke();
  c.beginPath(); c.ellipse(cx, cy, 25, 8, 0, Math.PI * 1.1, Math.PI * 2.5); c.stroke(); c.restore();
  ell(c, cx, cy, 20 + pulse * 4, 8 + pulse * 2, '#fff6d8', 0.85 + 0.15 * pulse);
  c.save(); c.strokeStyle = '#7d4e24'; c.lineWidth = 3.5;
  for (let i = 0; i < 14; i++) {
    const a = (i / 14) * Math.PI * 2, x = cx + Math.cos(a) * 119, y = cy + Math.sin(a) * 33;
    c.beginPath(); c.moveTo(x, y - 5); c.lineTo(x, y + 5); c.stroke();
  }
  c.restore();
}
function drawSealRays(c, lt) {
  const cx = 960, cy = 958;
  c.save(); c.globalCompositeOperation = 'lighter';
  const angles = [-138, -116, -90, -64, -42];
  angles.forEach((deg, i) => {
    const a = (deg * Math.PI) / 180, len = 380 + ((i * 83) % 130);
    const wdt = 0.055 + 0.018 * Math.sin(lt * 1.4 + i * 1.7);
    const alpha = 0.035 + 0.035 * (0.5 + 0.5 * Math.sin(lt * 1.8 + i * 2.1));
    c.fillStyle = `rgba(255,236,175,${alpha})`;
    c.beginPath();
    c.moveTo(cx, cy);
    c.lineTo(cx + Math.cos(a - wdt) * len, cy + Math.sin(a - wdt) * len);
    c.lineTo(cx + Math.cos(a + wdt) * len, cy + Math.sin(a + wdt) * len);
    c.closePath(); c.fill();
  });
  c.restore();
}
function drawBanyanMonument(c, t, lt) {
  const sway = Math.sin(lt * 0.8) * 4;
  // (thick prop-root columns removed in rev2: at this scale they read as fence poles;
  // the banyan reads through the hanging aerial roots + root toes instead)
  // trunk: curved flare (concave waist, root bumps), never a straight cone
  fillShape(c, [[905, 400], [965, 388], [1020, 400], [1045, 560], [1062, 780], [1105, 985], [1000, 1010], [905, 1010], [845, 985], [862, 760], [878, 560]],
    '#6e4a28', { lw: 4.5, smooth: true });
  fillShape(c, [[905, 400], [962, 390], [960, 1010], [905, 1010], [845, 985], [862, 760], [878, 560]], '#86603a', { stroke: null, smooth: true });
  fillShape(c, [[1020, 400], [1045, 560], [1062, 780], [1105, 985], [1032, 998], [1022, 600]], '#54381e', { stroke: null, smooth: true });
  // wavy bark grooves following the trunk flare (not straight stripes)
  strokePts(c, [[912, 455], [898, 580], [905, 720], [888, 850], [882, 955]], 'rgba(37,39,26,0.5)', 5);
  strokePts(c, [[1010, 465], [1022, 610], [1014, 755], [1032, 880], [1046, 960]], 'rgba(37,39,26,0.45)', 5);
  // knot on the trunk face
  ell(c, 938, 645, 12, 17, '#54381e', 0.9, 0.3, OLIVE, 2);
  // root toes
  fillShape(c, [[848, 955], [752, 1002], [742, 1024], [868, 1012]], '#6e4a28', { lw: 3.5, smooth: true });
  fillShape(c, [[1092, 955], [1188, 1000], [1198, 1022], [1062, 1012]], '#54381e', { lw: 3.5, smooth: true });
  fillShape(c, [[908, 978], [882, 1028], [912, 1038], [946, 992]], '#7d5630', { lw: 3, smooth: true });
  fillShape(c, [[1012, 978], [1048, 1030], [1018, 1040], [982, 992]], '#7d5630', { lw: 3, smooth: true });
  // branches into the canopy
  strokePts(c, [[960, 420], [765, 305], [575, 240]], '#54381e', 32, { smooth: false });
  strokePts(c, [[965, 415], [1155, 300], [1345, 235]], '#54381e', 32, { smooth: false });
  strokePts(c, [[960, 405], [955, 255], [950, 155]], '#5d3f22', 28, { smooth: false });
  // canopy: scalloped puffs, back row darker, front row lit
  fillPuff(c, 560, 112, 195, 102, P.sageDark, 1.2);
  fillPuff(c, 1035, 88, 215, 106, P.sageDark, 2.6);
  fillPuff(c, 1345, 122, 185, 96, '#3c5c3c', 4.1);
  fillPuff(c, 430, 232, 185, 108, '#3c5c3c', 0.4);
  fillPuff(c, 668, 162, 228, 124, P.sageGreen, 1.9);
  fillPuff(c, 905, 132, 258, 136, P.sageGreen, 3.3);
  fillPuff(c, 1145, 150, 230, 124, '#527a52', 5.0);
  fillPuff(c, 1355, 205, 198, 110, P.sageGreen, 2.2);
  fillPuff(c, 565, 108, 158, 90, P.sageLight, 4.7);
  fillPuff(c, 1045, 82, 188, 100, P.sageLight, 0.9);
  fillPuff(c, 1252, 102, 168, 92, '#5d8a56', 3.8);
  // mid-layer puffs closing the gap between branch fork and canopy underside
  fillPuff(c, 695, 298, 155, 82, P.sageDark, 2.9);
  fillPuff(c, 962, 278, 175, 88, '#3c5c3c', 5.6);
  fillPuff(c, 1230, 298, 155, 82, P.sageDark, 1.1);
  // sunlit crown washes (inside puff bounds)
  ell(c, 700, 88, 140, 44, 'rgba(255,249,234,0.24)', 1, -0.15);
  ell(c, 1062, 72, 135, 42, 'rgba(255,249,234,0.26)', 1, -0.1);
  ell(c, 1225, 112, 88, 32, 'rgba(255,249,234,0.18)', 1, -0.2);
  // hanging aerial roots: clean strands with softly rounded ends (tips/leaves read as clutter here)
  for (let i = 0; i < 9; i++) {
    const x0 = 470 + i * 122, topY = 255 + (i % 3) * 20, len = 155 + ((i * 73) % 180);
    const sw = Math.sin(lt * 0.9 + i * 1.3) * 8;
    strokePts(c, [[x0, topY], [x0 - 9 + sw * 0.4, topY + len * 0.55], [x0 + sw, topY + len]], 'rgba(125,78,36,0.92)', 5.5);
  }
  for (const d of canopyLeafDots) {
    ell(c, d.x, d.y, d.r, d.r * 0.7, 'rgba(202,235,214,0.45)', 0.3 + 0.28 * Math.sin(lt * 1.6 + d.ph), 0.4);
  }
}
function drawCloud(c, x, y, s, alpha) {
  ell(c, x, y, 95 * s, 20 * s, '#ffffff', alpha);
  ell(c, x - 55 * s, y + 7 * s, 58 * s, 15 * s, '#ffffff', alpha * 0.9);
  ell(c, x + 62 * s, y + 6 * s, 64 * s, 16 * s, '#ffffff', alpha * 0.9);
  ell(c, x + 8 * s, y - 12 * s, 52 * s, 16 * s, '#ffffff', alpha);
}
function drawLinhWide(c, t, lt) {
  const breathe = Math.sin(lt * 1.25) * 2;
  c.save(); c.translate(0, breathe);
  c.translate(630, 1038); c.rotate(0.022); c.translate(-630, -1038); // weight-shift lean toward centre
  // long hair down the back (pointed tip) + cloak
  fillShape(c, [[556, 840], [552, 680], [570, 565], [605, 530], [660, 530], [698, 570], [714, 700], [706, 840], [635, 862]],
    '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  fillShape(c, [[540, 975], [552, 745], [582, 655], [700, 655], [732, 760], [738, 975]], P.crimsonDark, { lw: 3.5, smooth: true });
  // raised left arm (shell drawn over its hand at the end)
  fillShape(c, [[568, 712], [502, 648], [460, 562], [446, 522], [492, 502], [522, 592], [578, 665]], P.crimson, { lw: 4, smooth: true });
  rimStroke(c, [[446, 522], [460, 562], [502, 648]], 6, 0.9);
  fillShape(c, [[450, 542], [486, 517], [498, 547], [460, 574]], P.gold, { lw: 3 });
  // legs in a resolute stance (dark crimson trousers below the diagonal tunic hem)
  fillShape(c, [[585, 925], [622, 932], [620, 1028], [578, 1028]], '#641616', { lw: 3.5, smooth: true });
  fillShape(c, [[648, 932], [686, 925], [692, 1028], [652, 1028]], '#4f1d15', { lw: 3.5, smooth: true });
  ell(c, 598, 1036, 27, 11, '#2a1c12', 1, 0, OLIVE, 2);
  ell(c, 672, 1036, 27, 11, '#2a1c12', 1, 0, OLIVE, 2);
  // robe torso + skirt to a diagonal hem
  fillShape(c, [[548, 950], [558, 795], [578, 695], [628, 662], [682, 665], [706, 760], [714, 938]],
    P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[682, 665], [706, 760], [714, 938], [668, 945], [664, 760]], '#641616', { stroke: null, smooth: true });
  // white front panel (crimson/white)
  fillShape(c, [[600, 698], [656, 698], [668, 928], [590, 938]], '#fff6e0', { lw: 3.5, smooth: true });
  fillShape(c, [[656, 698], [668, 928], [632, 932], [634, 742]], '#e8d9b8', { stroke: null, smooth: true });
  // gold breastplate
  fillShape(c, [[568, 688], [688, 688], [700, 770], [688, 820], [628, 832], [570, 818], [556, 760]],
    P.gold, { lw: 4 });
  fillShape(c, [[568, 688], [628, 688], [628, 832], [570, 818], [556, 760]], '#c98f45', { stroke: null });
  fillShape(c, [[688, 688], [628, 688], [628, 832], [688, 820], [700, 770]], '#8a5a28', { stroke: null });
  c.save(); tracePoly(c, [[568, 688], [688, 688], [700, 770], [688, 820], [628, 832], [570, 818], [556, 760]]); c.clip();
  drawMeanderBand(c, 562, 756, 132, 30, '#6e4519', 3.5);
  c.restore();
  // gold belt over the white panel, following the waist curve, meander-woven
  fillShape(c, [[568, 844], [634, 838], [700, 842], [704, 870], [634, 876], [572, 872]], P.gold, { lw: 3, smooth: true });
  c.save(); traceSmooth(c, [[568, 844], [634, 838], [700, 842], [704, 870], [634, 876], [572, 872]]); c.clip();
  drawMeanderBand(c, 570, 840, 130, 30, '#6e4519', 3.5);
  c.restore();
  // pauldrons (left shoulder higher: asymmetry)
  fillShape(c, [[548, 682], [612, 660], [615, 690], [556, 715]], P.goldBright, { lw: 3 });
  fillShape(c, [[646, 664], [708, 684], [701, 716], [643, 694]], P.goldBright, { lw: 3 });
  rimStroke(c, [[548, 682], [612, 660]], 6, 0.95);
  rimStroke(c, [[646, 664], [708, 684]], 6, 0.95);
  // lowered right arm bent, fist at hip
  fillShape(c, [[684, 702], [724, 792], [736, 862], [700, 874], [670, 798], [662, 730]], P.crimson, { lw: 3.5, smooth: true });
  ell(c, 718, 880, 20, 17, P.skinLight, 1, 0.2, '#6b4a2a', 2.5);
  // hair side locks to shoulder length only (the long mass falls behind the body)
  fillShape(c, [[582, 555], [564, 665], [574, 742], [594, 700], [598, 600]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  fillShape(c, [[686, 555], [702, 665], [692, 742], [676, 700], [674, 600]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  // neck + head: 3/4 turned toward centre — near eye larger, far eye compressed, chin offset right
  fillShape(c, [[612, 628], [654, 624], [658, 682], [608, 684]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  const face = [[584, 602], [590, 544], [622, 526], [662, 542], [684, 586], [684, 636], [664, 666], [640, 678], [610, 668], [588, 638]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[662, 542], [684, 586], [684, 636], [664, 666], [654, 590]], 'rgba(184,106,66,0.42)', { stroke: null, smooth: true });
  c.restore();
  browKite(c, [[592, 580], [610, 567], [628, 576], [608, 585]]);
  browKite(c, [[640, 575], [662, 565], [676, 578], [656, 585]]);
  drawEye(c, 608, 596, 13, 6.5, -2, -2);   // far eye (compressed)
  drawEye(c, 652, 596, 17, 7.5, -2, -2);   // near eye
  strokePts(c, [[632, 600], [628, 624]], 'rgba(160,96,52,0.7)', 2.5, { smooth: false });
  strokePts(c, [[616, 648], [638, 652], [658, 646]], '#7d3327', 3.5);
  // hair cap + bun + crimson headband
  fillShape(c, [[580, 592], [584, 542], [612, 518], [650, 516], [678, 542], [688, 582], [664, 552], [632, 542], [602, 552], [590, 578]],
    '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  ell(c, 643, 513, 26, 16, '#15161c', 1, 0.2, '#0b0b0c', 3);
  c.save(); c.strokeStyle = P.gold; c.lineWidth = 4.5;
  c.beginPath(); c.ellipse(643, 513, 26, 16, 0.2, Math.PI * 1.1, Math.PI * 1.7); c.stroke(); c.restore();
  fillShape(c, [[586, 564], [682, 560], [684, 578], [588, 582]], P.crimsonBright, { lw: 2.5 });
  ell(c, 634, 570, 6, 5.5, P.goldBright, 1, 0, OLIVE, 1.8);
  rimStroke(c, [[678, 542], [688, 582]], 5, 0.9);
  // shell over the raised left hand (inside the lean transform): palm at the
  // shell's lower-right rim where the wrist meets it, fingers curling onto the face
  ell(c, 505, 542, 28, 17, P.skinLight, 1, -0.5, '#6b4a2a', 2.5);
  drawShellAt(c, 445, 490, 80, 71, t, 0.6);
  gripFingers(c, 445, 490, 80, 71, [0.35, 0.65, 0.95, 1.25], 0.84);
  c.restore();
}
function drawCuoiWide(c, t, lt) {
  const bob = Math.sin(lt * 1.1 + 1.2) * 2;
  c.save(); c.translate(0, bob);
  c.translate(1300, 1038); c.rotate(-0.018); c.translate(-1300, -1038); // lean toward Linh
  // staff (spearhead above his hand)
  strokePts(c, [[1438, 478], [1442, 740], [1448, 1028]], '#6b4a2a', 11, { smooth: false });
  strokePts(c, [[1443, 500], [1447, 740]], 'rgba(255,249,234,0.35)', 3.5, { smooth: false });
  fillShape(c, [[1438, 402], [1451, 444], [1445, 482], [1431, 482], [1425, 444]], P.goldBright, { lw: 2.5 });
  strokePts(c, [[1423, 488], [1453, 486]], P.goldShadow, 5, { smooth: false });
  // legs (dark sage trousers below the tunic hem)
  fillShape(c, [[1258, 898], [1292, 905], [1290, 1028], [1252, 1028]], P.sageDark, { lw: 3.5, smooth: true });
  fillShape(c, [[1318, 905], [1352, 898], [1358, 1028], [1320, 1028]], '#34523a', { lw: 3.5, smooth: true });
  ell(c, 1270, 1036, 26, 11, '#2a1c12', 1, 0, OLIVE, 2);
  ell(c, 1340, 1036, 26, 11, '#2a1c12', 1, 0, OLIVE, 2);
  // robe body, hem at mid-shin with diagonal cut
  fillShape(c, [[1208, 918], [1218, 795], [1248, 700], [1298, 668], [1352, 672], [1384, 760], [1394, 908]],
    P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[1352, 672], [1384, 760], [1394, 908], [1344, 914], [1340, 770]], P.sageDark, { stroke: null, smooth: true });
  fillShape(c, [[1250, 702], [1298, 670], [1292, 910], [1224, 912], [1230, 798]], '#527a52', { stroke: null, smooth: true });
  rimStroke(c, [[1384, 760], [1394, 905]], 6, 0.85);
  // cream inner V
  fillShape(c, [[1280, 682], [1324, 680], [1314, 798], [1302, 814], [1294, 794]], '#d9e4b8', { lw: 3, smooth: true });
  // bronze belt with meander
  fillShape(c, [[1224, 838], [1387, 836], [1390, 878], [1227, 880]], P.gold, { lw: 3.5 });
  c.save(); tracePoly(c, [[1224, 838], [1387, 836], [1390, 878], [1227, 880]]); c.clip();
  drawMeanderBand(c, 1230, 834, 152, 32, '#6e4519', 3.5);
  c.restore();
  // left arm down, fist at hip
  fillShape(c, [[1252, 702], [1214, 800], [1210, 888], [1250, 895], [1274, 800], [1278, 720]], P.sageGreen, { lw: 3.5, smooth: true });
  ell(c, 1230, 902, 19, 16, P.skinLight, 1, 0.2, '#6b4a2a', 2.5);
  // right arm reaching to the staff
  fillShape(c, [[1364, 695], [1416, 740], [1443, 756], [1433, 793], [1396, 770], [1354, 725]], P.sageLight, { lw: 3.5, smooth: true });
  rimStroke(c, [[1364, 695], [1416, 740]], 5, 0.8);
  // neck + head: 3/4 toward Linh — near (left) eye larger, far eye compressed, chin offset left
  fillShape(c, [[1284, 632], [1324, 630], [1328, 686], [1280, 689]], P.skinMid, { stroke: '#6b4a2a', lw: 2.5 });
  const face = [[1256, 602], [1264, 546], [1296, 530], [1332, 546], [1350, 588], [1350, 634], [1334, 662], [1310, 672], [1280, 662], [1260, 634]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[1332, 546], [1350, 588], [1350, 634], [1334, 662], [1324, 590]], 'rgba(184,106,66,0.42)', { stroke: null, smooth: true });
  c.restore();
  browKite(c, [[1268, 582], [1288, 570], [1306, 579], [1286, 587]]);
  browKite(c, [[1314, 578], [1332, 569], [1344, 579], [1328, 586]]);
  drawEye(c, 1284, 598, 17, 7.5, -3, -1);  // near eye
  drawEye(c, 1330, 598, 13, 6.5, -3, -1);  // far eye (compressed)
  strokePts(c, [[1303, 602], [1300, 626]], 'rgba(160,96,52,0.7)', 2.5, { smooth: false });
  strokePts(c, [[1286, 646], [1307, 650], [1325, 645]], '#7d3327', 3.5);
  // hair + topknot + bronze headband with jewel
  fillShape(c, [[1254, 590], [1258, 550], [1282, 528], [1318, 526], [1342, 548], [1352, 588], [1332, 558], [1306, 548], [1280, 556], [1266, 578]],
    '#1d1a16', { stroke: '#0d0c0a', lw: 3, smooth: true });
  ell(c, 1314, 523, 24, 15, '#1d1a16', 1, 0.15, '#0d0c0a', 3);
  fillShape(c, [[1260, 566], [1350, 562], [1352, 580], [1262, 584]], P.gold, { lw: 2.5 });
  ell(c, 1306, 572, 7, 6, P.crimsonBright, 1, 0, OLIVE, 1.8);
  rimStroke(c, [[1342, 548], [1352, 588]], 5, 0.9);
  // gripping hand over the staff shaft
  ell(c, 1440, 764, 21, 18, P.skinLight, 1, 0.25, '#6b4a2a', 2.5);
  c.restore();
}
function drawTableau(c, t) {
  const lt = clamp(t - 2.2, 0, 3.8);
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#b7e6dc'); g.addColorStop(0.5, CYAN); g.addColorStop(0.82, '#dcf4ec'); g.addColorStop(1, '#eefaf2');
  c.fillStyle = g; c.fillRect(-140, -140, W + 280, H + 280);
  // luminous white sun, clear of the canopy at upper-right
  const sx = 1712, sy = 152;
  const halo = c.createRadialGradient(sx, sy, 28, sx, sy, 360);
  halo.addColorStop(0, 'rgba(255,255,250,0.9)'); halo.addColorStop(0.35, 'rgba(255,250,220,0.32)'); halo.addColorStop(1, 'rgba(255,250,220,0)');
  c.fillStyle = halo; c.fillRect(sx - 380, sy - 380, 760, 760);
  c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 4; i++) {
    const a = Math.PI * (0.72 + i * 0.09), len = 860;
    c.fillStyle = `rgba(255,252,235,${0.045 + 0.018 * Math.sin(lt * 0.9 + i * 1.8)})`;
    c.beginPath(); c.moveTo(sx, sy);
    c.lineTo(sx + Math.cos(a - 0.045) * len, sy + Math.sin(a - 0.045) * len);
    c.lineTo(sx + Math.cos(a + 0.045) * len, sy + Math.sin(a + 0.045) * len);
    c.closePath(); c.fill();
  }
  c.restore();
  ell(c, sx, sy, 68, 68, '#ffffff', 0.98);
  ell(c, sx, sy, 68, 68, 'rgba(255,255,255,0)', 1, 0, 'rgba(220,245,238,0.9)', 3);
  ell(c, sx - 20, sy - 22, 22, 15, '#ffffff', 1);
  drawCloud(c, 335, 430, 0.8, 0.5);
  drawCloud(c, 1635, 520, 0.65, 0.42);
  drawCloud(c, 620, 330, 0.55, 0.35);
  c.save(); c.strokeStyle = 'rgba(72,74,49,0.6)'; c.lineWidth = 2.6; c.lineCap = 'round';
  for (const [bx, by, s] of [[240, 300, 13], [330, 345, 10], [1630, 360, 11]]) {
    const x = bx + lt * 9, flap = Math.sin(lt * 2.4 + bx) * 3;
    c.beginPath(); c.moveTo(x - s, by + flap * 0.4);
    c.quadraticCurveTo(x - s * 0.3, by - 6 - flap, x, by);
    c.quadraticCurveTo(x + s * 0.3, by - 6 - flap, x + s, by + flap * 0.4); c.stroke();
  }
  c.restore();
  drawBlurredLayer(c, 4, (cc) => {
    fillShape(cc, [[-100, 915], [300, 855], [700, 895], [1150, 860], [1600, 900], [2020, 865], [2020, 1020], [-100, 1020]],
      'rgba(142,180,158,0.55)', { stroke: null, smooth: true });
  });
  // ground plane + root mound
  const gg = c.createLinearGradient(0, 880, 0, H);
  gg.addColorStop(0, '#8a9555'); gg.addColorStop(0.4, '#6f7d43'); gg.addColorStop(1, '#465233');
  c.fillStyle = gg; c.fillRect(-140, 905, W + 280, H - 760);
  fillShape(c, [[-140, 905], [520, 888], [960, 900], [1400, 888], [2060, 905], [2060, 1220], [-140, 1220]],
    '#77854a', { stroke: null, smooth: true });
  ell(c, 960, 972, 560, 105, '#5d6b3a', 0.85);
  ell(c, 960, 958, 430, 78, '#6e7d44', 0.9);
  // horizon bushes as scalloped puffs (never flat discs)
  fillPuff(c, 205, 905, 115, 34, '#5d7350', 1.4, 2.5);
  fillPuff(c, 1725, 900, 130, 38, '#5d7350', 3.2, 2.5);
  fillPuff(c, 335, 895, 75, 26, '#6d855c', 5.1, 2.5);
  fillPuff(c, 1590, 892, 80, 27, '#6d855c', 0.7, 2.5);
  for (let i = 0; i < 9; i++) {
    const x = 380 + ((i * 211) % 1160), y = 990 + ((i * 41) % 50);
    ell(c, x, y, 8 + (i % 3) * 4, 5 + (i % 2) * 2, i % 2 ? '#55663a' : '#c9b98a', 0.55);
  }
  drawBanyanMonument(c, t, lt);
  drawSealRays(c, lt);
  ell(c, 628, 1052, 135, 20, 'rgba(37,39,26,0.35)', 1);
  ell(c, 1300, 1052, 135, 20, 'rgba(37,39,26,0.35)', 1);
  drawLinhWide(c, t, lt);
  drawCuoiWide(c, t, lt);
  drawRootSeal(c, t, lt);
  for (const m of sealMotes) {
    const u = (m.off + lt * m.sp) % 1;
    const x = 960 + m.spread * (55 + u * 190) + Math.sin(lt * 2 + m.ph) * 8;
    const y = 952 - u * 400;
    const a = Math.sin(u * Math.PI) * (0.55 + 0.3 * Math.sin(lt * 3 + m.ph));
    ell(c, x, y, m.r, m.r, '#ffe9a8', clamp(a, 0, 0.9));
  }
  // foreground rack-focus framing: blurred foliage at the bottom corners only
  drawBlurredLayer(c, 11, (cc) => {
    fillShape(cc, [[-80, 1220], [-80, 1060], [220, 1035], [400, 1080], [360, 1220]],
      'rgba(32,52,34,0.88)', { stroke: null, smooth: true });
    fillShape(cc, [[1540, 1220], [1580, 1080], [1780, 1040], [2000, 1075], [2000, 1220]],
      'rgba(32,52,34,0.88)', { stroke: null, smooth: true });
    ell(cc, 110, 1045, 140, 58, 'rgba(46,74,48,0.9)', 1, 0.35);
    ell(cc, 1840, 1052, 150, 60, 'rgba(46,74,48,0.9)', 1, -0.3);
  });
  // airy haze over the whole frame (edges at the frame border: no hard rectangle line)
  const hz = c.createRadialGradient(960, 880, 60, 960, 880, 980);
  hz.addColorStop(0, 'rgba(255,250,225,0.16)'); hz.addColorStop(1, 'rgba(255,250,225,0)');
  c.fillStyle = hz; c.fillRect(0, 0, W, H);
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = CYAN; ctx.fillRect(0, 0, W, H);
  if (tt < 2.2) {
    const push = 1.01 + 0.09 * easeInOutCubic(clamp(tt / 2.2, 0, 1));
    ctx.save();
    ctx.translate(1000, 440); ctx.scale(push, push); ctx.translate(-1000, -440);
    drawProfileCU(ctx, tt);
    ctx.restore();
  } else {
    const lt = tt - 2.2;
    const push = 1.0 + 0.045 * easeInOutCubic(clamp(lt / 3.8, 0, 1));
    ctx.save();
    ctx.translate(960, 680); ctx.scale(push, push); ctx.translate(-960, -680);
    drawTableau(ctx, tt);
    ctx.restore();
  }
  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
