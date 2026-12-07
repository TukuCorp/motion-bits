// hbt-s07 "Tù Và Cổ & Rơi Vào Mỏ Kim Tiền" — homage ref #12 (horns ECU) -> ref #18 (falling wide).
// 1920x1080, 24 fps, 6.0 s. Deterministic: all randomness seeded at init via mulberry32;
// window.renderAt(t) is a pure function of t (no Math.random anywhere).
// 0.0-2.2 soft-focus ECU: hands lift two sage/bronze war horns on pale cream sky #FBF5D9.
// 2.2 hard cut -> 2.2-6.0 high wide: Linh (crimson/white) tumbles diagonally through a storm
// of swirling golden votive paper money + crimson-fletched arrows, olive cliff on the left.
import {
  PALETTE as P, mulberry32, clamp, lerp, easeOutCubic,
  drawBlurredLayer, drawCornerBadge,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const mod = (v, m) => ((v % m) + m) % m;

// ---------------- generic path helpers ----------------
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
function strokePts(c, pts, color, width, { alpha = 1, smooth = true, close = false } = {}) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = 'round'; c.lineJoin = 'round';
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

// ---------------- seeded init detail ----------------
const streamPapers = []; // votive paper streaming down-right across the whole void
{
  const rng = mulberry32(70212);
  for (let i = 0; i < 85; i++) {
    const vy = 240 + rng() * 300, fg = rng() > 0.82;
    streamPapers.push({
      x: rng() * 2320 - 200, y: rng() * 1480 - 200, vy, vx: vy * (0.28 + rng() * 0.12),
      s: fg ? 44 + rng() * 30 : 16 + rng() * 30, spin: (rng() - 0.5) * 2.6, ph: rng() * 6.28,
      flip: rng() * 6.28, v: Math.floor(rng() * 4), fg, al: 0.75 + rng() * 0.25,
    });
  }
}
const swirlPapers = []; // papers orbiting Linh in a spiral storm
{
  const rng = mulberry32(33117);
  for (let i = 0; i < 46; i++) {
    swirlPapers.push({
      r: 130 + rng() * 430, ph: rng() * 6.28, sp: 0.35 + rng() * 0.75,
      s: 17 + rng() * 34, flip: rng() * 6.28, v: Math.floor(rng() * 4), al: 0.8 + rng() * 0.2,
    });
  }
}
const arrows = []; // crimson-fletched arrows raining diagonally
{
  const rng = mulberry32(90907);
  for (let i = 0; i < 30; i++) {
    const vy = 420 + rng() * 320, fg = rng() > 0.85;
    arrows.push({
      x: rng() * 2320 - 200, y: rng() * 1480 - 200, vy, vx: vy * 0.34,
      len: fg ? 210 + rng() * 70 : 95 + rng() * 85, sway: (rng() - 0.5) * 0.1, fg,
      al: 0.7 + rng() * 0.3,
    });
  }
}
const windStreaks = [];
{
  const rng = mulberry32(5551);
  for (let i = 0; i < 22; i++) {
    const vy = 560 + rng() * 380;
    windStreaks.push({ x: rng() * 2200 - 140, y: rng() * 1400 - 160, vy, vx: vy * 0.34, len: 60 + rng() * 120, al: 0.18 + rng() * 0.25 });
  }
}
const bgFlecks = []; // tiny gold flecks drifting in the ECU sky (foreshadow of the paper storm)
{
  const rng = mulberry32(2468);
  for (let i = 0; i < 14; i++) bgFlecks.push({ x: rng() * W, y: rng() * 620, s: 5 + rng() * 10, ph: rng() * 6.28 });
}
const cliffCracks = [];
{
  const rng = mulberry32(778);
  for (let i = 0; i < 16; i++) cliffCracks.push({ x: 30 + rng() * 250, y: rng() * H, l: 26 + rng() * 60, a: rng() * 0.9 - 0.2, al: 0.25 + rng() * 0.3 });
}

const PAPER_TONES = ['#e6b85c', '#d9a84e', '#f6e7c1', '#e9cf8e'];

// ---------------- ECU: war horns ----------------
// centerline + half-widths define a tapering curved tube; bell ellipse sits at the last point.
function hornOutline(centers, widths) {
  const top = [], bot = [];
  for (let i = 0; i < centers.length; i++) {
    const p = centers[i];
    const q = centers[Math.min(i + 1, centers.length - 1)], r = centers[Math.max(i - 1, 0)];
    let tx = q[0] - r[0], ty = q[1] - r[1];
    const m = Math.hypot(tx, ty) || 1; tx /= m; ty /= m;
    top.push([p[0] - ty * widths[i], p[1] + tx * widths[i]]);
    bot.push([p[0] + ty * widths[i], p[1] - tx * widths[i]]);
  }
  return [...top, ...bot.reverse()];
}
function drawHorn(c, centers, widths, bellR, tones) {
  const outline = hornOutline(centers, widths);
  // shadow tone along the lower edge (clipped to the tube)
  fillShape(c, outline, tones.main, { lw: 4, smooth: true });
  c.save(); traceSmooth(c, outline); c.clip();
  const lowPts = centers.map((p, i) => [p[0] + widths[i] * 0.45, p[1] + widths[i] * 0.75]);
  fillShape(c, lowPts, tones.shadow, { stroke: null, smooth: true, alpha: 0.85 });
  const hiPts = centers.map((p, i) => [p[0] - widths[i] * 0.35, p[1] - widths[i] * 0.7]);
  // highlight band as a tapered stroked spine offset up-left
  strokePts(c, hiPts, tones.light, Math.max(7, widths[2] * 0.32), { alpha: 0.65 });
  // segment rings across the tube
  for (let i = 1; i < centers.length - 1; i++) {
    const p = centers[i], q = centers[i + 1], r = centers[i - 1];
    let tx = q[0] - r[0], ty = q[1] - r[1]; const m = Math.hypot(tx, ty) || 1; tx /= m; ty /= m;
    const bx = p[0] - ty * widths[i] * 0.92, by = p[1] + tx * widths[i] * 0.92;
    const ex = p[0] + ty * widths[i] * 0.92, ey = p[1] - tx * widths[i] * 0.92;
    strokePts(c, [[bx, by], [(bx + ex) / 2 + tx * 6, (by + ey) / 2 + ty * 6], [ex, ey]], 'rgba(37,39,26,0.7)', 6, { smooth: false });
    // bronze binding band at every other joint, thick enough to read as wrapped bronze
    strokePts(c, [[bx - tx * 7, by - ty * 7], [(bx + ex) / 2 + tx * -1, (by + ey) / 2 + ty * -1], [ex - tx * 7, ey - ty * 7]], tones.bronze, i % 2 === 1 ? 11 : 6, { smooth: false, alpha: 0.9 });
  }
  c.restore();
  // mouthpiece knob at the small end
  const m0 = centers[0];
  ell(c, m0[0] - 6, m0[1] + 4, widths[0] * 1.25, widths[0] * 0.8, tones.bronze, 1, -0.25, OLIVE, 3);
  ell(c, m0[0] - widths[0] * 0.7, m0[1] - widths[0] * 0.25, widths[0] * 0.4, widths[0] * 0.22, '#fff9ea', 0.85, -0.3);
  // bell: flared trumpet mouth seen in 3/4 profile — opening plane across the tube axis
  const b = centers[centers.length - 1], prev = centers[centers.length - 2];
  const ang = Math.atan2(b[1] - prev[1], b[0] - prev[0]);
  const tdx = Math.cos(ang), tdy = Math.sin(ang);
  ell(c, b[0], b[1], bellR * 0.46, bellR * 1.02, tones.bronze, 1, ang, OLIVE, 4.5);
  ell(c, b[0] + tdx * bellR * 0.14, b[1] + tdy * bellR * 0.14, bellR * 0.3, bellR * 0.78, tones.shadow, 1, ang);
  ell(c, b[0] + tdx * bellR * 0.2, b[1] + tdy * bellR * 0.2, bellR * 0.16, bellR * 0.45, tones.main, 0.9, ang);
  c.save(); c.strokeStyle = 'rgba(255,249,234,0.8)'; c.lineWidth = 5;
  c.beginPath(); c.ellipse(b[0], b[1], bellR * 0.42, bellR * 0.94, ang, Math.PI * 1.15, Math.PI * 1.6); c.stroke(); c.restore();
  return { x: b[0], y: b[1], ang };
}
// sleeve rises from below (drawn BEFORE the horn so the tube passes over it)
function drawGripSleeve(c, x, y, sleeveCol, sleeveBottom, s = 1, dir = 0) {
  const bx = x + dir * 175 * s;
  fillShape(c, [[x - 44 * s, y + 36], [x + 48 * s, y + 32], [bx + 80 * s, sleeveBottom], [bx - 86 * s, sleeveBottom]], sleeveCol, { lw: 4 });
  fillShape(c, [[x + 14 * s, y + 34], [x + 48 * s, y + 32], [bx + 80 * s, sleeveBottom], [bx + 14 * s, sleeveBottom]], 'rgba(20,14,8,0.28)', { stroke: null });
  strokePts(c, [[x - 42 * s, y + 58], [x + 46 * s, y + 54]], P.gold, 7, { smooth: false });
  strokePts(c, [[x - 16 * s, y + 90], [bx - 30 * s, sleeveBottom - 90]], 'rgba(20,14,8,0.35)', 4, { smooth: false });
  strokePts(c, [[x + 24 * s, y + 86], [bx + 34 * s, sleeveBottom - 120]], 'rgba(255,249,234,0.28)', 4, { smooth: false });
}
// hand gripping over the tube: fingers curl across the horn, sized to the local tube width
function drawGripHand(c, x, y, tubeAng, s = 1, tubeW = 120) {
  const dx = Math.cos(tubeAng), dy = Math.sin(tubeAng);
  const upX = Math.sin(tubeAng), upY = -Math.cos(tubeAng); // perpendicular, pointing up-ish
  // back of the hand over the tube, then fingers wrapping ACROSS it (long axis perpendicular to tube)
  ell(c, x, y, tubeW * 0.62, tubeW * 0.4, P.skinLight, 1, tubeAng, '#6b4a2a', 3);
  ell(c, x - tubeW * 0.16, y - tubeW * 0.14, tubeW * 0.34, tubeW * 0.15, 'rgba(225,148,99,0.55)', 0.8, tubeAng - 0.2);
  for (let i = 0; i < 4; i++) {
    const off = (i - 1.5) * tubeW * 0.3;
    const fx = x + dx * off, fy = y + dy * off;
    ell(c, fx, fy, tubeW * 0.5, Math.max(13, tubeW * 0.115), P.skinLight, 1, tubeAng + Math.PI / 2, '#6b4a2a', 2.6);
    ell(c, fx + upX * tubeW * 0.36, fy + upY * tubeW * 0.36, tubeW * 0.06, tubeW * 0.042, 'rgba(255,249,234,0.85)', 0.9, tubeAng + Math.PI / 2);
  }
  // thumb below the tube, into the palm
  ell(c, x - dx * tubeW * 0.55 - upX * tubeW * 0.34, y - dy * tubeW * 0.55 - upY * tubeW * 0.34, tubeW * 0.24, tubeW * 0.11, P.skinMid, 1, tubeAng + 1.1, '#6b4a2a', 2.6);
}

const HORN_MAIN = {
  centers: [[-90, 640], [250, 705], [590, 665], [925, 598], [1220, 478], [1415, 335]],
  widths: [26, 50, 74, 98, 124, 148], bellR: 150,
  tones: { main: P.sageGreen, shadow: P.sageDark, light: '#8fbc8a', bronze: '#a8763a' },
};
const HORN_BACK = {
  centers: [[-70, 300], [290, 356], [640, 332], [925, 248], [1090, 158]],
  widths: [20, 37, 53, 67, 81], bellR: 94,
  tones: { main: '#56785a', shadow: '#334f38', light: '#93b890', bronze: P.goldShadow },
};

function drawEcu(c, t) {
  // pale cream sky #FBF5D9, warm glow upper-right, soft horizon haze low in frame
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#fdf8e2'); g.addColorStop(0.45, '#fbf5d9'); g.addColorStop(0.8, '#f6e7c1'); g.addColorStop(1, '#eed9a8');
  c.fillStyle = g; c.fillRect(-60, -60, W + 120, H + 120);
  const sun = c.createRadialGradient(1500, 220, 80, 1500, 220, 900);
  sun.addColorStop(0, 'rgba(255,243,190,0.75)'); sun.addColorStop(1, 'rgba(255,243,190,0)');
  c.fillStyle = sun; c.fillRect(500, -300, 1500, 1100);
  // distant soft hill smudge + drifting gold flecks
  fillShape(c, [[-60, 1030], [420, 960], [980, 1005], [1500, 965], [1980, 1015], [1980, 1140], [-60, 1140]], 'rgba(214,178,110,0.35)', { stroke: null, smooth: true });
  for (const f of bgFlecks) {
    const fy = f.y + Math.sin(t * 0.9 + f.ph) * 9 - t * 6;
    ell(c, f.x, mod(fy, 700), f.s, f.s * 0.55, 'rgba(210,160,70,0.5)', 0.8, f.ph + t * 0.4);
  }

  const lift = easeOutCubic(clamp(t / 2.2, 0, 1)); // hands raise the horns through the shot
  const rise = -84 * lift, sway = Math.sin(t * 1.35) * 0.012;
  const blur = lerp(3.4, 1.7, lift); // soft focus racking slightly sharper as the horns lift

  c.save();
  c.translate(W / 2, H / 2 + rise); c.rotate(sway); c.translate(-W / 2, -H / 2);

  // back horn (upper, smaller, darker) softer than the main horn; its sleeve drops behind the main horn
  drawBlurredLayer(c, blur + 1.6, (cc) => {
    drawGripSleeve(cc, 475, 345, P.sageDark, 760, 0.82, -1);
    drawHorn(cc, HORN_BACK.centers, HORN_BACK.widths, HORN_BACK.bellR, HORN_BACK.tones);
    drawGripHand(cc, 475, 345, Math.atan2(332 - 356, 640 - 290), 0.82, 100);
  });
  // main horn + two gripping hands (crimson sleeves)
  let bell = null;
  drawBlurredLayer(c, blur, (cc) => {
    drawGripSleeve(cc, 390, 682, P.crimson, 1190, 1.12, -1);
    drawGripSleeve(cc, 975, 618, P.crimson, 1190, 1.0, 1);
    bell = drawHorn(cc, HORN_MAIN.centers, HORN_MAIN.widths, HORN_MAIN.bellR, HORN_MAIN.tones);
    drawGripHand(cc, 390, 682, Math.atan2(665 - 705, 590 - 250), 1.12, 130);
    drawGripHand(cc, 975, 618, Math.atan2(478 - 598, 1220 - 925), 1.0, 200);
  });
  // sound rings from the main bell, pulsing as the horn lifts
  const ringP = ss(0.55, 1.1, t);
  if (ringP > 0.02 && bell) {
    for (let i = 0; i < 3; i++) {
      const u = (t * 0.55 + i / 3) % 1;
      const bx = bell.x + Math.cos(bell.ang) * (70 + u * 280), by = bell.y + Math.sin(bell.ang) * (70 + u * 280);
      c.save(); c.globalAlpha = ringP * (1 - u) * 0.5;
      c.strokeStyle = '#b97b47'; c.lineWidth = 5 - u * 2.5;
      c.beginPath(); c.ellipse(bx, by, 50 + u * 170, 34 + u * 120, bell.ang, -0.9, 0.9); c.stroke(); c.restore();
    }
  }
  c.restore();
}

// ---------------- FALL: cliff, papers, arrows, figures ----------------
function drawCliff(c, driftX, driftY) {
  c.save(); c.translate(driftX, driftY);
  // angular rock edge with ledges (not a smooth curtain): poly, not smoothed
  const edge = [[305, -40], [338, 118], [292, 208], [348, 358], [298, 468], [352, 638], [302, 782], [342, 952], [316, 1120]];
  fillShape(c, [[-40, -40], ...edge, [-40, 1120]], '#454a2e', { lw: 4 });
  // horizontal strata ledges, alternating cel tones
  const strata = [[-40, 96, 338, 118, 292, 208, -40, 232], [-40, 330, 348, 358, 298, 468, -40, 492], [-40, 620, 352, 638, 302, 782, -40, 806]];
  strata.forEach((band, i) => {
    const [x0, y0, x1, y1, x2, y2, x3, y3] = band;
    fillShape(c, [[x0, y0], [x1, y1], [x2, y2], [x3, y3]], i % 2 ? '#565e3a' : '#333824', { stroke: null, alpha: 0.5 });
  });
  fillShape(c, [[-40, 806], [302, 782], [342, 952], [316, 1120], [-40, 1120]], '#2e3320', { stroke: null, alpha: 0.7 });
  for (const cr of cliffCracks) {
    strokePts(c, [[cr.x, cr.y], [cr.x + Math.cos(cr.a) * cr.l * 0.6, cr.y + cr.l * 0.5], [cr.x + Math.cos(cr.a) * cr.l, cr.y + cr.l]], 'rgba(15,18,10,1)', 3, { alpha: cr.al, smooth: false });
  }
  // cream rim-light tracing the rock edge
  rimStroke(c, edge, 6, 0.85);
  // shrubs crowning the top of the cliff only
  for (const [sx, sr] of [[120, 54], [210, 66], [292, 48]]) ell(c, sx, 6, sr, sr * 0.55, '#527a52', 1, 0, OLIVE, 3);
  ell(c, 170, -8, 60, 30, '#6a9c67', 0.9);
  c.restore();
}

function drawPaper(c, x, y, s, rot, v, alpha, flipPh, t) {
  c.save(); c.translate(x, y); c.rotate(rot);
  const sy = 0.38 + 0.62 * Math.abs(Math.sin(flipPh + t * 1.7));
  c.scale(1, sy);
  c.globalAlpha = alpha;
  c.fillStyle = PAPER_TONES[v % 4];
  c.fillRect(-s, -s * 0.62, s * 2, s * 1.24);
  c.strokeStyle = OLIVE; c.lineWidth = Math.max(1.6, s * 0.09); c.strokeRect(-s, -s * 0.62, s * 2, s * 1.24);
  // gold-foil stamp square + crimson seal, votive-money detailing
  c.fillStyle = '#c9962e'; c.fillRect(-s * 0.32, -s * 0.24, s * 0.64, s * 0.48);
  c.strokeStyle = '#7d4e24'; c.lineWidth = Math.max(1.2, s * 0.06); c.strokeRect(-s * 0.32, -s * 0.24, s * 0.64, s * 0.48);
  c.fillStyle = '#ffe9a8'; c.fillRect(-s * 0.16, -s * 0.1, s * 0.2, s * 0.14);
  c.fillStyle = P.crimsonBright; c.fillRect(s * 0.52, -s * 0.44, s * 0.3, s * 0.3);
  c.strokeStyle = 'rgba(125,78,36,0.7)'; c.lineWidth = Math.max(1, s * 0.05);
  c.beginPath(); c.moveTo(-s * 0.82, s * 0.3); c.lineTo(s * 0.82, s * 0.3); c.stroke();
  c.restore();
}

function drawArrow(c, x, y, len, ang, alpha) {
  c.save(); c.translate(x, y); c.rotate(ang); c.globalAlpha = alpha;
  strokePts(c, [[-len * 0.52, 0], [len / 2, 0]], '#4a3320', Math.max(3.5, len * 0.034), { smooth: false });
  // bold crimson fletching vanes at the tail (readable at fall scale)
  fillShape(c, [[-len * 0.3, 0], [-len * 0.54, 0], [-len * 0.68, -len * 0.21], [-len * 0.46, -len * 0.17]], P.crimsonBright, { lw: 2.5 });
  fillShape(c, [[-len * 0.3, 0], [-len * 0.54, 0], [-len * 0.68, len * 0.21], [-len * 0.46, len * 0.17]], P.crimson, { lw: 2.5 });
  // binding bands + gold tip
  c.fillStyle = P.gold; c.fillRect(-len * 0.34, -4, len * 0.08, 8); c.fillRect(len * 0.28, -4, len * 0.08, 8);
  fillShape(c, [[len / 2 - len * 0.1, -len * 0.07], [len / 2 + len * 0.15, 0], [len / 2 - len * 0.1, len * 0.07]], P.goldBright, { lw: 2.5 });
  c.restore();
}

// falling figure in local space: head y=-120, feet y=+180. main=true -> Linh crimson/white.
function drawFallingFigure(c, x, y, rot, s, t, main) {
  const robe = main ? P.crimson : P.sageGreen;
  const robeDark = main ? '#641616' : P.sageDark;
  const limbSwing = Math.sin(t * 2.1 + (main ? 0 : 2.2));
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  // streaming hair (trails up-left, opposite the fall): one swept mass flowing to the upper-left
  if (main) {
    fillShape(c, [[-34, -140], [-92, -168], [-138, -176], [-104, -196], [-128, -222], [-82, -214], [-88, -248], [-46, -220], [-38, -252], [-16, -208], [8, -238], [18, -198], [40, -214], [30, -176], [34, -150], [6, -168], [-16, -162]], '#15161c', { stroke: '#0b0b0c', lw: 2.5, smooth: true });
    strokePts(c, [[-20, -166], [-62, -192], [-96, -200]], 'rgba(255,249,234,0.35)', 3.5);
    strokePts(c, [[2, -170], [-14, -204], [-12, -232]], 'rgba(255,249,234,0.3)', 3.5);
  } else {
    ell(c, 2, -168, 24, 18, '#1d1a16', 1, 0.2, '#0d0c0a', 2.5); // topknot bun
    fillShape(c, [[-26, -150], [-48, -196], [-24, -204], [-2, -162]], '#1d1a16', { stroke: '#0d0c0a', lw: 2.5, smooth: true });
  }
  // trailing leg (extended down-back) + bent leg, white trousers
  fillShape(c, [[-14, 92], [34, 96], [86 + limbSwing * 8, 168], [52, 184], [6, 128]], '#f3e2b8', { lw: 3, smooth: true });
  fillShape(c, [[-44, 90], [-6, 96], [-30, 142], [-64, 150], [-66, 112]], '#e9d5a4', { lw: 3, smooth: true });
  ell(c, 74 + limbSwing * 8, 182, 17, 9, P.skinLight, 1, 0.5, '#6b4a2a', 2.2);
  ell(c, -48, 166, 16, 9, P.skinLight, 1, -0.4, '#6b4a2a', 2.2);
  // flared skirt / tunic hem; Linh's white underskirt peeks below the crimson hem
  if (main) fillShape(c, [[-64, 16], [64, 16], [102, 122], [0, 144], [-102, 122]], '#fbf5d9', { lw: 3, smooth: true });
  fillShape(c, [[-58, 8], [58, 8], [92, 112], [44, 130], [0, 118], [-48, 130], [-92, 112]], robe, { lw: 3.5, smooth: true });
  fillShape(c, [[20, 8], [58, 8], [92, 112], [44, 130], [34, 60]], robeDark, { stroke: null, smooth: true });
  // torso
  fillShape(c, [[-52, 24], [52, 24], [44, -72], [-44, -72]], robe, { lw: 3.5, smooth: true });
  fillShape(c, [[8, 24], [52, 24], [44, -72], [14, -72]], robeDark, { stroke: null, smooth: true });
  if (main) {
    fillShape(c, [[-16, -70], [16, -70], [6, -6], [-6, -6]], '#fbf5d9', { lw: 2.5, smooth: true }); // white inner V
    fillShape(c, [[-50, 8], [50, 8], [50, 24], [-50, 24]], P.gold, { lw: 2.5 }); // waist belt
  } else {
    fillShape(c, [[-14, -70], [14, -70], [4, -10], [-4, -10]], '#d9e4b8', { lw: 2.5, smooth: true });
    fillShape(c, [[-44, 6], [44, 6], [44, 22], [-44, 22]], P.gold, { lw: 2.5 });
  }
  // arms: one thrown up-back, one reaching down-forward (windmilling slowly)
  const handA = [-108 + limbSwing * 10, -128 - limbSwing * 6];
  const handB = [112, 34 + limbSwing * 14];
  fillShape(c, [[-46, -58], [-12, -76], [handA[0] - 18, handA[1] + 26], [handA[0] + 22, handA[1] + 6], [-70, -88]], robe, { lw: 3, smooth: true });
  fillShape(c, [[46, -58], [12, -76], [handB[0] - 24, handB[1] - 8], [handB[0] + 14, handB[1] + 24], [70, -14]], robe, { lw: 3, smooth: true });
  rimStroke(c, [[-42, -62], [-76, -96]], 4, 0.8);
  ell(c, handA[0], handA[1], 15, 11, P.skinLight, 1, 0.6, '#6b4a2a', 2.2);
  ell(c, handB[0], handB[1], 15, 11, P.skinLight, 1, -0.5, '#6b4a2a', 2.2);
  // (neck ribbons removed in polish: they read as a held dish against the raised arm)
  // neck + head: tapered jaw, almond eyes squinting against the wind
  fillShape(c, [[-13, -96], [13, -96], [14, -70], [-14, -70]], P.skinMid, { stroke: '#6b4a2a', lw: 2 });
  const face = [[-36, -158], [-30, -110], [-12, -90], [10, -88], [30, -102], [38, -132], [34, -160], [12, -172], [-14, -172]];
  fillShape(c, face, P.skinLight, { stroke: '#6b4a2a', lw: 2.5, smooth: true });
  strokePts(c, [[-27, -142], [-14, -148], [-2, -145]], '#1c1713', 4);
  strokePts(c, [[12, -145], [24, -147], [31, -141]], '#1c1713', 4);
  // eyes squeezed shut against the wind (curved lash lines, no googly whites)
  strokePts(c, [[-22, -128], [-14, -122], [-5, -128]], '#17110a', 3.5);
  strokePts(c, [[13, -128], [21, -122], [29, -128]], '#17110a', 3.5);
  strokePts(c, [[-18, -112], [-13, -104], [-6, -112]], '#8a4f2c', 2.4);
  ell(c, -12, -99, 7, 4.5, '#7d3327', 0.95); // small open mouth, gasping in the fall
  // hair cap over the crown
  if (main) {
    fillShape(c, [[-38, -148], [-34, -170], [-6, -182], [26, -176], [38, -152], [26, -162], [2, -168], [-22, -162]], '#15161c', { stroke: '#0b0b0c', lw: 2.5, smooth: true });
    fillShape(c, [[-30, -164], [30, -164], [30, -152], [-30, -152]], P.crimsonBright, { lw: 2 }); // headband
  } else {
    fillShape(c, [[-38, -148], [-34, -170], [-6, -182], [26, -176], [38, -152], [26, -162], [2, -168], [-22, -162]], '#1d1a16', { stroke: '#0d0c0a', lw: 2.5, smooth: true });
    fillShape(c, [[-32, -158], [32, -158], [32, -148], [-32, -148]], P.gold, { lw: 2 });
  }
  c.restore();
}

function drawFall(c, t) {
  const e = t - 2.2, p = clamp(e / 3.8, 0, 1), pe = p * p * (3 - 2 * p);
  // warm cream sky void: pale top -> deep gold below where the money storm thickens
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#fbf5d9'); g.addColorStop(0.5, '#f6e7c1'); g.addColorStop(1, '#ecd29a');
  c.fillStyle = g; c.fillRect(-60, -60, W + 120, H + 120);
  const glow = c.createRadialGradient(1180, 430, 100, 1180, 430, 1050);
  glow.addColorStop(0, 'rgba(255,242,185,0.55)'); glow.addColorStop(1, 'rgba(255,242,185,0)');
  c.fillStyle = glow; c.fillRect(0, 0, W, H);
  // distant haze bands (far below, soft)
  for (const [hy, al] of [[760, 0.16], [920, 0.2], [1040, 0.24]]) {
    c.save(); c.globalAlpha = al; c.fillStyle = '#fbf5d9';
    c.beginPath(); c.ellipse(W * 0.62, hy, 900, 52, 0, 0, Math.PI * 2); c.fill(); c.restore();
  }
  // slow diagonal camera drift (world slides up-left as we fall down-right)
  const driftX = -46 * pe, driftY = -30 * pe;
  drawCliff(c, driftX * 0.55, driftY * 0.55); // cliff parallaxes less: it is near, camera drops along it

  c.save(); c.translate(driftX, driftY);
  // wind streaks behind everything
  for (const w of windStreaks) {
    const x = mod(w.x + w.vx * e + 200, 2320) - 200, y = mod(w.y + w.vy * e + 200, 1480) - 200;
    strokePts(c, [[x, y], [x + w.vx * 0.14, y + w.vy * 0.14]], '#fff9ea', 4, { alpha: w.al, smooth: false });
  }
  // streaming arrows (sharp mid layer)
  const arrowAng = Math.atan2(1, 0.34);
  for (const a of arrows) {
    if (a.fg) continue;
    const x = mod(a.x + a.vx * e + 200, 2320) - 200, y = mod(a.y + a.vy * e + 200, 1480) - 200;
    drawArrow(c, x, y, a.len, arrowAng + a.sway + Math.sin(t * 2 + x * 0.01) * 0.03, a.al);
  }
  // streaming papers (sharp mid layer)
  for (const pp of streamPapers) {
    if (pp.fg) continue;
    const x = mod(pp.x + pp.vx * e + 200, 2320) - 200, y = mod(pp.y + pp.vy * e + 200, 1480) - 200;
    drawPaper(c, x, y, pp.s, pp.ph + e * pp.spin, pp.v, pp.al, pp.flip, t);
  }
  // Linh's diagonal tumble: upper-centre -> lower-right, rotating ~120 degrees over the fall
  const lx = lerp(1030, 1330, pe) + Math.sin(e * 0.9) * 16;
  const ly = lerp(330, 665, pe * pe * 0.4 + pe * 0.6) + Math.sin(e * 1.25) * 10;
  const lrot = lerp(-0.52, 0.48, pe) + Math.sin(e * 0.8) * 0.07;
  // small sage companion tumbling farther away, up-left (echo of ref #18's pair)
  const cxp = lx - 365 - pe * 60, cyp = ly - 255 - pe * 40;
  drawFallingFigure(c, cxp, cyp, lerp(-0.62, 0.22, pe), 0.46, t, false);
  // swirling paper storm orbiting Linh
  for (const sp of swirlPapers) {
    const a = sp.ph + e * sp.sp;
    const rr = sp.r * (1 + 0.14 * Math.sin(e * 1.6 + sp.ph * 3));
    drawPaper(c, lx + Math.cos(a) * rr, ly + Math.sin(a) * rr * 0.74, sp.s, a + 1.2, sp.v, sp.al, sp.flip, t);
  }
  // Linh herself, crimson/white hero of the fall
  drawFallingFigure(c, lx, ly, lrot, 1.18, t, true);
  // soft-focus foreground: big near papers + arrows whip past the lens (DOF)
  drawBlurredLayer(c, 6, (cc) => {
    for (const a of arrows) {
      if (!a.fg) continue;
      const x = mod(a.x + a.vx * e + 200, 2320) - 200, y = mod(a.y + a.vy * e + 200, 1480) - 200;
      drawArrow(cc, x, y, a.len, arrowAng + a.sway, a.al * 0.9);
    }
    for (const pp of streamPapers) {
      if (!pp.fg) continue;
      const x = mod(pp.x + pp.vx * e + 200, 2320) - 200, y = mod(pp.y + pp.vy * e + 200, 1480) - 200;
      drawPaper(cc, x, y, pp.s, pp.ph + e * pp.spin, pp.v, pp.al, pp.flip, t);
    }
  });
  c.restore();
  // gentle vignette to seat the void
  const vg = c.createRadialGradient(960, 540, 640, 960, 540, 1380);
  vg.addColorStop(0, 'rgba(60,44,16,0)'); vg.addColorStop(1, 'rgba(60,44,16,0.22)');
  c.fillStyle = vg; c.fillRect(0, 0, W, H);
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = '#17120d'; ctx.fillRect(0, 0, W, H);
  if (tt < 2.2) drawEcu(ctx, tt); else drawFall(ctx, tt); // hard cut at t=2.2
  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
