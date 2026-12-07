// hbt-s08 "Giải Cứu Trên Xe Tiền" — Hai Bà Trưng flat-vector motion comic.
// 1920x1080, 24 fps, 6.0 s. Homage to ref #13/#16: low-angle heroic rally wide
// through a blurred foreground crowd, elevated money cart midground, thatched
// mine watchtowers in warm ochre-pink battle haze.
// Deterministic: randomness is seeded at init only; window.renderAt(t) is a
// pure function of t (no Math.random anywhere below init).
// Timeline: 0-2.2 Linh unlocks the iron cage -> 2.2-3.4 door swings, prisoner
// bursts free -> 3.4-6.0 broken chains raised high, crowd cheers, slow push-in.
import {
  PALETTE as P, mulberry32, clamp, lerp, easeInOutCubic, easeOutCubic,
  drawBlurredLayer, drawMeanderBand, drawCornerBadge,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const SERIF = '"Times New Roman","Georgia","Times",serif';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const WOOD = '#8a5f36', WOOD_L = '#a67c48', WOOD_D = '#63431f', WOOD_XD = '#452d15';
const IRON = '#2b2620', IRON_L = '#574c3e';
const SKIN_D = '#6b4a2a';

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
function hazeBand(c, x, y, w, hgt, alpha) {
  c.save(); c.translate(x, y); c.scale(1, hgt / w);
  const g = c.createRadialGradient(0, 0, w * 0.1, 0, 0, w);
  g.addColorStop(0, `rgba(251,226,180,${alpha})`); g.addColorStop(1, 'rgba(251,226,180,0)');
  c.fillStyle = g; c.fillRect(-w, -w, w * 2, w * 2); c.restore();
}
function label(c, txt, x, y, { size = 36, color = P.parchment, shadow = 'rgba(20,12,6,0.55)', alpha = 1, weight = 700 } = {}) {
  txt = String(txt).normalize('NFC');
  c.save(); c.globalAlpha = alpha; c.font = `${weight} ${size}px ${SERIF}`;
  c.textAlign = 'center'; c.textBaseline = 'middle';
  try { c.letterSpacing = '0px'; } catch (e) { /* older canvas */ }
  c.fillStyle = shadow; c.fillText(txt, x + 2, y + 2.5);
  c.fillStyle = color; c.fillText(txt, x, y);
  c.restore();
}
// keyframed value / vector: keys = [[time, value], ...], smoothstep between
function kf(t, keys) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    if (t <= keys[i][0]) {
      const [t0, v0] = keys[i - 1], [t1, v1] = keys[i];
      const u = ss(t0, t1, t);
      return Array.isArray(v0) ? [lerp(v0[0], v1[0], u), lerp(v0[1], v1[1], u)] : lerp(v0, v1, u);
    }
  }
  return keys[keys.length - 1][1];
}
function star4(c, x, y, r, alpha, rot = 0) {
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = alpha;
  c.beginPath();
  c.moveTo(0, -r); c.quadraticCurveTo(0, 0, r, 0); c.quadraticCurveTo(0, 0, 0, r);
  c.quadraticCurveTo(0, 0, -r, 0); c.quadraticCurveTo(0, 0, 0, -r);
  c.fillStyle = '#fff3c4'; c.fill(); c.restore();
}

// ---------------- seeded init ----------------
const dust = [];
{ const rng = mulberry32(80808);
  for (let i = 0; i < 46; i++) dust.push({ x: rng() * 2000 - 40, y: 520 + rng() * 380, r: 2 + rng() * 6, ph: rng() * 6.28 }); }
const goldPile = [];
{ const rng = mulberry32(5150);
  for (let i = 0; i < 26; i++) goldPile.push({ x: 560 + rng() * 760, y: 936 + rng() * 52, r: 7 + rng() * 10, ph: rng() * 6.28 }); }
function midCrowdFigure(x, feetY, h, robe, skin, weapon, ph) { return { x, feetY, h, robe, skin, weapon, ph }; }
const midCrowd = [];
{ const rng = mulberry32(2026);
  const robes = ['#446a48', '#841a1c', '#6a5a38', '#7d4e24', '#2a452e'];
  const skins = ['#f1bb86', '#e19463', '#c98a5a'];
  for (let i = 0; i < 9; i++) midCrowd.push(midCrowdFigure(110 + i * 62 + rng() * 22, 862 + rng() * 46, 168 + rng() * 52, robes[i % 5], skins[i % 3], i % 2 ? 'spear' : 'sword', rng() * 6.28));
  for (let i = 0; i < 8; i++) midCrowd.push(midCrowdFigure(1330 + i * 70 + rng() * 22, 858 + rng() * 46, 164 + rng() * 54, robes[(i + 2) % 5], skins[(i + 1) % 3], i % 2 ? 'sword' : 'spear', rng() * 6.28));
}
// blurred foreground crowd: big dark backs-of-heads + raised weapon arms
const fgCrowd = [];
{ const rng = mulberry32(777);
  const weapons = ['spear', 'sword', 'spear', 'none', 'sword', 'none', 'none', 'sword', 'none', 'spear', 'axe', 'spear'];
  for (let i = 0; i < 12; i++) {
    const x = 60 + i * 168 + (rng() - 0.5) * 72;
    const center = x > 520 && x < 1420;
    fgCrowd.push({
      x, headY: 862 + rng() * 128, headR: 54 + rng() * 42,
      tone: ['#2e2415', '#3a2f1c', '#25271a', '#33291a'][i % 4],
      wrap: i % 3 === 0 ? '#5a1d18' : (i % 3 === 1 ? '#2f4530' : null),
      weapon: center ? (weapons[i] === 'sword' ? 'sword' : 'none') : weapons[i],
      wLen: center ? 150 : 250 + rng() * 70,
      wAng: (x < 960 ? -0.30 : 0.30) + (rng() - 0.5) * 0.35, ph: rng() * 6.28, armSide: i % 2 ? 1 : -1,
    });
  }
}

// ---------------- shared face bits ----------------
function drawEye(c, ex, ey, ew, eh, gazeDx, iris = '#33200f') {
  c.save();
  const almond = [[ex - ew, ey], [ex - ew * 0.3, ey - eh], [ex + ew * 0.55, ey - eh * 0.7], [ex + ew, ey], [ex + ew * 0.35, ey + eh * 0.8], [ex - ew * 0.42, ey + eh * 0.8]];
  traceSmooth(c, almond);
  c.fillStyle = '#fff9ea'; c.fill(); c.strokeStyle = 'rgba(30,20,10,0.8)'; c.lineWidth = 2; c.stroke();
  c.save(); traceSmooth(c, almond); c.clip();
  ell(c, ex + gazeDx, ey - eh * 0.3, ew * 0.38, eh * 1.18, iris, 1);
  ell(c, ex + gazeDx - ew * 0.14, ey - eh * 0.62, 3, 3, '#ffffff', 0.95);
  c.restore();
  c.beginPath(); c.moveTo(ex - ew - 2, ey - 1);
  c.quadraticCurveTo(ex, ey - eh * 1.6, ex + ew + 3, ey - eh * 0.4);
  c.strokeStyle = '#17110a'; c.lineWidth = Math.max(1.7, ew * 0.22); c.lineCap = 'round'; c.stroke();
  c.restore();
}
function taperedLimb(c, p0, p1, w0, w1, fill, stroke = SKIN_D, lw = 2.5) {
  const dx = p1[0] - p0[0], dy = p1[1] - p0[1], len = Math.hypot(dx, dy) || 1;
  const nx = -dy / len, ny = dx / len;
  fillShape(c, [
    [p0[0] + nx * w0, p0[1] + ny * w0], [p1[0] + nx * w1, p1[1] + ny * w1],
    [p1[0] - nx * w1, p1[1] - ny * w1], [p0[0] - nx * w0, p0[1] - ny * w0],
  ], fill, { stroke, lw, smooth: true });
}
function drawFist(c, x, y, r, rot = 0) {
  c.save(); c.translate(x, y); c.rotate(rot);
  ell(c, 0, 0, r, r * 0.85, P.skinLight, 1, 0, SKIN_D, 2.5);
  strokePts(c, [[-r * 0.5, -r * 0.35], [r * 0.1, -r * 0.5], [r * 0.6, -r * 0.3]], 'rgba(120,70,36,0.6)', 2, { smooth: false });
  c.restore();
}
function drawChain(c, from, ctrl, to, links, lw = 5) {
  c.save(); c.strokeStyle = '#3a342c'; c.lineWidth = lw; c.lineCap = 'round';
  const pts = [];
  for (let i = 0; i <= links; i++) {
    const u = i / links, v = 1 - u;
    pts.push([v * v * from[0] + 2 * v * u * ctrl[0] + u * u * to[0], v * v * from[1] + 2 * v * u * ctrl[1] + u * u * to[1]]);
  }
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke();
  for (let i = 0; i <= links; i++) {
    const p = pts[i], q = pts[Math.min(i + 1, links)];
    const a = Math.atan2(q[1] - p[1], q[0] - p[0]) + (i % 2 ? Math.PI / 2 : 0);
    c.beginPath(); c.ellipse(p[0], p[1], lw * 1.35, lw * 0.85, a, 0, Math.PI * 2);
    c.fillStyle = '#6e6355'; c.fill(); c.strokeStyle = '#241f18'; c.lineWidth = 1.8; c.stroke();
  }
  // jagged broken end: two prongs splayed open
  const end = pts[links], prev = pts[links - 1], a = Math.atan2(end[1] - prev[1], end[0] - prev[0]);
  for (const s of [-0.5, 0.5]) {
    c.beginPath(); c.moveTo(end[0], end[1]);
    c.lineTo(end[0] + Math.cos(a + s) * lw * 3.2, end[1] + Math.sin(a + s) * lw * 3.2);
    c.strokeStyle = '#241f18'; c.lineWidth = 3; c.stroke();
  }
  c.restore();
}

// ---------------- background: sky, haze, watchtowers, hills ----------------
function drawWatchtower(c, x, groundY, s, flip, alpha) {
  c.save(); c.globalAlpha = alpha; c.translate(x, groundY); c.scale(flip * s, s);
  const legB = 150, legT = 74, topY = -360;
  strokePts(c, [[-legB, 0], [-legT, topY]], WOOD_XD, 20, { smooth: false });
  strokePts(c, [[legB, 0], [legT, topY]], WOOD_XD, 20, { smooth: false });
  // centre ladder up to the platform
  strokePts(c, [[0, 2], [0, topY + 14]], WOOD_D, 9, { smooth: false });
  for (let ly = -36; ly > topY + 40; ly -= 38) {
    const wHalf = lerp(54, 28, clamp(-ly / 360, 0, 1));
    strokePts(c, [[-wHalf, ly], [wHalf, ly]], WOOD_D, 5, { smooth: false });
  }
  strokePts(c, [[-legB * 0.72, -120], [legB * 0.72, -120]], WOOD_D, 8, { smooth: false });
  strokePts(c, [[-legB * 0.58, -230], [legB * 0.58, -230]], WOOD_D, 8, { smooth: false });
  strokePts(c, [[-legB, -4], [legB * 0.6, -228], [-legB * 0.6, -228], [legB, -4]], WOOD_D, 6, { smooth: false });
  // platform + hut
  fillShape(c, [[-112, topY - 14], [112, topY - 14], [104, topY + 16], [-104, topY + 16]], WOOD, { lw: 3 });
  fillShape(c, [[-78, topY - 112], [78, topY - 112], [78, topY - 10], [-78, topY - 10]], '#7a5a34', { lw: 3 });
  fillShape(c, [[-52, topY - 72], [52, topY - 72], [52, topY - 12], [-52, topY - 12]], '#241a10', { stroke: null });
  // tiny guard standing in the doorway: shoulders + head against the dark
  fillShape(c, [[-20, topY - 12], [-16, topY - 40], [16, topY - 40], [20, topY - 12]], '#446a48', { stroke: null });
  ell(c, 0, topY - 52, 12, 14, '#c98a5a', 1, 0, SKIN_D, 2);
  fillShape(c, [[-13, topY - 56], [-12, topY - 68], [0, topY - 73], [13, topY - 68], [13, topY - 55], [6, topY - 62], [-6, topY - 62]], '#1d1a16', { stroke: null, smooth: true });
  // layered thatch pyramid roof
  fillShape(c, [[-128, topY - 104], [0, topY - 196], [128, topY - 104]], '#9a743f', { lw: 3.5 });
  fillShape(c, [[-104, topY - 104], [0, topY - 168], [104, topY - 104]], '#b08749', { stroke: null });
  fillShape(c, [[-66, topY - 104], [0, topY - 142], [66, topY - 104]], '#c09658', { stroke: null });
  c.save(); c.globalAlpha = 0.55; c.strokeStyle = '#6e5226'; c.lineWidth = 3;
  for (let i = -3; i <= 3; i++) { c.beginPath(); c.moveTo(i * 26, topY - 104); c.lineTo(i * 11, topY - 168 + Math.abs(i) * 7); c.stroke(); }
  c.restore();
  rimStroke(c, [[0, topY - 196], [128, topY - 104]], 5, 0.8);
  strokePts(c, [[0, topY - 204], [0, topY - 228]], WOOD_XD, 6, { smooth: false });
  c.beginPath(); c.moveTo(0, topY - 228); c.lineTo(26, topY - 218); c.lineTo(0, topY - 208); c.closePath();
  c.fillStyle = '#841a1c'; c.fill(); c.strokeStyle = OLIVE; c.lineWidth = 2; c.stroke();
  c.restore();
}
function drawBackground(c, t) {
  const g = c.createLinearGradient(0, -80, 0, H);
  g.addColorStop(0, '#f8e3a1'); g.addColorStop(0.34, '#f2c078'); g.addColorStop(0.62, '#e99f74');
  g.addColorStop(0.82, '#dd8f6d'); g.addColorStop(1, '#b06a48');
  c.fillStyle = g; c.fillRect(-320, -180, W + 640, H + 360);
  const sun = c.createRadialGradient(960, 330, 60, 960, 330, 820);
  sun.addColorStop(0, 'rgba(255,244,190,0.75)'); sun.addColorStop(0.45, 'rgba(246,205,120,0.28)'); sun.addColorStop(1, 'rgba(246,205,120,0)');
  c.fillStyle = sun; c.fillRect(-320, -260, W + 640, 1400);
  // long thin cloud streaks in the battle haze
  for (const [cx2, cy2, cw, al] of [[380, 150, 560, 0.20], [1180, 108, 720, 0.16], [1560, 230, 520, 0.18], [700, 262, 640, 0.12], [180, 330, 420, 0.14]]) {
    ell(c, cx2, cy2, cw, 17, `rgba(255,242,214,${al})`, 1);
    ell(c, cx2 + 30, cy2 + 13, cw * 0.72, 10, `rgba(232,156,116,${al * 0.7})`, 1);
  }
  // distant pink hills
  fillShape(c, [[-320, 760], [160, 600], [520, 668], [900, 592], [1300, 664], [1700, 604], [2240, 720], [2240, 1080], [-320, 1080]], '#c07a58', { stroke: null, smooth: true, alpha: 0.55 });
  fillShape(c, [[-320, 820], [300, 716], [760, 772], [1240, 724], [1700, 778], [2240, 820], [2240, 1080], [-320, 1080]], '#a86a4c', { stroke: null, smooth: true, alpha: 0.6 });
  // thatched mine watchtowers in the haze
  drawWatchtower(c, 272, 746, 0.92, 1, 0.92);
  drawWatchtower(c, 1662, 740, 0.98, -1, 0.95);
  drawWatchtower(c, 1852, 724, 0.5, 1, 0.45);
  drawWatchtower(c, 84, 728, 0.46, -1, 0.38);
  // soft battle-haze bands + dust puffs
  hazeBand(c, 480, 700, 900, 120, 0.20);
  hazeBand(c, 1480, 716, 950, 130, 0.18);
  hazeBand(c, 960, 620, 1300, 90, 0.12);
  // slow smoke plumes rising behind the hills
  for (const [sx, ph, ss2] of [[520, 0, 1], [1420, 2.2, 1.25], [820, 4.1, 0.8]]) {
    for (let i = 0; i < 4; i++) {
      const pu = i / 4, drift = Math.sin(t * 0.3 + ph + i * 1.3) * 16 * pu;
      ell(c, sx + drift + pu * 60, 660 - pu * 210 * ss2, (34 + pu * 66) * ss2, (15 + pu * 26) * ss2, `rgba(214,178,158,${0.20 - pu * 0.11})`, 1);
    }
  }
  for (const d of dust) {
    const dx = Math.sin(t * 0.35 + d.ph) * 14, dy = Math.cos(t * 0.28 + d.ph * 1.7) * 6;
    ell(c, d.x + dx, d.y + dy, d.r * 2.4, d.r * 1.1, 'rgba(247,224,178,0.20)', 1);
  }
  // ground plane
  fillShape(c, [[-320, 800], [420, 756], [1000, 778], [1600, 756], [2240, 796], [2240, 1080], [-320, 1080], [960, 1080]], '#9a6c43', { stroke: null, smooth: true });
  fillShape(c, [[-320, 900], [600, 862], [1300, 884], [2240, 868], [2240, 1080], [-320, 1080]], '#8a5c38', { stroke: null, smooth: true, alpha: 0.7 });
  // cart ruts converging toward the cart
  strokePts(c, [[700, 1080], [880, 880], [925, 792]], 'rgba(70,45,22,0.5)', 9);
  strokePts(c, [[1250, 1080], [1080, 882], [1035, 792]], 'rgba(70,45,22,0.5)', 9);
  strokePts(c, [[860, 1080], [940, 900], [960, 802]], 'rgba(120,82,44,0.6)', 5);
  // distant birds
  c.save(); c.strokeStyle = 'rgba(74,52,30,0.65)'; c.lineWidth = 3.5; c.lineCap = 'round';
  for (const [bx, by, ph, s] of [[420, 210, 0, 1], [520, 168, 2, 0.7], [1420, 190, 4, 0.9], [1540, 240, 1, 0.6]]) {
    const flap = Math.sin(t * 1.6 + ph) * 6 * s, x = bx + Math.sin(t * 0.11 + ph) * 26;
    c.beginPath(); c.moveTo(x - 18 * s, by + flap); c.quadraticCurveTo(x, by - 7 * s, x + 18 * s, by + flap); c.stroke();
  }
  c.restore();
}

// ---------------- crisp midground crowd (behind the cart) ----------------
function drawMidFigure(c, f, t, cheer) {
  const bob = Math.sin(t * 2.3 + f.ph) * (2 + 7 * cheer);
  const h = f.h, headR = h * 0.105;
  c.save(); c.translate(f.x, f.feetY + bob);
  const outer = f.x < 960 ? -1 : 1;
  const hx = outer * h * 0.30, hy = -h * 0.80;
  // trouser legs below the tunic hem + bare feet
  for (const sgn of [-1, 1]) {
    taperedLimb(c, [sgn * h * 0.075, -h * 0.30], [sgn * h * 0.095, -h * 0.04], h * 0.048, h * 0.036, '#4a3826', '#2e2114', 2.2);
    ell(c, sgn * h * 0.095, -h * 0.015, h * 0.045, h * 0.022, f.skin, 1, 0, SKIN_D, 1.8);
  }
  // tunic torso to the hem at -0.30h, belt line, shadow side
  fillShape(c, [[-h * 0.165, -h * 0.28], [-h * 0.15, -h * 0.52], [-h * 0.10, -h * 0.66], [h * 0.10, -h * 0.66], [h * 0.15, -h * 0.52], [h * 0.165, -h * 0.28]], f.robe, { lw: 3, smooth: true });
  fillShape(c, [[h * 0.02, -h * 0.66], [h * 0.10, -h * 0.66], [h * 0.15, -h * 0.52], [h * 0.165, -h * 0.28], [h * 0.03, -h * 0.28]], 'rgba(20,16,8,0.28)', { stroke: null, smooth: true });
  strokePts(c, [[-h * 0.155, -h * 0.43], [h * 0.155, -h * 0.43]], '#8a6a42', 5, { smooth: false });
  rimStroke(c, [[h * 0.10, -h * 0.66], [h * 0.15, -h * 0.52]], 3.5, 0.65);
  // inner arm hanging by the hem
  taperedLimb(c, [-outer * h * 0.10, -h * 0.60], [-outer * h * 0.17, -h * 0.34], h * 0.042, h * 0.03, f.robe, SKIN_D, 2);
  ell(c, -outer * h * 0.17, -h * 0.32, h * 0.035, h * 0.045, f.skin, 1, 0, SKIN_D, 1.8);
  // weapon arm raised on the outer side, weapon held high
  const elbX = outer * h * 0.27, elbY = -h * 0.68;
  taperedLimb(c, [outer * h * 0.10, -h * 0.60], [elbX, elbY], h * 0.045, h * 0.034, f.robe, SKIN_D, 2);
  taperedLimb(c, [elbX, elbY], [hx, hy], h * 0.034, h * 0.026, f.robe, SKIN_D, 2);
  if (f.weapon === 'spear') {
    const sx = hx + outer * h * 0.05, sy = hy - h * 0.34;
    strokePts(c, [[hx, hy + h * 0.16], [sx, sy]], '#3a2413', 5, { smooth: false });
    fillShape(c, [[sx, sy - h * 0.15], [sx + h * 0.038, sy - h * 0.05], [sx, sy + h * 0.02], [sx - h * 0.038, sy - h * 0.05]], '#bfb096', { lw: 2 });
  } else {
    const bx = hx + outer * h * 0.10, by = hy - h * 0.30;
    strokePts(c, [[hx, hy], [hx + outer * h * 0.03, hy - h * 0.06]], '#3a2a16', 6, { smooth: false });
    fillShape(c, [[hx - h * 0.02, hy - h * 0.05], [bx - h * 0.018, by + h * 0.06], [bx + h * 0.014, by], [hx + h * 0.022, hy - h * 0.09]], '#c9bb9e', { lw: 2 });
  }
  drawFist(c, hx, hy, h * 0.05, outer * 0.4);
  // head: 3/4 face turned toward the cart, two almond eyes, small brows
  const hy2 = -h * 0.66 - headR * 0.92;
  const gaze = outer > 0 ? -3 : 3; // look inward toward the cart
  fillShape(c, [[-headR * 0.85, hy2 + headR * 0.65], [-headR * 0.72, hy2 - headR * 0.55], [0, hy2 - headR * 1.0], [headR * 0.74, hy2 - headR * 0.6], [headR * 0.84, hy2 + headR * 0.2], [headR * 0.45, hy2 + headR * 0.92], [-headR * 0.35, hy2 + headR * 1.02]], f.skin, { stroke: SKIN_D, lw: 2.2, smooth: true });
  fillShape(c, [[-headR * 0.88, hy2 + headR * 0.5], [-headR * 0.8, hy2 - headR * 0.72], [-headR * 0.08, hy2 - headR * 1.12], [headR * 0.74, hy2 - headR * 0.75], [headR * 0.9, hy2 - headR * 0.08], [headR * 0.52, hy2 - headR * 0.42], [headR * 0.08, hy2 - headR * 0.68], [-headR * 0.48, hy2 - headR * 0.58], [-headR * 0.72, hy2 - headR * 0.12]], '#1d1a16', { stroke: '#0d0c0a', lw: 2, smooth: true });
  if (f.ph > 3.1) ell(c, -headR * 0.05, hy2 - headR * 1.2, headR * 0.32, headR * 0.22, '#1d1a16', 1, 0.2, '#0d0c0a', 1.8);
  strokePts(c, [[-headR * 0.52, hy2 - headR * 0.18], [-headR * 0.3, hy2 - headR * 0.26], [-headR * 0.1, hy2 - headR * 0.19]], '#241a12', 2.2);
  strokePts(c, [[headR * 0.12, hy2 - headR * 0.19], [headR * 0.34, hy2 - headR * 0.26], [headR * 0.54, hy2 - headR * 0.17]], '#241a12', 2.2);
  drawEye(c, -headR * 0.32, hy2 + headR * 0.1, headR * 0.27, headR * 0.14, gaze);
  drawEye(c, headR * 0.34, hy2 + headR * 0.1, headR * 0.27, headR * 0.14, gaze);
  strokePts(c, [[gaze * 0.4, hy2 + headR * 0.18], [gaze * 0.4 - 2, hy2 + headR * 0.42]], 'rgba(160,96,52,0.7)', 2.2, { smooth: false });
  strokePts(c, [[-headR * 0.16, hy2 + headR * 0.62], [headR * 0.05, hy2 + headR * 0.66], [headR * 0.24, hy2 + headR * 0.6]], '#7d3327', 2.6);
  c.restore();
}

// ---------------- the money cart ----------------
function drawWheel(c, x, y, r, t) {
  c.save(); c.translate(x, y);
  c.beginPath(); c.arc(0, 0, r, 0, Math.PI * 2); c.fillStyle = WOOD_D; c.fill();
  c.beginPath(); c.arc(0, 0, r, 0, Math.PI * 2); c.strokeStyle = OLIVE; c.lineWidth = 6; c.stroke();
  c.beginPath(); c.arc(0, 0, r * 0.86, 0, Math.PI * 2); c.strokeStyle = WOOD_L; c.lineWidth = 9; c.stroke();
  c.strokeStyle = WOOD; c.lineWidth = 11; c.lineCap = 'round';
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2 + 0.25;
    c.beginPath(); c.moveTo(Math.cos(a) * r * 0.16, Math.sin(a) * r * 0.16); c.lineTo(Math.cos(a) * r * 0.82, Math.sin(a) * r * 0.82); c.stroke();
  }
  ell(c, 0, 0, r * 0.20, r * 0.20, '#8a5f36', 1, 0, OLIVE, 4);
  ell(c, 0, 0, r * 0.09, r * 0.09, IRON, 1, 0, OLIVE, 2.5);
  c.save(); c.strokeStyle = 'rgba(255,249,234,0.75)'; c.lineWidth = 5;
  c.beginPath(); c.arc(0, 0, r * 0.93, Math.PI * 1.05, Math.PI * 1.5); c.stroke(); c.restore();
  c.restore();
}
function drawSack(c, x, y, s, rot, t, seedPh) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  fillShape(c, [[-44, 8], [-40, -52], [-16, -78], [14, -82], [38, -54], [44, 6], [30, 34], [-28, 36]], '#c9a86a', { lw: 3.5, smooth: true });
  fillShape(c, [[10, -80], [38, -54], [44, 6], [30, 34], [8, 36], [14, -30]], '#b28c4e', { stroke: null, smooth: true });
  strokePts(c, [[-38, -42], [6, -50], [40, -40]], 'rgba(110,75,30,0.7)', 4);
  strokePts(c, [[-30, 12], [12, 4], [34, 14]], 'rgba(110,75,30,0.5)', 3.5);
  // tied neck + knot
  fillShape(c, [[-14, -76], [12, -80], [8, -102], [-4, -108], [-14, -96]], '#a37f42', { lw: 3, smooth: true });
  strokePts(c, [[-12, -74], [10, -78]], '#6e4a1e', 6, { smooth: false });
  // patch
  fillShape(c, [[-24, -18], [-2, -24], [2, -2], [-20, 4]], '#dec07e', { lw: 2.5 });
  // coin glint
  const tw = 0.35 + 0.65 * Math.max(0, Math.sin(t * 2.6 + seedPh));
  star4(c, 22, -52, 13, tw * 0.9, seedPh);
  c.restore();
}
function drawCartBase(c, t) {
  // ground shadow + wheels (bed front hides wheel tops)
  ell(c, 965, 928, 380, 34, 'rgba(52,34,16,0.45)', 1);
  drawWheel(c, 762, 818, 112, t);
  drawWheel(c, 1172, 818, 112, t);
  // shafts extending to the right, propped down (short: the cart is parked)
  strokePts(c, [[1230, 712], [1312, 722], [1396, 752]], WOOD_XD, 15, { smooth: false });
  strokePts(c, [[1230, 742], [1316, 748], [1396, 764]], WOOD_D, 12, { smooth: false });
  strokePts(c, [[1396, 752], [1396, 792]], WOOD_XD, 10, { smooth: false });
  strokePts(c, [[1362, 742], [1430, 756]], WOOD_XD, 9, { smooth: false });
  // bed front face with planks + iron bands
  fillShape(c, [[632, 668], [1296, 668], [1296, 752], [632, 752]], WOOD, { lw: 4.5 });
  fillShape(c, [[632, 668], [1296, 668], [1296, 688], [632, 688]], WOOD_L, { lw: 3 });
  fillShape(c, [[632, 724], [1296, 724], [1296, 752], [632, 752]], WOOD_D, { lw: 3 });
  for (const px of [760, 900, 1040, 1180]) strokePts(c, [[px, 670], [px, 750]], WOOD_XD, 5, { smooth: false });
  for (const px of [680, 950, 1248]) fillShape(c, [[px, 664], [px + 26, 664], [px + 26, 756], [px, 756]], IRON, { lw: 2.5 });
  rimStroke(c, [[632, 668], [1296, 668]], 6, 0.85);
  // painted sign board
  c.save(); c.translate(905, 714); c.rotate(-0.015);
  fillShape(c, [[-132, -27], [132, -27], [127, 27], [-127, 27]], '#4a3016', { lw: 4 });
  c.restore();
  label(c, 'XE TIỀN', 905, 716, { size: 40, color: '#fbf5d9' });
  // bed top surface strip (figures stand on it)
  fillShape(c, [[622, 668], [650, 634], [1306, 634], [1296, 668]], WOOD_L, { lw: 3.5 });
  strokePts(c, [[650, 634], [1306, 634]], WOOD_XD, 4, { smooth: false });
  rimStroke(c, [[650, 634], [1306, 634]], 4.5, 0.7);
  // spilled gold on the ground by the wheels
  for (const gpt of goldPile) {
    fillShape(c, [[gpt.x - gpt.r, gpt.y], [gpt.x, gpt.y - gpt.r * 0.8], [gpt.x + gpt.r, gpt.y - gpt.r * 0.2], [gpt.x + gpt.r * 0.7, gpt.y + gpt.r * 0.7], [gpt.x - gpt.r * 0.7, gpt.y + gpt.r * 0.7]], P.goldBright, { lw: 2 });
  }
  for (let i = 0; i < goldPile.length; i += 6) {
    const gpt = goldPile[i], tw = 0.3 + 0.7 * Math.max(0, Math.sin(t * 3.1 + gpt.ph));
    star4(c, gpt.x, gpt.y - 6, 12, tw * 0.85, gpt.ph);
  }
}

// ---------------- cage ----------------
const CAGE = { x0: 1022, x1: 1244, y0: 322, y1: 638, hingeX: 1236, doorW: 176 };
function drawCageBack(c) {
  // shadowed interior back panel behind the prisoner
  fillShape(c, [[CAGE.x0 + 10, CAGE.y0 + 30], [CAGE.x1 - 10, CAGE.y0 + 30], [CAGE.x1 - 10, CAGE.y1], [CAGE.x0 + 10, CAGE.y1]], '#54402a', { stroke: null });
  fillShape(c, [[CAGE.x0 + 10, CAGE.y0 + 30], [CAGE.x0 + 90, CAGE.y0 + 30], [CAGE.x0 + 90, CAGE.y1], [CAGE.x0 + 10, CAGE.y1]], 'rgba(30,20,10,0.35)', { stroke: null });
  // cross braces on the back
  strokePts(c, [[CAGE.x0 + 16, CAGE.y0 + 40], [CAGE.x1 - 16, CAGE.y1 - 10]], 'rgba(28,22,14,0.55)', 7, { smooth: false });
  strokePts(c, [[CAGE.x1 - 16, CAGE.y0 + 40], [CAGE.x0 + 16, CAGE.y1 - 10]], 'rgba(28,22,14,0.55)', 7, { smooth: false });
}
function drawCageFront(c, t, doorOpen, unlock) {
  const { x0, x1, y0, y1, hingeX, doorW } = CAGE;
  // fixed frame: top/bottom rails + corner posts
  fillShape(c, [[x0 - 8, y0 - 10], [x1 + 8, y0 - 10], [x1 + 8, y0 + 18], [x0 - 8, y0 + 18]], IRON, { lw: 3 });
  fillShape(c, [[x0 - 8, y1 - 16], [x1 + 8, y1 - 16], [x1 + 8, y1 + 12], [x0 - 8, y1 + 12]], IRON, { lw: 3 });
  fillShape(c, [[x0 - 8, y0 - 10], [x0 + 16, y0 - 10], [x0 + 16, y1 + 8], [x0 - 8, y1 + 8]], IRON, { lw: 3 });
  fillShape(c, [[x1 - 16, y0 - 10], [x1 + 8, y0 - 10], [x1 + 8, y1 + 8], [x1 - 16, y1 + 8]], IRON, { lw: 3 });
  rimStroke(c, [[x0 - 8, y0 - 10], [x1 + 8, y0 - 10]], 5, 0.85);
  // rivets
  for (const [rx, ry] of [[x0 + 4, y0 + 4], [x1 - 4, y0 + 4], [x0 + 4, y1 - 2], [x1 - 4, y1 - 2], [(x0 + x1) / 2, y0 + 4]])
    ell(c, rx, ry, 5, 5, '#8a7c66', 1, 0, OLIVE, 1.8);
  // door: hinged at right post; free edge sweeps toward viewer (right + down, compressing)
  const ang = easeOutCubic(clamp(doorOpen, 0, 1)) * 1.85;
  const freeX = hingeX - doorW * Math.cos(ang) * (1 - doorOpen * 0.15) + doorOpen * 58;
  const freeDrop = doorOpen * 30;
  const topY = y0 + 18, botY = y1 - 16;
  // door panel shadow on the bed when open
  if (doorOpen > 0.05) ell(c, (hingeX + freeX) / 2, y1 + 18, Math.abs(hingeX - freeX) * 0.55 + 30, 14, 'rgba(40,26,12,0.4)', doorOpen * 0.8);
  // door top/bottom rails following the swing
  strokePts(c, [[freeX, topY + freeDrop * 0.4], [hingeX, topY]], IRON, 13, { smooth: false });
  strokePts(c, [[freeX, botY + freeDrop], [hingeX, botY]], IRON, 13, { smooth: false });
  // door vertical bars between free edge and hinge
  const bars = 5;
  for (let i = 0; i <= bars; i++) {
    const u = i / bars, bx = lerp(freeX, hingeX, u);
    const ty = lerp(topY + freeDrop * 0.4, topY, u), by = lerp(botY + freeDrop, botY, u);
    strokePts(c, [[bx, ty], [bx, by]], i === 0 ? '#241f18' : IRON, i === 0 ? 12 : 9, { smooth: false });
    if (i > 0 && i < bars) strokePts(c, [[bx - 3, ty + 6], [bx - 3, by - 6]], 'rgba(255,249,234,0.35)', 3, { smooth: false });
  }
  // hinges at the right post
  for (const hy of [topY + 46, botY - 46]) {
    fillShape(c, [[hingeX - 6, hy - 13], [hingeX + 14, hy - 13], [hingeX + 14, hy + 13], [hingeX - 6, hy + 13]], '#574c3e', { lw: 2.5 });
    ell(c, hingeX + 4, hy, 5, 5, '#2b2620', 1, 0, OLIVE, 1.8);
  }
  // padlock on the free edge; swings open and drops once unlocked
  const lx = freeX - 4, ly = lerp(topY, botY, 0.44) + freeDrop * 0.75;
  const shake = unlock < 1 ? Math.sin(t * 30) * 1.6 * (1 - unlock) * ss(1.2, 1.6, t) : 0;
  c.save(); c.translate(lx + shake, ly); c.rotate(unlock * 0.9 + shake * 0.02);
  // shackle: closed arc before unlock, sprung open after
  c.beginPath();
  if (unlock < 0.5) c.arc(0, -6, 17, Math.PI, 0);
  else { c.arc(-10, -8, 15, Math.PI * 0.9, Math.PI * 1.7); c.moveTo(8, -20); c.lineTo(20, -30); }
  c.strokeStyle = '#8a7c66'; c.lineWidth = 7; c.stroke();
  c.strokeStyle = '#241f18'; c.lineWidth = 1.6;
  c.beginPath(); if (unlock < 0.5) c.arc(0, -6, 17, Math.PI, 0); else c.arc(-10, -8, 15, Math.PI * 0.9, Math.PI * 1.7); c.stroke();
  fillShape(c, [[-21, -8], [21, -8], [24, 24], [-24, 24]], '#7d6a4a', { lw: 3 });
  fillShape(c, [[-21, -8], [0, -8], [0, 24], [-24, 24]], '#9a855e', { stroke: null });
  ell(c, 0, 7, 4.5, 6, '#241f18', 1);
  strokePts(c, [[0, 10], [0, 18]], '#241f18', 4, { smooth: false });
  c.restore();
  // unlock sparkle + expanding ring (t≈2.0-2.9)
  const ring = ss(2.0, 2.9, t);
  if (ring > 0 && ring < 1) {
    c.save(); c.globalAlpha = (1 - ring) * 0.8; c.strokeStyle = '#ffe9a8'; c.lineWidth = 4;
    c.beginPath(); c.arc(lx, ly, 14 + ring * 78, 0, Math.PI * 2); c.stroke(); c.restore();
    for (let i = 0; i < 6; i++) {
      const a = (i / 6) * Math.PI * 2 + 0.4;
      star4(c, lx + Math.cos(a) * (26 + ring * 40), ly + Math.sin(a) * (26 + ring * 40), 13 * (1 - ring) + 3, (1 - ring) * 0.9, a);
    }
  }
  return { lockX: lx, lockY: ly };
}

// ---------------- LINH ----------------
function drawLinh(c, t, unlock, burst, cheer) {
  const stepBack = 38 * ss(2.15, 3.3, t);
  const anchorX = 908 - stepBack, feetY = 650;
  const breathe = Math.sin(t * 1.35) * 2;
  const reach = 1 - ss(2.25, 3.15, t); // 1 = reaching to the lock
  c.save(); c.translate(anchorX, feetY + breathe * 0.4); c.rotate(-0.02 - 0.02 * ss(2.2, 3.4, t));
  // back hair mass
  fillShape(c, [[-52, -196], [-58, -296], [-38, -340], [30, -348], [58, -318], [60, -210], [44, -150], [6, -138], [-34, -146]], '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  // neck (short, shadow sliver under the chin)
  fillShape(c, [[-16, -252], [16, -252], [18, -196], [-18, -196]], P.skinMid, { stroke: SKIN_D, lw: 2.5 });
  fillShape(c, [[-16, -252], [16, -252], [17, -228], [-17, -228]], P.skinShadow, { stroke: null });
  // robe / cloak body
  fillShape(c, [[-86, 4], [-74, -96], [-52, -168], [-20, -196], [30, -198], [62, -164], [78, -90], [84, 4]], P.crimson, { lw: 4, smooth: true });
  fillShape(c, [[30, -198], [62, -164], [78, -90], [84, 4], [38, 4], [36, -110]], '#641616', { stroke: null, smooth: true });
  fillShape(c, [[-58, -150], [-72, -60], [-64, 2], [-34, 2], [-36, -120]], '#9e2323', { stroke: null, smooth: true });
  // sandals peeking below the hem
  ell(c, -34, 4, 17, 7, P.skinLight, 1, 0, SKIN_D, 2);
  ell(c, 30, 5, 17, 7, P.skinLight, 1, 0, SKIN_D, 2);
  // collar V (short inset, sits above the breastplate)
  fillShape(c, [[-14, -211], [21, -213], [7, -187], [-2, -183]], '#e8d5a8', { lw: 2.5 });
  // gold breastplate (angular, following s01's Linh)
  const plate = [[-62, -168], [58, -170], [70, -104], [58, -52], [0, -42], [-56, -54], [-68, -108]];
  fillShape(c, plate, P.gold, { lw: 4 });
  fillShape(c, [[-62, -168], [0, -170], [0, -42], [-56, -54], [-68, -108]], '#c98f45', { stroke: null });
  fillShape(c, [[58, -170], [70, -104], [58, -52], [0, -42], [0, -170]], '#8a5a28', { stroke: null });
  c.save(); tracePoly(c, plate); c.clip();
  drawMeanderBand(c, -60, -122, 118, 26, '#6e4519', 4); c.restore();
  strokePts(c, [[-64, -146], [64, -147]], OLIVE, 3, { smooth: false });
  fillShape(c, [[-52, -190], [-16, -200], [-20, -168], [-54, -160]], P.goldBright, { lw: 3 });
  fillShape(c, [[16, -200], [52, -192], [54, -160], [20, -168]], P.goldBright, { lw: 3 });
  // ---- arms (posed by keyframes, world-anchored reach to the lock) ----
  // far (viewer-left) arm: hangs, then raised cheering late
  const lRaise = ss(3.2, 4.3, t);
  const lHand = [lerp(-72, -128, lRaise), lerp(-52, -268, lRaise) + Math.sin(t * 2.4) * 5 * lRaise];
  const lElbow = [-92, lerp(-120, -196, lRaise)];
  taperedLimb(c, [-40, -182], lElbow, 21, 15, P.crimson, '#3d1410', 3);
  taperedLimb(c, lElbow, lHand, 15, 11, P.crimson, '#3d1410', 3);
  ell(c, lElbow[0], lElbow[1], 14, 13, P.crimson, 1, 0, '#3d1410', 2.5); // elbow joint, no balloon gap
  if (lRaise > 0.6) drawFist(c, lHand[0], lHand[1] - 4, 13, -0.3);
  else ell(c, lHand[0], lHand[1], 12, 15, P.skinLight, 1, 0, SKIN_D, 2.4);
  // near (viewer-right) arm: reaches to the lock, then retracts and raises
  c.save(); c.translate(-stepBack, 0); // cancel the anchor shift for the world-lock reach, re-add lean below
  const lockLocal = [1052 - (908 - stepBack) - stepBack, 468 - feetY]; // hand on the padlock at (1052,468)
  const raisedLocal = [96 + stepBack, -286 + Math.sin(t * 2.7 + 1) * 6]; // +stepBack cancels the inner -stepBack shift
  const rHand = [lerp(raisedLocal[0], lockLocal[0] + stepBack, reach), lerp(raisedLocal[1], lockLocal[1], reach)];
  const rElbow = [(rHand[0] + 34) * 0.55 + 18, (rHand[1] - 178) * 0.5 + 26];
  taperedLimb(c, [34, -182], rElbow, 22, 15, P.crimson, '#3d1410', 3);
  taperedLimb(c, rElbow, rHand, 15, 10, P.crimsonBright, '#3d1410', 3);
  ell(c, rElbow[0], rElbow[1], 13, 12, P.crimson, 1, 0, '#3d1410', 2.5);
  // gold cuff at the wrist
  const wristA = Math.atan2(rHand[1] - rElbow[1], rHand[0] - rElbow[0]);
  c.save(); c.translate(rHand[0] - Math.cos(wristA) * 10, rHand[1] - Math.sin(wristA) * 10); c.rotate(wristA);
  fillShape(c, [[-8, -12], [8, -11], [8, 11], [-8, 12]], P.gold, { lw: 2.5 }); c.restore();
  // hand: open fingers on the lock early, fist up late
  if (reach > 0.45) {
    ell(c, rHand[0], rHand[1], 13, 12, P.skinLight, 1, 0.4, SKIN_D, 2.4);
    for (const [fx, fy] of [[10, -6], [13, 2], [10, 10]]) ell(c, rHand[0] + fx, rHand[1] + fy, 7, 4.5, P.skinLight, 1, 0.5, SKIN_D, 2);
    // the key, turning in the lock while unlock progresses
    c.save(); c.translate(rHand[0] + 16, rHand[1] - 2); c.rotate(-0.4 + unlock * 1.1);
    strokePts(c, [[0, 0], [26, 2]], '#b97b47', 5, { smooth: false });
    c.beginPath(); c.arc(32, 2, 7, 0, Math.PI * 2); c.strokeStyle = '#b97b47'; c.lineWidth = 4; c.stroke();
    strokePts(c, [[18, 2], [18, 10]], '#b97b47', 4, { smooth: false });
    c.restore();
  } else drawFist(c, rHand[0], rHand[1], 13, 0.3);
  c.restore();
  // ---- head: 3/4 toward the prisoner (viewer right), tapered jaw ----
  const face = [[-40, -282], [-32, -322], [10, -338], [44, -324], [52, -284], [44, -242], [20, -228], [-12, -230], [-34, -244]];
  fillShape(c, face, P.skinLight, { stroke: SKIN_D, lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[26, -330], [50, -284], [42, -240], [16, -224], [28, -282]], 'rgba(184,106,66,0.45)', { stroke: null, smooth: true });
  c.restore();
  // confident brows angled down toward the cage, easing to triumphant late
  const browLift = ss(2.4, 3.6, t) * 5;
  strokePts(c, [[-30, -292 - browLift * 0.4], [-12, -298 - browLift], [4, -292 - browLift * 0.5]], '#1c1713', 6.5);
  strokePts(c, [[14, -293 - browLift * 0.5], [30, -299 - browLift], [44, -292 - browLift * 0.3]], '#1c1713', 6.5);
  const gazeL = lerp(4, -3, ss(3.4, 4.6, t)); // watches the lock, then turns to the crowd
  drawEye(c, -18, -278, 13, 5.5, gazeL);
  drawEye(c, 26, -278, 15, 6, gazeL);
  strokePts(c, [[2, -274], [0, -258]], 'rgba(160,96,52,0.75)', 2.8, { smooth: false });
  fillShape(c, [[-2, -256], [8, -254], [3, -248]], 'rgba(184,106,66,0.5)', { stroke: null, smooth: true });
  // mouth: firm early, open smile late
  if (burst > 0.55) {
    fillShape(c, [[-3, -240], [16, -240], [12, -231], [1, -231]], '#7d3327', { lw: 2.5, smooth: true });
    fillShape(c, [[-1, -240], [14, -240], [12, -236], [0, -236]], '#fff9ea', { stroke: null, smooth: true });
  } else strokePts(c, [[-4, -238], [6, -235], [17, -238]], '#7d3327', 4);
  // front hair: sweep + pointed locks, cream rim on the outer edge
  fillShape(c, [[-46, -286], [-44, -330], [-16, -352], [28, -350], [52, -328], [54, -284], [38, -312], [24, -336], [-10, -338], [-34, -320], [-42, -296]], '#15161c', { stroke: '#0b0b0c', lw: 3, smooth: true });
  fillShape(c, [[-48, -284], [-40, -264], [-41, -216], [-47, -198], [-52, -238]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  fillShape(c, [[50, -306], [59, -264], [56, -216], [48, -202], [45, -254]], '#15161c', { stroke: '#0b0b0c', lw: 2.5 });
  rimStroke(c, [[27, -347], [49, -327], [53, -290]], 4, 0.75);
  c.restore();
}

// ---------------- the bearded prisoner ----------------
function drawPrisoner(c, t, burst) {
  // anchor travels from inside the cage out onto the bed, toward the viewer
  const b = easeOutCubic(clamp(burst, 0, 1));
  const ax = lerp(1136, 1172, b);
  const ay = lerp(636, 668, b) + Math.sin(t * 1.8) * 1.6 * (1 - b);
  const sc = lerp(0.94, 1.14, b);
  const crouch = 1 - b;
  const armRaise = ss(2.35, 3.5, t);
  c.save(); c.translate(ax, ay); c.scale(sc, sc);
  c.rotate(lerp(0.06, -0.03, b));
  const hipY = lerp(-84, -138, b), shY = lerp(-176, -216, b);
  const headCY = shY - 58 + crouch * 20;
  // legs: trousers, knees bent while crouched in the cage
  const kneeSpread = lerp(54, 20, b), footSpread = lerp(38, 30, b);
  const kneeY = lerp(-40, -68, b);
  for (const sgn of [-1, 1]) {
    taperedLimb(c, [sgn * 18, hipY], [sgn * kneeSpread, kneeY], 17, 13, '#5a4630', '#33261a', 3);
    taperedLimb(c, [sgn * kneeSpread, kneeY], [sgn * footSpread, -8], 12, 9, '#66523a', '#33261a', 3);
    ell(c, sgn * footSpread + (sgn > 0 ? 4 : -4), -2, 15, 7.5, P.skinLight, 1, sgn * 0.15, SKIN_D, 2.4);
  }
  // tattered shirt torso, leaning forward while crouched
  const leanX = crouch * 26;
  fillShape(c, [[-44 + leanX, hipY + 16], [-48 + leanX, shY + 30], [-34 + leanX, shY], [36 + leanX, shY + 4], [46 + leanX, shY + 34], [40 + leanX, hipY + 14], [22 + leanX, hipY + 26], [4 + leanX, hipY + 34], [-16 + leanX, hipY + 24], [-30 + leanX, hipY + 30]], '#6a7a52', { lw: 3.5, smooth: true });
  fillShape(c, [[14 + leanX, shY + 4], [36 + leanX, shY + 4], [46 + leanX, shY + 34], [40 + leanX, hipY + 14], [18 + leanX, hipY + 10]], '#4c5c3a', { stroke: null, smooth: true });
  // torn hem triangles
  for (const [tx, ty, tw] of [[-26, hipY + 22, 12], [0, hipY + 30, 10], [26, hipY + 16, 12]]) {
    fillShape(c, [[tx - tw / 2, ty], [tx + tw / 2, ty], [tx, ty + 16]], '#6a7a52', { lw: 2 });
  }
  // rope belt
  strokePts(c, [[-42 + leanX, hipY + 12], [0 + leanX, hipY + 20], [42 + leanX, hipY + 10]], '#8a6a42', 7, { smooth: false });
  strokePts(c, [[42 + leanX, hipY + 10], [52 + leanX, hipY + 30]], '#8a6a42', 5, { smooth: false });
  rimStroke(c, [[36 + leanX, shY + 4], [46 + leanX, shY + 34]], 4.5, 0.8);
  // arms: from gripping knees/bars to raised high with broken chains
  const sway = Math.sin(t * 2.1) * (4 + 7 * armRaise);
  const handL = [lerp(-64, -96, armRaise) + sway * 0.4, lerp(-84, shY - 128, armRaise)];
  const handR = [lerp(70, 102, armRaise) - sway * 0.4, lerp(-66, shY - 138, armRaise) + Math.sin(t * 2.1 + 1.2) * 5 * armRaise];
  const elbL = [(handL[0] - 34) * 0.5 - 14, (handL[1] + shY + 24) * 0.5 + (1 - armRaise) * 16];
  const elbR = [(handR[0] + 34) * 0.5 + 14, (handR[1] + shY + 24) * 0.5 + (1 - armRaise) * 16];
  taperedLimb(c, [-34 + leanX, shY + 10], elbL, 16, 12, '#5d6c46', '#37422a', 3);
  taperedLimb(c, elbL, handL, 11, 8.5, P.skinMid, SKIN_D, 2.5);
  taperedLimb(c, [34 + leanX, shY + 10], elbR, 16, 12, '#6a7a52', '#37422a', 3);
  taperedLimb(c, elbR, handR, 11, 8.5, P.skinLight, SKIN_D, 2.5);
  // iron cuffs at the wrists
  for (const [hx, hy, ex, ey] of [[handL[0], handL[1], elbL[0], elbL[1]], [handR[0], handR[1], elbR[0], elbR[1]]]) {
    const a = Math.atan2(hy - ey, hx - ex);
    c.save(); c.translate(hx - Math.cos(a) * 9, hy - Math.sin(a) * 9); c.rotate(a);
    fillShape(c, [[-7, -10], [7, -10], [7, 10], [-7, 10]], '#574c3e', { lw: 2.5 }); c.restore();
  }
  // broken chains dangling from the cuffs (swing grows with the cheer)
  const swing = Math.sin(t * 2.3) * (6 + 14 * armRaise);
  drawChain(c, [handL[0], handL[1] + 4], [handL[0] - 34 + swing, handL[1] + 62], [handL[0] - 54 + swing * 1.4, handL[1] + 104], 7, 6.5);
  drawChain(c, [handR[0], handR[1] + 4], [handR[0] + 38 - swing, handR[1] + 66], [handR[0] + 62 - swing * 1.4, handR[1] + 108], 7, 6.5);
  drawFist(c, handL[0], handL[1], 12, armRaise * 0.5);
  drawFist(c, handR[0], handR[1], 12, -armRaise * 0.5);
  // neck + head
  fillShape(c, [[-14 + leanX, shY - 16], [15 + leanX, shY - 16], [16 + leanX, shY + 14], [-15 + leanX, shY + 14]], P.skinMid, { stroke: SKIN_D, lw: 2.5 });
  const hx0 = leanX + crouch * 6;
  // wild hair mass behind the head
  fillShape(c, [[hx0 - 40, headCY + 18], [hx0 - 44, headCY - 26], [hx0 - 26, headCY - 52], [hx0 - 6, headCY - 60], [hx0 + 16, headCY - 62], [hx0 + 38, headCY - 40], [hx0 + 42, headCY + 10], [hx0 + 30, headCY + 30], [hx0 - 24, headCY + 32]], '#4a3a28', { stroke: '#2e2114', lw: 3, smooth: true });
  // face (tapered, 3/4 to viewer-left as he turns to the crowd)
  const face = [[hx0 - 34, headCY - 6], [hx0 - 28, headCY - 34], [hx0 + 6, headCY - 42], [hx0 + 34, headCY - 26], [hx0 + 38, headCY + 8], [hx0 + 24, headCY + 34], [hx0 - 2, headCY + 42], [hx0 - 26, headCY + 30]];
  fillShape(c, face, P.skinLight, { stroke: SKIN_D, lw: 3, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  fillShape(c, [[hx0 + 18, headCY - 40], [hx0 + 38, headCY + 8], [hx0 + 24, headCY + 34], [hx0 + 12, headCY + 6]], 'rgba(184,106,66,0.45)', { stroke: null, smooth: true });
  c.restore();
  // the beard: big salt-and-brown mass flowing from the cheeks to the chest
  const beardLen = lerp(66, 82, b) + crouch * 6;
  fillShape(c, [
    [hx0 - 38, headCY + 14], [hx0 - 36, headCY + 40], [hx0 - 28, headCY + beardLen * 0.72], [hx0 - 14, headCY + beardLen],
    [hx0 + 2, headCY + beardLen * 1.04], [hx0 + 18, headCY + beardLen * 0.94], [hx0 + 30, headCY + beardLen * 0.62], [hx0 + 38, headCY + 34], [hx0 + 40, headCY + 12],
    [hx0 + 24, headCY + 27], [hx0 + 10, headCY + 33], [hx0 - 2, headCY + 29], [hx0 - 14, headCY + 33], [hx0 - 26, headCY + 26],
  ], '#b8a888', { stroke: '#6e5c3e', lw: 3, smooth: true });
  fillShape(c, [[hx0 - 24, headCY + 34], [hx0 - 12, headCY + beardLen * 0.78], [hx0 + 2, headCY + beardLen * 0.98], [hx0 + 14, headCY + 42], [hx0 - 2, headCY + 38]], '#8a7858', { stroke: null, smooth: true });
  for (let i = 0; i < 3; i++) {
    const bx = hx0 - 14 + i * 13;
    strokePts(c, [[bx, headCY + 36], [bx - 2 + Math.sin(t * 1.7 + i) * 2, headCY + beardLen * (0.62 + (i % 2) * 0.13)]], 'rgba(90,72,44,0.38)', 2.6);
  }
  // brows raised high in triumph / effort, eyes to the crowd
  const browY = headCY - 12 - armRaise * 5;
  strokePts(c, [[hx0 - 26, browY + 5], [hx0 - 12, browY - 4], [hx0 + 2, browY + 3]], '#4a3a28', 7);
  strokePts(c, [[hx0 + 10, browY + 3], [hx0 + 24, browY - 5], [hx0 + 34, browY + 4]], '#4a3a28', 7);
  drawEye(c, hx0 - 13, headCY - 2, 12, 5.5, -3, '#4a3520');
  drawEye(c, hx0 + 21, headCY - 3, 12, 5.5, -3, '#4a3520');
  strokePts(c, [[hx0 + 2, headCY + 2], [hx0 - 2, headCY + 16]], 'rgba(160,96,52,0.7)', 3, { smooth: false });
  // mouth hidden in the beard top; grimace early, shout-open late
  if (armRaise > 0.45) {
    fillShape(c, [[hx0 - 6, headCY + 25], [hx0 + 13, headCY + 25], [hx0 + 9, headCY + 35], [hx0 - 2, headCY + 35]], '#6e2a20', { lw: 2.5, smooth: true });
    fillShape(c, [[hx0 - 4, headCY + 26], [hx0 + 11, headCY + 26], [hx0 + 9, headCY + 30], [hx0 - 2, headCY + 30]], '#fff9ea', { stroke: null, smooth: true });
  } else strokePts(c, [[hx0 - 5, headCY + 28], [hx0 + 4, headCY + 31], [hx0 + 13, headCY + 27]], '#7d4a30', 4);
  // front hair locks sticking up wild + rim light
  fillShape(c, [[hx0 - 38, headCY - 8], [hx0 - 34, headCY - 38], [hx0 - 16, headCY - 50], [hx0 - 20, headCY - 34], [hx0 - 4, headCY - 52], [hx0 + 8, headCY - 36], [hx0 + 22, headCY - 50], [hx0 + 26, headCY - 30], [hx0 + 36, headCY - 38], [hx0 + 38, headCY - 8], [hx0 + 24, headCY - 22], [hx0 + 2, headCY - 28], [hx0 - 18, headCY - 20]], '#5a4630', { stroke: '#33261a', lw: 2.5, smooth: true });
  rimStroke(c, [[hx0 + 34, headCY - 26], [hx0 + 40, headCY + 2]], 3.5, 0.7);
  c.restore();
}

// ---------------- blurred foreground crowd ----------------
function drawForeground(c, t, cheer) {
  drawBlurredLayer(c, 7, (g) => {
    for (const f of fgCrowd) {
      const bob = Math.sin(t * 2.0 + f.ph) * (3 + 8 * cheer);
      const swayW = Math.sin(t * 1.5 + f.ph * 1.7) * 0.05 * (1 + cheer * 0.8);
      g.save(); g.translate(f.x, bob);
      // raised weapon arm (thick sleeve stroke to the hand)
      const handX = f.armSide * f.headR * 1.25, handY = f.headY - 168 - f.headR * 0.7 + bob * 0.4;
      if (f.weapon !== 'none') {
        strokePts(g, [[f.armSide * f.headR * 0.5, f.headY + f.headR * 1.6], [handX, handY]], f.tone, f.headR * 0.52, { smooth: false });
        g.save(); g.translate(handX, handY); g.rotate(f.wAng + swayW);
        const wl = f.wLen || 260;
        if (f.weapon === 'spear') {
          strokePts(g, [[0, 90], [0, -wl]], '#241a10', 12, { smooth: false });
          fillShape(g, [[0, -wl - 74], [12, -wl - 6], [0, -wl + 8], [-12, -wl - 6]], '#9a8c72', { stroke: '#241a10', lw: 3 });
          strokePts(g, [[-4, -wl - 58], [0, -wl + 4]], 'rgba(255,249,234,0.7)', 3.5, { smooth: false });
        } else if (f.weapon === 'sword') {
          strokePts(g, [[0, 26], [0, -12]], '#3a2a16', 11, { smooth: false });
          strokePts(g, [[-22, -14], [22, -14]], '#574c3e', 8, { smooth: false });
          fillShape(g, [[-10, -14], [-7, -wl + 26], [0, -wl], [7, -wl + 26], [10, -14]], '#a99a80', { stroke: '#241a10', lw: 3 });
          strokePts(g, [[-3, -20], [-2, -wl + 24]], 'rgba(255,249,234,0.75)', 3.5, { smooth: false });
        } else { // axe, kept smaller and duller
          strokePts(g, [[0, 64], [0, -wl * 0.72]], '#241a10', 11, { smooth: false });
          fillShape(g, [[0, -wl * 0.72], [42, -wl * 0.62], [47, -wl * 0.40], [0, -wl * 0.32]], '#a2937a', { stroke: '#241a10', lw: 3 });
        }
        g.restore();
        ell(g, handX, handY, 17, 15, f.tone, 1);
      }
      // shoulder mass down to the frame bottom
      fillShape(g, [[-f.headR * 1.9, 1180], [-f.headR * 1.55, f.headY + f.headR * 1.15], [-f.headR * 0.7, f.headY + f.headR * 0.55], [f.headR * 0.7, f.headY + f.headR * 0.55], [f.headR * 1.55, f.headY + f.headR * 1.15], [f.headR * 1.9, 1180]], f.tone, { stroke: null, smooth: true });
      // back of head: hair mass over skin nape
      ell(g, 0, f.headY, f.headR, f.headR * 1.08, f.tone, 1, 0, null);
      fillShape(g, [[-f.headR * 0.95, f.headY + f.headR * 0.55], [-f.headR * 0.8, f.headY - f.headR * 0.55], [0, f.headY - f.headR * 1.05], [f.headR * 0.8, f.headY - f.headR * 0.55], [f.headR * 0.95, f.headY + f.headR * 0.55], [f.headR * 0.4, f.headY + f.headR * 0.18], [0, f.headY + f.headR * 0.3], [-f.headR * 0.4, f.headY + f.headR * 0.18]], '#1c150d', { stroke: null, smooth: true });
      if (f.wrap) {
        // headwrap: curved band hugging the crown, with a side knot
        g.save(); g.rotate(-0.05);
        g.beginPath(); g.ellipse(0, f.headY, f.headR * 0.99, f.headR * 1.07, 0, Math.PI * 1.06, Math.PI * 1.94);
        g.strokeStyle = f.wrap; g.lineWidth = f.headR * 0.30; g.stroke();
        g.beginPath(); g.ellipse(0, f.headY, f.headR * 0.99, f.headR * 1.07, 0, Math.PI * 1.12, Math.PI * 1.88);
        g.strokeStyle = 'rgba(255,249,234,0.30)'; g.lineWidth = f.headR * 0.08; g.stroke();
        g.restore();
        ell(g, f.headR * 0.86, f.headY - f.headR * 0.52, f.headR * 0.19, f.headR * 0.15, f.wrap, 1, 0.5);
      }
      // ears + nape skin sliver peek through the blur
      ell(g, -f.headR * 0.92, f.headY + f.headR * 0.3, f.headR * 0.16, f.headR * 0.24, '#8a6a4a', 0.9);
      ell(g, f.headR * 0.92, f.headY + f.headR * 0.3, f.headR * 0.16, f.headR * 0.24, '#8a6a4a', 0.9);
      g.restore();
    }
    // very front corner heads, cropped by the frame
    for (const [fx, fy, fr] of [[-30, 1010, 120], [1960, 1030, 130], [880, 1120, 150]]) {
      ell(g, fx, fy, fr, fr * 1.1, '#241a10', 1, 0, null);
      fillShape(g, [[fx - fr, fy + fr * 0.4], [fx - fr * 0.6, fy - fr * 0.7], [fx, fy - fr], [fx + fr * 0.7, fy - fr * 0.6], [fx + fr, fy + fr * 0.4], [fx, fy + fr * 0.2]], '#171008', { stroke: null, smooth: true });
    }
  });
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  const push = easeInOutCubic(clamp(tt / 6, 0, 1)); // slow heroic push-in
  const unlock = ss(1.55, 2.2, t);
  const doorOpen = ss(2.2, 3.25, t);
  const burst = ss(2.25, 3.45, t);
  const cheer = ss(2.9, 4.4, t);
  ctx.fillStyle = '#17120d'; ctx.fillRect(0, 0, W, H);

  // background layer (gentlest parallax)
  ctx.save();
  ctx.translate(960, 520); ctx.scale(1.07 + 0.05 * push, 1.07 + 0.05 * push); ctx.translate(-960, -520);
  drawBackground(ctx, tt);
  ctx.restore();

  // midground layer: crowd, cart, heroes (main push-in, heroic low-angle framing)
  ctx.save();
  ctx.translate(960, 610); ctx.scale(1.30 + 0.17 * push, 1.30 + 0.17 * push); ctx.translate(-960, -610);
  for (const f of midCrowd) drawMidFigure(ctx, f, tt, cheer);
  drawCartBase(ctx, tt);
  drawSack(ctx, 690, 640, 0.85, -0.10, tt, 1.3);
  drawSack(ctx, 758, 646, 0.72, 0.14, tt, 3.9);
  drawCageBack(ctx);
  const lockInfo = drawCageFront(ctx, tt, doorOpen, unlock);
  if (burst <= 0.5) drawPrisoner(ctx, tt, burst); // still inside: bars over him
  drawLinh(ctx, tt, unlock, burst, cheer);
  if (burst > 0.5) drawPrisoner(ctx, tt, burst); // stepped out, in front of the cage
  ctx.restore();

  // haze veil between midground and the blurred foreground
  hazeBand(ctx, 960, 860, 2100, 170, 0.10 + 0.05 * push);

  // foreground blurred crowd (strongest parallax: we push past the weapons)
  ctx.save();
  ctx.translate(960, 780); ctx.scale(1 + 0.20 * push, 1 + 0.20 * push); ctx.translate(-960, -780);
  ctx.translate(0, 26 * push);
  drawForeground(ctx, tt, cheer);
  ctx.restore();

  // warm vignette
  const vg = ctx.createRadialGradient(960, 520, 640, 960, 540, 1380);
  vg.addColorStop(0, 'rgba(24,12,4,0)'); vg.addColorStop(1, 'rgba(24,12,4,0.30)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);

  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
