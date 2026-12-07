// bn-s02 "Màn Chống Muỗi Bà Kể" — Bình Ngô thủy mặc, 1920x824, 6.0s, 24fps.
// High-key pale silver-mist interior (warm-silver glow behind the pair); Grandmother + tiny Linh
// are pitch-black (#0B0C0D) sumi-e silhouettes with thin white rim-lights, no cartoon faces.
// Three translucent mosquito-net curtains (back of the bed, mid, near) part while the camera
// pushes through them (scale 1.00 -> 1.20, strongest on the near curtain). Upper mist carries
// translucent ghost-ink motifs: An Dương Vương's crossbow + drifting goose feathers, the ONLY
// teal (#10B090) being a soft glint along a few feather barbs. Monochrome otherwise.
// Deterministic: all randomness seeded at init (mulberry32); renderAt(t) is a pure function of t.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, MX = 260, MY = 140, CX = 980;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const INK = '#0B0C0D', TEAL = '#10B090';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
let prog = 0; // camera push progress, set per frame

// ---------- generic path helpers ----------
function traceSmooth(c, pts, close = true) {
  const n = pts.length;
  c.beginPath();
  for (let i = 0; i < n; i++) {
    const p = pts[i], q = pts[(i + 1) % n];
    if (i === 0) c.moveTo((p[0] + pts[n - 1][0]) / 2, (p[1] + pts[n - 1][1]) / 2);
    if (close || i < n - 2) c.quadraticCurveTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2);
  }
  if (!close) c.lineTo(pts[n - 1][0], pts[n - 1][1]); else c.closePath();
}
function tracePoly(c, pts, close = true) {
  c.beginPath();
  pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])));
  if (close) c.closePath();
}
function sil(c, pts, fill = INK) { tracePoly(c, pts); c.fillStyle = fill; c.fill(); }
function strokePath(c, pts, { color = '#101112', width = 6, alpha = 0.9, seed = 3, bristles = 9, taper = true } = {}) {
  c.save(); c.globalAlpha = alpha;
  drawDryBrush(c, pts, { width, color, alpha: 1, seed, bristles, taper });
  c.restore();
}
function rim(c, pts, width = 3, alpha = 0.8, seed = 5) {
  strokePath(c, pts, { color: '#ECECE4', width, alpha, seed, bristles: 7 });
}
function line(c, pts, color, width, alpha = 1) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke(); c.restore();
}
function ellipse(c, x, y, rx, ry, fill, alpha = 1, rot = 0) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill(); c.restore();
}

// ---------- sprites ----------
function makePuffSprite(w, h, inner, seed, dark = false) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); const rng = mulberry32(seed);
  for (let i = 0; i < 30; i++) {
    const x = w * (0.25 + rng() * 0.5), y = h * (0.32 + rng() * 0.36);
    const r = (0.16 + rng() * 0.26) * w;
    const gr = g.createRadialGradient(x, y, r * 0.06, x, y, r);
    gr.addColorStop(0, inner); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }
  for (let i = 0; i < 16; i++) {
    const y = h * (0.3 + rng() * 0.4), x0 = w * (0.18 + rng() * 0.3), len = w * (0.25 + rng() * 0.4);
    g.strokeStyle = dark ? 'rgba(10,11,12,0.10)' : 'rgba(248,248,244,0.12)';
    g.lineWidth = 2 + rng() * 5; g.beginPath(); g.moveTo(x0, y); g.lineTo(x0 + len, y + (rng() - 0.5) * 12); g.stroke();
  }
  g.save(); g.globalCompositeOperation = 'destination-in';
  g.translate(w / 2, h / 2); g.scale(1, h / w);
  const mask = g.createRadialGradient(0, 0, 0, 0, 0, w / 2);
  mask.addColorStop(0, 'rgba(0,0,0,1)'); mask.addColorStop(0.62, 'rgba(0,0,0,0.85)'); mask.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = mask; g.fillRect(-w / 2, -w / 2, w, w);
  g.restore();
  return c;
}
const mistLight = makePuffSprite(640, 220, 'rgba(246,247,244,0.20)', 31);
const mistDark = makePuffSprite(640, 220, 'rgba(20,21,23,0.16)', 37, true);
const smokeDark = makePuffSprite(300, 300, 'rgba(14,15,17,0.20)', 41, true);
const paperTex = createPaperTexture(W, H, 101);

// mosquito-net mesh tiles (fine grid + knot dots), one per curtain depth
function makeNetTile(size, alpha) {
  const c = document.createElement('canvas'); c.width = size; c.height = size;
  const g = c.getContext('2d');
  g.strokeStyle = `rgba(84,87,90,${alpha})`; g.lineWidth = 1;
  g.beginPath();
  g.moveTo(0, 0.5); g.lineTo(size, 0.5); g.moveTo(0.5, 0); g.lineTo(0.5, size);
  g.stroke();
  g.fillStyle = `rgba(84,87,90,${alpha * 1.5})`;
  g.fillRect(0, 0, 2, 2);
  return c;
}
const netFar = makeNetTile(12, 0.30), netMid = makeNetTile(16, 0.38), netNear = makeNetTile(22, 0.46);
const patFar = ctx.createPattern(netFar, 'repeat');
const patMid = ctx.createPattern(netMid, 'repeat');
const patNear = ctx.createPattern(netNear, 'repeat');

// ---------- precomputed deterministic detail ----------
const feathers = [];
{
  const rng = mulberry32(90210);
  // big soft white feathers, kept clear of both crossbow ghosts and Grandmother's head
  const zones = [[520, 745, 4], [1520, 1830, 4]];
  let fi = 0;
  for (const [zx0, zx1, zn] of zones) {
    for (let i = 0; i < zn; i++, fi++) {
      const len = 118 + rng() * 96;
      feathers.push({
        x: zx0 + rng() * (zx1 - zx0), y: 66 + rng() * 210,
        len, wid: len * (0.20 + rng() * 0.06),
        ang: -0.5 + rng() * 0.8, sp: 10 + rng() * 18,
        ph: rng() * 7, teal: fi % 4 === 1, dark: false, a: 0.92,
      });
    }
  }
  // a few small stray feathers low at the sides, clear of the figures' heads
  for (let i = 0; i < 4; i++) {
    const len = 78 + rng() * 52;
    feathers.push({
      x: (i % 2 ? 1460 : 180) + rng() * 260, y: 390 + rng() * 130,
      len, wid: len * 0.22,
      ang: -0.4 + rng() * 0.7, sp: 7 + rng() * 10,
      ph: rng() * 7, teal: i === 1, dark: i === 3, a: 0.85,
    });
  }
}
const mistsBack = [], mistsLow = [], motes = [];
{
  const rng = mulberry32(90211);
  for (let i = 0; i < 8; i++) mistsBack.push({ x: rng() * W, y: 120 + rng() * 260, w: 420 + rng() * 420, a: 0.30 + rng() * 0.30, sp: 4 + rng() * 7, ph: rng() * 7, dark: rng() > 0.6 });
  for (let i = 0; i < 7; i++) mistsLow.push({ x: rng() * W, y: 660 + rng() * 120, w: 380 + rng() * 380, a: 0.40 + rng() * 0.32, sp: 5 + rng() * 8, ph: rng() * 7 });
  for (let i = 0; i < 34; i++) motes.push({ x: 220 + rng() * 1520, y: 140 + rng() * 540, r: 0.8 + rng() * 1.9, ph: rng() * 7, sp: 0.4 + rng() * 1.1 });
}

// ---------- background layer (pale silver-mist room, high-key) ----------
function makeLayer(drawFn) {
  const c = document.createElement('canvas'); c.width = W + MX * 2; c.height = H + MY * 2;
  const g = c.getContext('2d'); g.translate(MX, MY); drawFn(g); return c;
}
const bgLayer = makeLayer((c) => {
  const g = c.createLinearGradient(0, -MY, 0, H);
  g.addColorStop(0, '#B9BDBC'); g.addColorStop(0.34, '#D2D3CF'); g.addColorStop(0.62, '#E6E7E4'); g.addColorStop(0.85, '#D8D9D5'); g.addColorStop(1, '#BFC3C1');
  c.fillStyle = g; c.fillRect(-MX, -MY, W + MX * 2, H + MY * 2);
  // dark ink-wash clouds banking softly in the top corners (tender, not stormy)
  drawInkWash(c, 300, 70, 560, 130, 'rgba(52,54,57,0.18)', 11, 9);
  drawInkWash(c, 1660, 60, 580, 130, 'rgba(52,54,57,0.17)', 12, 9);
  drawInkWash(c, 980, 40, 620, 90, 'rgba(64,66,69,0.08)', 13, 8);
  // faint bamboo-blind shadow bands on the back wall, left and right edges
  c.save();
  for (const [x0, x1] of [[40, 430], [1500, 1880]]) {
    for (let x = x0; x < x1; x += 46) {
      c.fillStyle = `rgba(70,73,76,${0.05 + ((x * 7) % 13) / 220})`;
      c.fillRect(x, 60, 20, 470);
    }
    for (let y = 96; y < 520; y += 64) { c.fillStyle = 'rgba(70,73,76,0.07)'; c.fillRect(x0, y, x1 - x0, 5); }
  }
  c.restore();
  // warm-silver glow behind where Grandmother and Linh sit
  const glow = c.createRadialGradient(985, 500, 60, 985, 500, 720);
  glow.addColorStop(0, 'rgba(250,247,238,0.50)'); glow.addColorStop(0.55, 'rgba(244,242,235,0.22)'); glow.addColorStop(1, 'rgba(244,242,235,0)');
  c.fillStyle = glow; c.fillRect(220, -40, 1540, 940);
  drawInkWash(c, 420, 620, 420, 90, 'rgba(238,239,235,0.22)', 14, 7);
  drawInkWash(c, 1560, 615, 420, 90, 'rgba(238,239,235,0.20)', 15, 7);
  // floor: pale-to-mid silver planks under the bed
  const fg = c.createLinearGradient(0, 590, 0, H + MY);
  fg.addColorStop(0, '#A9ADAB'); fg.addColorStop(0.5, '#8B8F91'); fg.addColorStop(1, '#626567');
  c.fillStyle = fg; c.fillRect(-MX, 590, W + MX * 2, H + MY - 590);
  c.save(); c.beginPath(); c.rect(-MX, 590, W + MX * 2, H + MY - 590); c.clip();
  for (let x = -300; x <= W + 300; x += 215) line(c, [[985 + (x - 985) * 0.22, 592], [x, H + 60]], 'rgba(24,25,27,0.30)', 2.5);
  for (const y of [636, 692, 756]) { line(c, [[-MX, y], [W + MX, y + 5]], 'rgba(24,25,27,0.26)', 2.5); }
  c.restore();
  // faint ink specks in the pale air
  const rng = mulberry32(17);
  for (let i = 0; i < 70; i++) {
    c.fillStyle = `rgba(34,35,37,${0.08 + rng() * 0.22})`;
    c.beginPath(); c.arc(rng() * W, rng() * H * 0.72, 0.6 + rng() * 1.2, 0, Math.PI * 2); c.fill();
  }
});

// ---------- camera ----------
function cam(factor, fx = CX, fy = 420) {
  const s = 1 + 0.20 * prog * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s); ctx.translate(-fx, -fy);
}
function drawBgLayer(factor) {
  const s = 1 + 0.20 * prog * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-960, -412); ctx.translate(-MX, -MY);
  ctx.drawImage(bgLayer, 0, 0);
  ctx.restore();
}

// ---------- mosquito-net curtains ----------
function panelPath(c, side, halfW, rodY, hemY, t, phase) {
  const innerX = CX + side * halfW;
  const outerX = side < 0 ? -380 : W + 380;
  const edgePts = [];
  for (let k = 0; k <= 4; k++) {
    const y = rodY - 34 + (hemY - rodY + 34) * (k / 4);
    edgePts.push([innerX + Math.sin(t * 0.9 + phase + k * 1.3) * 5 * (k / 4), y]);
  }
  c.beginPath();
  c.moveTo(outerX, rodY - 34);
  c.lineTo(edgePts[0][0], edgePts[0][1]);
  for (const p of edgePts.slice(1)) c.lineTo(p[0], p[1]);
  const steps = 14;
  for (let i = 1; i <= steps; i++) {
    const x = edgePts[4][0] + (outerX - edgePts[4][0]) * (i / steps);
    const y = edgePts[4][1] + Math.sin(x * 0.018 + t * 1.25 + phase) * 9 + Math.sin(x * 0.05 - t * 0.8 + phase) * 3;
    c.lineTo(x, y);
  }
  c.lineTo(outerX, rodY - 34);
  c.closePath();
  return edgePts;
}
function drawCurtain(c, t, { halfW, rodY, hemY, alpha, pattern, foldA, phase, rodW, ties }) {
  for (const side of [-1, 1]) {
    const edgePts = panelPath(c, side, halfW, rodY, hemY, t, phase + (side > 0 ? 2.1 : 0));
    c.save();
    const g = c.createLinearGradient(0, rodY, 0, hemY);
    g.addColorStop(0, `rgba(245,246,243,${0.42 * alpha})`);
    g.addColorStop(0.7, `rgba(222,224,222,${0.30 * alpha})`);
    g.addColorStop(1, `rgba(205,208,207,${0.24 * alpha})`);
    c.fillStyle = g; c.fill();
    c.clip();
    // net mesh
    c.save(); c.globalAlpha = alpha;
    c.fillStyle = pattern;
    c.fillRect(Math.min(CX - halfW, side < 0 ? -380 : CX + halfW) - 40, rodY - 40, W + 460, hemY - rodY + 90);
    c.restore();
    // vertical fold bands: pale crests + silver troughs, swaying with the sheer
    for (let i = 0; i < 7; i++) {
      const fx0 = CX + side * (halfW + 70 + i * 150 + ((i * 53 + phase * 40) % 46));
      const sway = Math.sin(t * 1.1 + phase + i * 1.7) * 13;
      c.save(); c.globalAlpha = foldA * alpha; c.lineCap = 'round';
      c.strokeStyle = 'rgba(252,252,249,0.9)'; c.lineWidth = 32;
      c.beginPath(); c.moveTo(fx0, rodY - 30);
      c.quadraticCurveTo(fx0 + sway * 0.4, (rodY + hemY) / 2, fx0 + sway, hemY + 16); c.stroke();
      c.strokeStyle = 'rgba(104,108,112,0.55)'; c.lineWidth = 20;
      c.beginPath(); c.moveTo(fx0 + side * 34, rodY - 30);
      c.quadraticCurveTo(fx0 + side * 34 + sway * 0.4, (rodY + hemY) / 2, fx0 + side * 34 + sway, hemY + 16); c.stroke();
      c.restore();
    }
    // soft shadow gathering at the parting edge
    const innerX = CX + side * halfW;
    const eg = c.createLinearGradient(side < 0 ? innerX : innerX - 110, 0, side < 0 ? innerX + 110 : innerX, 0);
    eg.addColorStop(side < 0 ? 1 : 0, `rgba(120,124,128,${0.30 * alpha})`);
    eg.addColorStop(side < 0 ? 0 : 1, 'rgba(120,124,128,0)');
    c.fillStyle = eg; c.fillRect(Math.min(innerX, innerX + side * 110) - 4, rodY - 34, 118, hemY - rodY + 50);
    // hem band
    c.fillStyle = `rgba(178,182,184,${0.20 * alpha})`;
    c.fillRect(-380, hemY - 34, W + 760, 52);
    c.restore();
    // parting-edge trim: silver line + white catch-light so the opening reads
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    c.globalAlpha = 0.75 * alpha; c.strokeStyle = 'rgba(104,108,112,1)'; c.lineWidth = 3.5;
    c.beginPath(); edgePts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke();
    c.globalAlpha = 0.65 * alpha; c.strokeStyle = 'rgba(255,255,252,1)'; c.lineWidth = 1.6;
    c.beginPath(); edgePts.forEach((p, i) => (i ? c.lineTo(p[0] - side * 3, p[1]) : c.moveTo(p[0] - side * 3, p[1]))); c.stroke();
    c.restore();
    if (ties) {
      const tieX = CX + side * halfW, tieY = rodY + 4;
      line(c, [[tieX, tieY], [tieX + side * 7, tieY + 30], [tieX + side * 2, tieY + 46]], 'rgba(96,100,104,0.8)', 3);
      sil(c, [[tieX + side * 2, tieY + 46], [tieX - side * 9, tieY + 62], [tieX + side * 7, tieY + 66]], 'rgba(96,100,104,0.75)');
    }
  }
  // bamboo rod the net hangs from (+ gathered top loops)
  line(c, [[-80, rodY], [W + 80, rodY]], '#333538', rodW, 0.9);
  line(c, [[-80, rodY - rodW * 0.32], [W + 80, rodY - rodW * 0.32]], 'rgba(240,240,236,0.5)', Math.max(1.2, rodW * 0.22));
  ellipse(c, -66, rodY, rodW * 0.62, rodW * 0.62, '#26282B', 0.95);
  ellipse(c, W + 66, rodY, rodW * 0.62, rodW * 0.62, '#26282B', 0.95);
}

// ---------- ghost crossbow (An Dương Vương) + feather shape ----------
function drawFeatherShape(c, len, wid, { teal = false, dark = false } = {}) {
  // local frame: quill at origin, feather extends along +x
  c.beginPath();
  c.moveTo(0, 0);
  c.quadraticCurveTo(len * 0.34, -wid, len, 0);
  c.quadraticCurveTo(len * 0.34, wid, 0, 0);
  c.closePath();
  c.fillStyle = dark ? 'rgba(40,42,45,0.42)' : 'rgba(250,251,248,0.97)';
  c.fill();
  if (!dark) { c.strokeStyle = 'rgba(48,51,54,0.48)'; c.lineWidth = 1.8; c.stroke(); }
  // barbs, kept strictly inside the vane
  c.save(); c.lineCap = 'round';
  for (let i = 1; i <= 7; i++) {
    const u = i / 8, x0 = len * u;
    const half = wid * Math.pow(Math.sin(Math.PI * u), 0.8) * 0.60;
    c.strokeStyle = dark ? 'rgba(210,212,210,0.35)' : 'rgba(90,93,97,0.40)';
    c.lineWidth = 1.5;
    c.beginPath();
    c.moveTo(x0, 0); c.lineTo(x0 + len * 0.13, -half);
    c.moveTo(x0, 0); c.lineTo(x0 + len * 0.13, half);
    c.stroke();
  }
  // the single soft teal glint: a broad washed band along the upper barbs + core line
  if (teal) {
    const pts = [[len * 0.14, -wid * 0.14], [len * 0.38, -wid * 0.66], [len * 0.64, -wid * 0.44], [len * 0.84, -wid * 0.12]];
    c.strokeStyle = TEAL; c.globalAlpha = 0.30; c.lineWidth = 13;
    c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke();
    c.globalAlpha = 0.80; c.lineWidth = 4.5;
    c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke();
    c.globalAlpha = 1;
  }
  // rachis + quill stem
  c.strokeStyle = dark ? 'rgba(225,227,224,0.55)' : 'rgba(28,29,31,0.9)';
  c.lineWidth = 3.2;
  c.beginPath(); c.moveTo(-len * 0.06, wid * 0.10); c.lineTo(len * 0.92, 0); c.stroke();
  c.restore();
}
function drawDriftingFeather(c, f, t) {
  const x = f.x + t * f.sp + Math.sin(t * 0.85 + f.ph) * 20;
  const y = f.y + Math.sin(t * 0.65 + f.ph * 1.7) * 15;
  const rot = f.ang + Math.sin(t * 1.05 + f.ph) * 0.20;
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = f.a;
  drawFeatherShape(c, f.len, f.wid, { teal: f.teal, dark: f.dark });
  c.restore();
}
function drawCrossbow(c, x, y, scale, rot, alpha, t) {
  // solid ghost-ink shapes (not dry-brush lines) so the crossbow icon reads at thumbnail size
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(scale, scale); c.globalAlpha = alpha;
  const INKGHOST = 'rgba(34,36,39,0.52)', INKDARK = 'rgba(30,32,34,0.78)';
  // bow limbs: one filled crescent band, pale moon-edge on its outer curve
  traceSmooth(c, [[242, -162], [268, -90], [284, -24], [284, 24], [268, 90], [242, 162], [256, 86], [262, 20], [262, -20], [256, -86]]);
  c.fillStyle = INKGHOST; c.fill();
  c.strokeStyle = 'rgba(244,245,241,0.55)'; c.lineWidth = 4;
  c.beginPath(); c.moveTo(246, -158);
  c.quadraticCurveTo(282, -60, 286, 0); c.quadraticCurveTo(282, 60, 246, 158); c.stroke();
  // stock + butt grip: a solid tapered body, wider than a line
  tracePoly(c, [[-206, 34], [-178, -14], [198, -24], [212, 14], [-18, 34]]);
  c.fillStyle = INKGHOST; c.fill();
  tracePoly(c, [[-210, 36], [-152, 38], [-142, 62], [-192, 60]]);
  c.fillStyle = INKDARK; c.fill();
  // binding bands across the stock
  for (const bx of [-92, 8, 112]) line(c, [[bx, -13 - bx * 0.02], [bx - 5, 27]], 'rgba(20,21,23,0.85)', 10, 0.75);
  // trigger lever under the stock
  sil(c, [[26, 18], [56, 20], [70, 58], [52, 62], [38, 36]], INKDARK);
  // string at a shallow draw to the nock (a thin V, not a big triangle)
  line(c, [[244, -156], [206, -11], [244, 156]], INKDARK, 4);
  line(c, [[247, -152], [209, -12]], 'rgba(245,245,241,0.55)', 1.6);
  // bolt on the stock: shaft, bodkin tip, simple pale fletching fins at the nock
  line(c, [[-64, -13], [314, -13]], INKDARK, 10);
  line(c, [[-64, -16], [314, -16]], 'rgba(240,241,237,0.6)', 2.2);
  sil(c, [[314, -13], [366, -13], [332, -27], [332, 1]], INKDARK);
  sil(c, [[-64, -13], [-118, -40], [-102, -9]], 'rgba(242,243,240,0.92)');
  sil(c, [[-64, -13], [-118, 15], [-102, -17]], 'rgba(236,237,234,0.92)');
  c.strokeStyle = 'rgba(34,36,39,0.55)'; c.lineWidth = 2;
  c.beginPath(); c.moveTo(-64, -13); c.lineTo(-118, -40); c.moveTo(-64, -13); c.lineTo(-118, 15); c.stroke();
  ellipse(c, -64, -13, 8, 7, INKDARK, 1);
  // stock top highlight so the ghost separates from the pale mist
  line(c, [[-164, -9], [184, -20]], 'rgba(247,247,243,0.7)', 3.5);
  c.restore();
}

// ---------- bed, mat and posts (drawn in the figures' parallax plane) ----------
function drawBed(c) {
  // bed side face: dark planks
  sil(c, [[532, 720], [1438, 720], [1458, 782], [512, 782]], '#26282B');
  for (const y of [738, 758]) line(c, [[522, y], [1448, y + 2]], 'rgba(210,212,208,0.20)', 3);
  for (let x = 620; x < 1420; x += 128) line(c, [[x, 722], [x - 4, 780]], 'rgba(12,13,14,0.55)', 3);
  line(c, [[512, 782], [1458, 782]], 'rgba(238,239,235,0.28)', 3);
  // woven mat top the pair sit on
  sil(c, [[560, 676], [1410, 676], [1438, 720], [532, 720]], '#92969A');
  c.save();
  tracePoly(c, [[560, 676], [1410, 676], [1438, 720], [532, 720]]); c.clip();
  for (let y = 684; y < 720; y += 9) line(c, [[540, y], [1440, y]], 'rgba(24,25,27,0.28)', 1.6);
  for (let x = 560; x < 1430; x += 34) line(c, [[x, 676], [x - 8, 722]], 'rgba(24,25,27,0.20)', 1.4);
  for (const y of [682, 714]) line(c, [[540, y], [1440, y]], 'rgba(24,25,27,0.5)', 3);
  c.restore();
}

// ---------- Grandmother (seated, bowed toward Linh) ----------
function drawGrandma(c, t) {
  const bob = Math.sin(t * 0.9) * 2;
  c.save(); c.translate(0, bob * 0.45);
  // seated dress mass, torn hem teeth along the seat
  sil(c, [[896, 476], [838, 492], [790, 528], [744, 590], [710, 664], [694, 720], [742, 732], [792, 718], [844, 733], [898, 720], [950, 733], [1002, 720], [1050, 732], [1094, 720], [1086, 676], [1064, 618], [1030, 552], [990, 502], [948, 478]]);
  strokePath(c, [[840, 506], [792, 584], [762, 700]], { color: '#27292C', width: 9, alpha: 0.85, seed: 201, bristles: 7 });
  strokePath(c, [[930, 520], [922, 622], [928, 714]], { color: '#232528', width: 8, alpha: 0.8, seed: 202, bristles: 7 });
  strokePath(c, [[1012, 548], [1026, 636], [1018, 714]], { color: '#2B2D30', width: 8, alpha: 0.7, seed: 203, bristles: 7 });
  // shawl over the shoulders
  sil(c, [[896, 476], [832, 496], [782, 548], [800, 572], [858, 530], [924, 500]], '#17181A');
  rim(c, [[832, 498], [784, 550], [800, 570]], 2.8, 0.65, 204);
  // moon-mist rim down the bowed back
  rim(c, [[840, 494], [792, 530], [746, 592], [712, 664], [700, 714]], 3.6, 0.85, 205);
  rim(c, [[1064, 620], [1086, 678], [1092, 716]], 2.4, 0.45, 206); // front hem catch-light
  // lap arm folded across the skirt, hand holding a white goose feather
  sil(c, [[852, 614], [962, 640], [976, 666], [866, 654], [842, 636]]);
  sil(c, [[962, 642], [986, 640], [992, 660], [972, 670], [958, 658]]);
  c.save(); c.translate(972, 652); c.rotate(-2.02);
  drawFeatherShape(c, 152, 35, {});
  c.restore();
  // reaching arm toward Linh: wide sleeve, tattered cuff, relaxed fingers (pale gaps between)
  sil(c, [[956, 508], [1020, 556], [1052, 606], [1086, 618], [1080, 646], [1022, 640], [984, 588], [952, 552]]);
  sil(c, [[1084, 620], [1098, 612], [1102, 628]]);
  sil(c, [[1076, 640], [1090, 638], [1088, 652]]);
  sil(c, [[1082, 616], [1106, 612], [1112, 630], [1101, 650], [1084, 646]]);
  sil(c, [[1100, 626], [1110, 644], [1102, 658], [1096, 640]]);
  c.save(); c.translate(0, bob * 0.3);
  rim(c, [[966, 522], [1024, 566], [1058, 606]], 3, 0.75, 211);
  rim(c, [[1090, 618], [1106, 630]], 2.2, 0.7, 212);
  c.restore();
  c.restore();
  // head: bowed profile facing right-down toward Linh, bun + hairpin, rim-lit profile
  const nod = 0.055 + Math.sin(t * 0.55) * 0.018;
  c.save(); c.translate(892, 488); c.rotate(nod); c.translate(-892, -488 + bob * 0.5);
  sil(c, [[824, 326], [854, 306], [878, 330], [868, 360], [836, 362], [820, 344]]); // bun merged into the crown's back
  sil(c, [[866, 332], [900, 314], [932, 326], [952, 354], [947, 376], [966, 398], [970, 411], [950, 421], [957, 435], [947, 454], [922, 466], [906, 484], [884, 492], [860, 476], [850, 436], [850, 388], [856, 350]]);
  sil(c, [[852, 394], [856, 340], [884, 314], [922, 316], [940, 344], [936, 374], [918, 360], [900, 344], [878, 348], [864, 374], [862, 404]]);
  for (let i = 0; i < 3; i++) {
    strokePath(c, [[862 + i * 5, 398 + i * 14], [856 + i * 5, 442 + i * 10], [862 + i * 4, 476 + i * 8]],
      { color: '#1E2022', width: 3.2, alpha: 0.6, seed: 221 + i, bristles: 5 });
  }
  rim(c, [[934, 330], [951, 356], [946, 377], [964, 399], [950, 420], [955, 435], [945, 452]], 3, 0.9, 231);
  rim(c, [[856, 336], [882, 316], [910, 314]], 3, 0.7, 232);
  rim(c, [[832, 322], [852, 312], [866, 330]], 2.6, 0.65, 233);
  c.restore();
}

// ---------- Linh, 5 years old (tiny, seated, looking up at Grandmother) ----------
function drawLinh(c, t) {
  c.save(); c.translate(1176, 726); c.rotate(Math.sin(t * 0.8) * 0.012); c.translate(-1176, -726);
  // small seated dress
  sil(c, [[1162, 586], [1138, 606], [1124, 650], [1118, 718], [1146, 731], [1190, 723], [1226, 731], [1240, 714], [1228, 642], [1208, 602], [1188, 586]]);
  strokePath(c, [[1156, 622], [1150, 690]], { color: '#27292C', width: 6, alpha: 0.85, seed: 301, bristles: 6 });
  strokePath(c, [[1202, 628], [1210, 694]], { color: '#232528', width: 6, alpha: 0.75, seed: 302, bristles: 6 });
  rim(c, [[1206, 604], [1226, 646], [1236, 710]], 3, 0.8, 303);
  // tucked shoe tips peeking at the hem
  sil(c, [[1126, 720], [1152, 716], [1156, 730], [1130, 734]]);
  sil(c, [[1204, 722], [1230, 718], [1234, 731], [1208, 735]]);
  // arm reaching left toward Grandmother's hand — small sleeve, fingertips short of hers
  sil(c, [[1148, 610], [1108, 594], [1082, 582], [1070, 598], [1084, 620], [1120, 634], [1146, 632]]);
  sil(c, [[1072, 584], [1058, 580], [1054, 592], [1066, 600]]);
  sil(c, [[1066, 582], [1052, 592], [1060, 604], [1072, 596]]);
  rim(c, [[1144, 614], [1110, 598], [1086, 588]], 2.4, 0.75, 311);
  // folded near arm in the lap
  sil(c, [[1160, 640], [1196, 652], [1198, 672], [1168, 666], [1156, 654]]);
  c.restore();
  // head: bob silhouette in profile facing left-up, rim-lit forehead/nose/chin
  const tilt = -0.09 + Math.sin(t * 0.7) * 0.022;
  c.save(); c.translate(1172, 590); c.rotate(tilt); c.translate(-1172, -590);
  sil(c, [[1146, 486], [1172, 469], [1202, 478], [1218, 506], [1216, 548], [1204, 578], [1182, 592], [1164, 592], [1150, 576], [1136, 568], [1128, 554], [1112, 540], [1109, 528], [1124, 519], [1132, 504], [1134, 490]]);
  // bob hem strands at the back
  for (let i = 0; i < 4; i++) {
    const sx = 1202 - i * 4;
    sil(c, [[sx, 536 + i * 9], [sx + 13, 542 + i * 9], [sx + 3, 576 + i * 7], [sx - 6, 560 + i * 9]]);
  }
  rim(c, [[1147, 488], [1134, 504], [1125, 519], [1111, 529], [1125, 541], [1129, 554], [1138, 567]], 2.8, 0.9, 321);
  rim(c, [[1160, 478], [1186, 472], [1206, 488]], 2.6, 0.75, 322);
  c.restore();
}

// ---------- net layer definitions (back of bed / mid / near) ----------
const NET_BACK = { rodY: 52, hemY: 796, alpha: 0.75, pattern: patFar, foldA: 0.24, phase: 0.4, rodW: 5, ties: true, hw0: 430, hw1: 520 };
const NET_MID = { rodY: 28, hemY: 838, alpha: 0.95, pattern: patMid, foldA: 0.32, phase: 2.4, rodW: 7, ties: true, hw0: 320, hw1: 575 };
const NET_NEAR = { rodY: 10, hemY: 876, alpha: 1.0, pattern: patNear, foldA: 0.38, phase: 4.1, rodW: 9, ties: false, hw0: 272, hw1: 665 };
function drawNet(c, t, L) {
  const part = easeInOutCubic(ss(0.25, 4.7, t));
  const halfW = lerp(L.hw0, L.hw1, part);
  drawCurtain(c, t, { ...L, halfW });
}

// ---------- frame ----------
const CAPTION = 'M\u00E0n Ch\u1ED1ng Mu\u1ED7i \u2014 B\u00E0 K\u1EC3'; // NFC precomposed
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  prog = easeInOutCubic(tt / 6);
  const bleed = clamp(1 - tt / 0.35, 0, 1);

  ctx.fillStyle = '#CDCFCE'; ctx.fillRect(0, 0, W, H);
  drawBgLayer(0.30);

  // back net of the bed, sheer behind the pair
  cam(0.55, CX, 420);
  drawNet(ctx, tt, NET_BACK);
  ctx.restore();

  // upper mist: ghost crossbows + drifting goose feathers
  cam(0.62, 1180, 240);
  const cbPulse = 0.80 + 0.20 * Math.sin(tt * 0.8);
  drawCrossbow(ctx, 1290 + Math.sin(tt * 0.4) * 14, 188 + Math.sin(tt * 0.55) * 8, 1.02, -0.52 + Math.sin(tt * 0.4) * 0.02, 0.85 * cbPulse, tt);
  drawCrossbow(ctx, 330 - Math.sin(tt * 0.33) * 12, 138 + Math.cos(tt * 0.5) * 7, 0.52, 0.48, 0.50 * cbPulse, tt);
  for (const m of mistsBack) {
    const x = m.x + Math.sin(tt * 0.16 * m.sp + m.ph) * 60;
    ctx.save(); ctx.globalAlpha = m.a * 0.55;
    ctx.drawImage(m.dark ? mistDark : mistLight, x - m.w / 2, m.y - 55, m.w, m.w * 0.34);
    ctx.restore();
  }
  for (const f of feathers) drawDriftingFeather(ctx, f, tt);
  ctx.restore();

  // warm mist glow cradling the pair, then bed + figures (tearoom plane)
  cam(0.80, 1000, 500);
  ctx.save(); ctx.globalAlpha = 0.7;
  ctx.drawImage(mistLight, 380, 280, 1240, 460);
  ctx.restore();
  ellipse(ctx, 898, 736, 215, 17, 'rgba(8,9,10,0.45)', 1);
  ellipse(ctx, 1178, 734, 98, 12, 'rgba(8,9,10,0.45)', 1);
  drawBed(ctx);
  drawGrandma(ctx, tt);
  drawLinh(ctx, tt);
  // low mist licking the mat front
  for (const m of mistsLow) {
    const x = m.x + Math.sin(tt * 0.18 * m.sp + m.ph) * 70;
    ctx.save(); ctx.globalAlpha = m.a * 0.5 * (0.8 + 0.2 * Math.sin(tt * 0.6 + m.ph));
    ctx.drawImage(mistLight, x - m.w / 2, m.y - 46, m.w, m.w * 0.3);
    ctx.restore();
  }
  ctx.restore();

  // mid + near nets part in front of us as we fly through
  cam(0.92, CX, 420);
  drawNet(ctx, tt, NET_MID);
  ctx.restore();

  cam(1.00, CX, 420);
  drawNet(ctx, tt, NET_NEAR);
  // foreground mist wisps bottom corners, sweeping past
  ctx.save(); ctx.globalAlpha = 0.5;
  ctx.drawImage(mistLight, -260 + Math.sin(tt * 0.5) * 30, 640, 760, 240);
  ctx.drawImage(mistLight, 1420 - Math.sin(tt * 0.45) * 30, 650, 760, 240);
  ctx.restore();
  ctx.restore();

  // floating ink motes in the light
  ctx.save();
  for (const m of motes) {
    const x = m.x + Math.sin(tt * m.sp + m.ph) * 24;
    const y = m.y + Math.sin(tt * m.sp * 0.7 + m.ph * 2) * 16;
    ctx.globalAlpha = 0.30 + 0.30 * (0.5 + 0.5 * Math.sin(tt * 2 + m.ph));
    ctx.fillStyle = '#333538';
    ctx.beginPath(); ctx.arc(x, y, m.r, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();

  // tender opening: emerge from pale mist (never black)
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(216,218,215,${bleed * 0.26})`; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.globalAlpha = bleed * 0.25;
    ctx.drawImage(mistLight, 260, 200, 1400, 440);
    ctx.restore();
  }

  drawInkVignette(ctx, W, H, 0.26);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.12;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();

  // quiet caption, dark ink on the pale floor mist (NFC string above)
  const capA = ss(3.6, 5.1, tt);
  if (capA > 0.01) {
    ctx.save(); ctx.globalAlpha = capA * 0.85;
    ctx.font = 'italic 700 37px "Georgia", "Times New Roman", serif';
    ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    ctx.shadowColor = 'rgba(250,250,246,0.5)'; ctx.shadowBlur = 8;
    ctx.fillStyle = '#26282B';
    ctx.fillText(CAPTION, 1720, 788);
    ctx.restore();
  }
};

window.renderAt(0);
window.SHOT_READY = true;
