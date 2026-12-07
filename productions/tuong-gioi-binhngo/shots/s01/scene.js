// bn-s01 "Đêm Trăng Truy Vấn Sử Tướng" — Bình Ngô thủy mặc pilot, 1920x824, 5.0s, 24fps. v3 HIGH-KEY fix.
// Value key: pale silver-mist sky (#B8BCBE->#E4E5E2), dark storm clouds up top, bright mist behind the
// figures; heroes are pitch-black (#0B0C0D) sumi-e silhouettes with thin white rim-light, no cartoon faces.
// Crimson only as wet ink-wash splatter + ragged dry-brush slashes + the Đạo Sĩ's eye glint + seal.
// Deterministic: all randomness seeded at init (mulberry32); renderAt(t) is a pure function of t.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush, drawSplatter,
  drawCalligraphyCard, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, MX = 240, MY = 130;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const CRIMSON = '#8B1212', CRIMSON_B = '#C21E1E', CRIMSON_D = '#4A0808';
const INK = '#0B0C0D';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const gauss = (x, c, w) => Math.exp(-Math.pow((x - c) / w, 2));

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
function bbox(pts) {
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const p of pts) { x0 = Math.min(x0, p[0]); y0 = Math.min(y0, p[1]); x1 = Math.max(x1, p[0]); y1 = Math.max(y1, p[1]); }
  return [x0, y0, x1, y1];
}
// Filled painterly shape: base fill + clipped translucent wash blobs + optional dry-brush work inside.
function painted(c, pts, fill, { seed = 7, washes = [], smooth = true, outline = null, strokes = [], lw = 2 } = {}) {
  const trace = (cc) => (smooth ? traceSmooth(cc, pts) : tracePoly(cc, pts));
  c.save();
  trace(c); c.fillStyle = fill; c.fill();
  if (washes.length) {
    const [x0, y0, x1, y1] = bbox(pts);
    const rng = mulberry32(seed);
    trace(c); c.clip();
    for (let i = 0; i < 10; i++) {
      const col = washes[i % washes.length];
      const gx = x0 + rng() * (x1 - x0), gy = y0 + rng() * (y1 - y0);
      const gr = Math.max(x1 - x0, y1 - y0) * (0.2 + rng() * 0.38);
      const g = c.createRadialGradient(gx, gy, gr * 0.08, gx, gy, gr);
      g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = g; c.fillRect(x0 - 20, y0 - 20, (x1 - x0) + 40, (y1 - y0) + 40);
    }
    for (const s of strokes) drawDryBrush(c, s.pts, { width: s.w || 9, color: s.color, alpha: s.a || 0.5, seed: s.seed || seed, bristles: 7 });
  }
  c.restore();
  if (outline) { trace(c); c.strokeStyle = outline; c.lineWidth = lw; c.stroke(); }
}
function sil(c, pts, fill = INK) { tracePoly(c, pts); c.fillStyle = fill; c.fill(); }
function strokePath(c, pts, { color = '#101112', width = 6, alpha = 0.9, seed = 3, bristles = 9, taper = true } = {}) {
  c.save(); c.globalAlpha = alpha;
  drawDryBrush(c, pts, { width, color, alpha: 1, seed, bristles, taper });
  c.restore();
}
function rim(c, pts, width = 3.5, alpha = 0.75, seed = 5) {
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

// ---------- sprites (edge-masked puffs; drawn many times cheaply) ----------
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
const mistLight = makePuffSprite(640, 220, 'rgba(244,245,242,0.20)', 31);
const mistDark = makePuffSprite(640, 220, 'rgba(16,17,19,0.20)', 37, true);
const smokeDark = makePuffSprite(300, 300, 'rgba(12,13,14,0.22)', 41, true);
const crimsonWash = makePuffSprite(420, 420, 'rgba(139,18,18,0.30)', 43, true);
const paperTex = createPaperTexture(W, H, 101);

// ---------- precomputed deterministic detail ----------
const rngInit = mulberry32(20261207);
const HEAD = [1180, 398]; // young man's bowed head centre
// ragged dry-brush crimson/black slashes erupting behind the bowed head
const slashes = [];
{
  const rng = mulberry32(777);
  const dirs = [-2.5, -2.0, -1.55, -1.05, -0.55, -0.05, 0.5, 0.95, -2.9];
  const cols = [CRIMSON, CRIMSON_D, CRIMSON_B, '#101112', CRIMSON, CRIMSON_D, CRIMSON_B, '#101112', CRIMSON];
  dirs.forEach((base, di) => {
    let a = base;
    let x = HEAD[0] + Math.cos(a) * 58, y = HEAD[1] + Math.sin(a) * 58;
    const pts = [[x, y]];
    const steps = 3 + Math.floor(rng() * 2);
    for (let s = 0; s < steps; s++) {
      a += (rng() - 0.5) * 0.85;
      const len = 30 + rng() * 34;
      x += Math.cos(a) * len; y += Math.sin(a) * len * 0.9;
      pts.push([x, y]);
    }
    slashes.push({ pts, w: 7 + rng() * 8, color: cols[di % cols.length], reveal: rng() * 0.35, seed: 700 + di * 7 });
  });
}
const mistsMid = [], mistsLow = [], motes = [];
{
  const rng = mulberry32(779);
  for (let i = 0; i < 9; i++) mistsMid.push({ x: rng() * W, y: 390 + rng() * 230, w: 440 + rng() * 420, a: 0.4 + rng() * 0.3, sp: 6 + rng() * 10, ph: rng() * 7, dark: rng() > 0.62 });
  for (let i = 0; i < 7; i++) mistsLow.push({ x: rng() * W, y: 650 + rng() * 130, w: 400 + rng() * 360, a: 0.45 + rng() * 0.3, sp: 8 + rng() * 12, ph: rng() * 7, dark: false });
  for (let i = 0; i < 40; i++) motes.push({ x: 500 + rng() * 950, y: 180 + rng() * 520, r: 0.8 + rng() * 2.0, ph: rng() * 7, sp: 0.5 + rng() * 1.2, crim: rng() > 0.84 });
}
const flyStrands = [];
{
  const rng = mulberry32(780);
  for (let i = 0; i < 7; i++) flyStrands.push({ x0: 1140 + rng() * 110, y0: 322 + rng() * 24, dx: -(45 + rng() * 80), dy: -(30 + rng() * 62), ph: rng() * 7 });
}

// ---------- static layers ----------
function makeLayer(drawFn) {
  const c = document.createElement('canvas'); c.width = W + MX * 2; c.height = H + MY * 2;
  const g = c.getContext('2d'); g.translate(MX, MY); drawFn(g); return c;
}
function stoneHatch(c, x0, y0, x1, y1, seed, n, lightA = 0.10, darkA = 0.16) {
  const rng = mulberry32(seed);
  c.save();
  for (let i = 0; i < n; i++) {
    const x = x0 + rng() * (x1 - x0), y = y0 + rng() * (y1 - y0), len = 8 + rng() * 30;
    const isL = rng() > 0.5;
    c.strokeStyle = isL ? `rgba(238,239,235,${lightA * rng()})` : `rgba(8,9,10,${darkA * rng()})`;
    c.lineWidth = 1 + rng() * 2.2;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + len * (rng() - 0.3), y + (rng() - 0.5) * 6); c.stroke();
  }
  c.restore();
}

const skyLayer = makeLayer((c) => {
  // HIGH-KEY pale silver-mist sky
  const g = c.createLinearGradient(0, -MY, 0, H);
  g.addColorStop(0, '#B4B8BB'); g.addColorStop(0.42, '#CDCFCE'); g.addColorStop(0.75, '#DEDFDB'); g.addColorStop(1, '#E7E8E3');
  c.fillStyle = g; c.fillRect(-MX, -MY, W + MX * 2, H + MY * 2);
  // dramatic dark ink storm clouds banking across the top
  drawInkWash(c, 380, 80, 620, 150, 'rgba(42,44,47,0.42)', 11, 10);
  drawInkWash(c, 1250, 60, 700, 150, 'rgba(42,44,47,0.40)', 12, 10);
  drawInkWash(c, 860, 150, 560, 110, 'rgba(52,54,57,0.30)', 13, 9);
  drawInkWash(c, 1700, 170, 480, 110, 'rgba(60,62,65,0.26)', 14, 8);
  // ragged storm-cloud dry-brush slashes under the cloud bank
  const srng = mulberry32(15);
  for (let i = 0; i < 9; i++) {
    const y = 60 + srng() * 150, x0 = srng() * W * 0.8;
    strokePath(c, [[x0, y], [x0 + 220 + srng() * 260, y + (srng() - 0.5) * 22], [x0 + 420 + srng() * 300, y + (srng() - 0.5) * 30]],
      { color: '#3A3C3F', width: 9 + srng() * 11, alpha: 0.16 + srng() * 0.13, seed: 100 + i, bristles: 9 });
  }
  // bright mist glow low behind where the figures will stand
  drawInkWash(c, 980, 520, 760, 220, 'rgba(246,247,243,0.35)', 16, 9);
  // ash/ink specks, faint in the pale (dark specks read on light)
  const rng = mulberry32(17);
  for (let i = 0; i < 90; i++) {
    const x = rng() * W, y = rng() * H * 0.7;
    c.fillStyle = `rgba(30,31,33,${0.10 + rng() * 0.3})`;
    c.beginPath(); c.arc(x, y, 0.6 + rng() * 1.3, 0, Math.PI * 2); c.fill();
  }
  // huge pale moon, upper right — brighter than the sky, ink-cloud band crossing it
  const mx = 1435, my = 205, mr = 190;
  const halo = c.createRadialGradient(mx, my, mr * 0.6, mx, my, mr * 1.8);
  halo.addColorStop(0, 'rgba(250,250,246,0.45)'); halo.addColorStop(1, 'rgba(250,250,246,0)');
  c.fillStyle = halo; c.fillRect(mx - mr * 2, my - mr * 2, mr * 4, mr * 4);
  c.save();
  c.beginPath(); c.arc(mx, my, mr, 0, Math.PI * 2); c.clip();
  const mg = c.createLinearGradient(mx - mr, my - mr, mx + mr, my + mr);
  mg.addColorStop(0, '#FAF9F4'); mg.addColorStop(0.7, '#E9E7DD'); mg.addColorStop(1, '#D8D5C9');
  c.fillStyle = mg; c.fillRect(mx - mr, my - mr, mr * 2, mr * 2);
  const mrng = mulberry32(18);
  for (let i = 0; i < 20; i++) {
    const x = mx + (mrng() - 0.5) * mr * 1.7, y = my + (mrng() - 0.5) * mr * 1.7, r = 12 + mrng() * 52;
    const bg = c.createRadialGradient(x, y, 2, x, y, r);
    bg.addColorStop(0, `rgba(150,152,148,${0.08 + mrng() * 0.14})`); bg.addColorStop(1, 'rgba(150,152,148,0)');
    c.fillStyle = bg; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fill();
  }
  drawInkWash(c, mx - 60, my + 105, 340, 60, 'rgba(52,54,57,0.38)', 19, 8);
  strokePath(c, [[mx - 230, my + 92], [mx - 40, my + 112], [mx + 190, my + 96]], { color: '#4A4C4F', width: 15, alpha: 0.35, seed: 20, bristles: 8 });
  c.restore();
  c.save(); c.strokeStyle = 'rgba(90,92,94,0.35)'; c.lineWidth = 2.5;
  c.beginPath(); c.arc(mx, my, mr, Math.PI * 0.85, Math.PI * 1.7); c.stroke(); c.restore();
  const brng = mulberry32(21);
  for (let i = 0; i < 5; i++) {
    const x = 250 + brng() * 700, y = 170 + brng() * 110, s = 9 + brng() * 9;
    c.strokeStyle = 'rgba(24,25,27,0.8)'; c.lineWidth = 2.4; c.lineCap = 'round';
    c.beginPath(); c.moveTo(x - s, y); c.quadraticCurveTo(x - s * 0.3, y - s * 0.55, x, y); c.quadraticCurveTo(x + s * 0.3, y - s * 0.55, x + s, y); c.stroke();
  }
});

function soldierSil(c, x, baseY, hgt, alpha, flip = 1, col = '#141518') {
  c.save(); c.globalAlpha = alpha; c.translate(x, baseY); c.scale(flip, 1);
  const w = hgt * 0.30;
  sil(c, [[-w * 0.7, 0], [-w * 0.62, -hgt * 0.55], [-w * 0.3, -hgt * 0.8], [0, -hgt * 0.84], [w * 0.34, -hgt * 0.78], [w * 0.62, -hgt * 0.5], [w * 0.72, 0], [w * 0.2, -hgt * 0.06], [-w * 0.2, -hgt * 0.05]], col);
  ellipse(c, 0, -hgt * 0.90, w * 0.30, w * 0.34, col);
  sil(c, [[-w * 0.42, -hgt * 0.97], [0, -hgt * 1.12], [w * 0.44, -hgt * 0.97], [w * 0.2, -hgt * 0.94], [-w * 0.2, -hgt * 0.94]], col);
  line(c, [[w * 0.45, -hgt * 0.06], [w * 1.05, -hgt * 1.3]], col, Math.max(3, hgt * 0.022));
  sil(c, [[w * 1.05, -hgt * 1.46], [w * 0.92, -hgt * 1.2], [w * 1.18, -hgt * 1.22]], '#3E4043');
  c.restore();
}

const citadelLayer = makeLayer((c) => {
  const wallTop = 478, wallBot = 650;
  // distant slanted rooftops dissolving behind the wall
  const roofShape = (x, y, w, hgt, col) => {
    sil(c, [[x - w / 2, y], [x - w * 0.3, y - hgt], [x + w * 0.3, y - hgt], [x + w / 2, y], [x + w * 0.42, y + 7], [x - w * 0.42, y + 7]], col);
  };
  roofShape(90, wallTop + 8, 300, 58, '#5A5C5F'); roofShape(1820, wallTop + 8, 320, 66, '#585A5D');
  roofShape(720, wallTop + 5, 220, 42, '#616365'); roofShape(1210, wallTop + 5, 200, 38, '#616365');
  // main wall: JAGGED stepped battlement silhouette, mist-faded toward the base
  const rngW = mulberry32(51);
  const topPts = [[-MX, wallBot]];
  let tx = -MX;
  while (tx < W + MX) {
    const mw = 30 + rngW() * 22;
    const broken = rngW() < 0.22;
    const mh = broken ? 8 + rngW() * 10 : 20 + rngW() * 16;
    topPts.push([tx, wallTop - mh], [tx + mw, wallTop - mh]);
    tx += mw + 14 + rngW() * 16;
    topPts.push([tx - 16, wallTop - (broken ? 2 : 6) - rngW() * 6]);
  }
  topPts.push([W + MX, wallBot]);
  const wg = c.createLinearGradient(0, wallTop - 36, 0, wallBot);
  wg.addColorStop(0, '#3C3E41'); wg.addColorStop(0.55, '#5C5E61'); wg.addColorStop(1, '#8B8E91');
  tracePoly(c, topPts); c.fillStyle = wg; c.fill();
  c.save(); tracePoly(c, topPts); c.clip();
  for (let y = wallTop + 30; y < wallBot; y += 34) line(c, [[-MX, y], [W + MX, y + (rngInit() - 0.5) * 3]], 'rgba(12,13,14,0.30)', 2.5);
  for (let row = 0; row < 5; row++) {
    const y = wallTop + row * 34, off = (row % 2) * 45;
    for (let x = -MX + off; x < W + MX; x += 92) line(c, [[x, y], [x + (rngInit() - 0.5) * 4, y + 34]], 'rgba(12,13,14,0.24)', 2);
  }
  stoneHatch(c, -MX, wallTop, W + MX, wallBot, 52, 650, 0.10, 0.20);
  // bright mist eating the wall base
  drawInkWash(c, 700, 620, 700, 90, 'rgba(238,239,235,0.35)', 53, 8);
  drawInkWash(c, 1500, 615, 560, 90, 'rgba(238,239,235,0.32)', 54, 8);
  c.restore();
  // towers: angular masses, straight slanted roofs (no mushroom domes)
  const tower = (cx, seed) => {
    const hw = 86, topY = 356, botY = wallBot;
    const tg = c.createLinearGradient(cx, topY, cx, botY);
    tg.addColorStop(0, '#2E3033'); tg.addColorStop(1, '#5A5C5F');
    tracePoly(c, [[cx - hw, botY], [cx - hw * 0.86, topY], [cx + hw * 0.86, topY], [cx + hw, botY]]);
    c.fillStyle = tg; c.fill();
    stoneHatch(c, cx - hw, topY, cx + hw, botY, seed + 1, 200, 0.08, 0.20);
    // pale window slits against the dark mass
    for (const wy of [topY + 66, topY + 158]) {
      c.fillStyle = 'rgba(232,233,228,0.85)'; c.fillRect(cx - 9, wy, 18, 40);
      c.fillStyle = 'rgba(20,21,22,0.9)'; c.fillRect(cx - 9, wy + 18, 18, 3);
    }
    // slanted tile roof: flat ridge, long straight slopes, upturned jagged eave tips
    const ridgeY = 252, eaveY = 340;
    sil(c, [[cx - 164, eaveY - 14], [cx - 140, eaveY - 2], [cx - 92, ridgeY + 34], [cx - 38, ridgeY], [cx + 38, ridgeY], [cx + 92, ridgeY + 34], [cx + 140, eaveY - 2], [cx + 164, eaveY - 14], [cx + 140, eaveY + 16], [cx - 140, eaveY + 16]], '#1E2022');
    c.save(); tracePoly(c, [[cx - 164, eaveY - 14], [cx - 140, eaveY - 2], [cx - 92, ridgeY + 34], [cx - 38, ridgeY], [cx + 38, ridgeY], [cx + 92, ridgeY + 34], [cx + 140, eaveY - 2], [cx + 164, eaveY - 14], [cx + 140, eaveY + 16], [cx - 140, eaveY + 16]]); c.clip();
    for (let i = -6; i <= 6; i++) {
      c.strokeStyle = 'rgba(225,226,220,0.14)'; c.lineWidth = 2;
      c.beginPath(); c.moveTo(cx + i * 24, ridgeY - 2); c.lineTo(cx + i * 30, eaveY + 12); c.stroke();
    }
    c.restore();
    c.fillStyle = '#141518'; c.fillRect(cx - 42, ridgeY - 7, 84, 10);
    c.fillStyle = '#1B1C1E'; c.fillRect(cx - hw * 0.9, topY - 5, hw * 1.8, 11); // bracket band
    // pale mist licking the roof underside so it dissolves upward
    drawInkWash(c, cx, eaveY + 4, 200, 40, 'rgba(238,239,235,0.28)', seed + 3, 6);
  };
  tower(252, 61); tower(1652, 71);
  // gate: dark arch, pale-rimmed, mostly behind the heroes
  c.save();
  c.beginPath();
  c.moveTo(878, wallBot); c.lineTo(878, 548); c.quadraticCurveTo(878, 466, 970, 466); c.quadraticCurveTo(1062, 466, 1062, 548); c.lineTo(1062, wallBot); c.closePath();
  c.clip();
  c.fillStyle = '#101112'; c.fillRect(868, 458, 204, 198);
  const dg = c.createLinearGradient(892, 0, 1048, 0);
  dg.addColorStop(0, '#232527'); dg.addColorStop(0.48, '#323437'); dg.addColorStop(0.52, '#141517'); dg.addColorStop(1, '#212325');
  c.fillStyle = dg; c.fillRect(891, 484, 172, 170);
  for (let x = 908; x < 1052; x += 24) line(c, [[x, 486], [x, 648]], 'rgba(6,7,8,0.6)', 2.5);
  c.restore();
  c.strokeStyle = 'rgba(238,239,235,0.30)'; c.lineWidth = 3;
  c.beginPath(); c.moveTo(878, wallBot); c.lineTo(878, 548); c.quadraticCurveTo(878, 466, 970, 466); c.quadraticCurveTo(1062, 466, 1062, 548); c.lineTo(1062, wallBot); c.stroke();
  // tall slanted spear-banners on the wall walk, dissolving into mist
  const bannerPole = (x, lean, seed) => {
    line(c, [[x, wallTop + 6], [x + lean, wallTop - 196]], '#17181A', 6);
    sil(c, [[x + lean, wallTop - 196], [x + lean - 15, wallTop - 158], [x + lean + 44 + (seed % 20), wallTop - 150], [x + lean + 34, wallTop - 96], [x + lean + 16, wallTop - 108], [x + lean + 6, wallTop - 92], [x + lean - 4, wallTop - 122]], '#232527');
    c.strokeStyle = 'rgba(236,237,231,0.55)'; c.lineWidth = 2.6; c.lineCap = 'round';
    c.beginPath(); c.moveTo(x + lean + 8, wallTop - 178); c.lineTo(x + lean + 26, wallTop - 174); c.stroke();
    c.beginPath(); c.moveTo(x + lean + 6, wallTop - 158); c.lineTo(x + lean + 24, wallTop - 156); c.stroke();
    drawInkWash(c, x + lean + 16, wallTop - 185, 90, 60, 'rgba(238,239,235,0.30)', seed, 6);
  };
  bannerPole(520, 26, 81); bannerPole(1410, -22, 82);
  // sentries: heads/shoulders over the battlements + hazy spearmen at the wall foot
  soldierSil(c, 462, wallTop + 14, 96, 0.95, 1);
  soldierSil(c, 1482, wallTop + 14, 96, 0.95, -1);
  soldierSil(c, 556, 618, 176, 0.55, 1, '#2E3033');
  soldierSil(c, 1396, 618, 176, 0.55, -1, '#2E3033');
  soldierSil(c, 346, 612, 148, 0.42, 1, '#3A3C3F');
  soldierSil(c, 1596, 612, 148, 0.42, -1, '#3A3C3F');
});

const groundLayer = makeLayer((c) => {
  const horizon = 600;
  const g = c.createLinearGradient(0, horizon, 0, H + MY * 0.5);
  g.addColorStop(0, '#8F9295'); g.addColorStop(0.4, '#66686B'); g.addColorStop(1, '#343638');
  c.fillStyle = g; c.fillRect(-MX, horizon, W + MX * 2, H + MY - horizon);
  c.save(); c.beginPath(); c.rect(-MX, horizon, W + MX * 2, H + MY - horizon); c.clip();
  for (let x = -400; x <= W + 400; x += 170) {
    line(c, [[970 + (x - 970) * 0.16, horizon], [x, H + 60]], 'rgba(14,15,16,0.45)', 3);
  }
  for (const [y, sag] of [[638, 10], [682, 16], [736, 24], [802, 34]]) {
    c.strokeStyle = 'rgba(14,15,16,0.5)'; c.lineWidth = 3.5;
    c.beginPath(); c.moveTo(-MX, y); c.quadraticCurveTo(W / 2, y + sag, W + MX, y); c.stroke();
  }
  stoneHatch(c, -MX, horizon, W + MX, H + MY * 0.4, 81, 800, 0.10, 0.22);
  for (const [rx, ry, a] of [[240, 78, 0.28], [370, 120, 0.20], [520, 168, 0.14]]) {
    c.save(); c.strokeStyle = `rgba(18,19,20,${a})`; c.lineWidth = 5;
    c.setLineDash([46, 26]); c.beginPath(); c.ellipse(1205, 738, rx, ry, 0, Math.PI * 0.15, Math.PI * 1.55); c.stroke(); c.restore();
  }
  const rng = mulberry32(82);
  for (let i = 0; i < 26; i++) {
    let x = -100 + rng() * (W + 200), y = horizon + 30 + rng() * 260;
    c.strokeStyle = 'rgba(12,13,14,0.5)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x, y);
    for (let sIdx = 0; sIdx < 4; sIdx++) { x += (rng() - 0.5) * 60; y += rng() * 16; c.lineTo(x, y); }
    c.stroke();
  }
  for (let i = 0; i < 140; i++) ellipse(c, rng() * W, horizon + rng() * 240, 1 + rng() * 3.2, 0.8 + rng() * 2, '#101112', 0.2 + rng() * 0.35);
  c.restore();
});

const foregroundLayer = makeLayer((c) => {
  const guard = (cx, flip, seed) => {
    c.save(); c.translate(cx, 0); c.scale(flip, 1);
    line(c, [[26, 880], [210, 200]], '#0B0C0D', 12);
    line(c, [[31, 876], [215, 204]], 'rgba(238,239,235,0.35)', 3);
    c.save(); c.translate(228, 150); c.rotate(Math.atan2(-680, 184));
    const bg2 = c.createLinearGradient(-72, 0, 72, 0);
    bg2.addColorStop(0, '#6E7276'); bg2.addColorStop(0.45, '#C9CCCD'); bg2.addColorStop(0.55, '#8F9296'); bg2.addColorStop(1, '#4E5154');
    traceSmooth(c, [[-72, 0], [-22, -13], [30, -10], [74, 0], [30, 10], [-22, 13]]);
    c.fillStyle = bg2; c.fill(); c.strokeStyle = 'rgba(10,11,12,0.9)'; c.lineWidth = 2.6; c.stroke();
    line(c, [[-62, 0], [64, 0]], 'rgba(30,31,33,0.75)', 2.2);
    c.restore();
    strokePath(c, [[222, 222], [217, 258], [222, 282]], { color: '#101112', width: 8, alpha: 0.9, seed: seed + 5, bristles: 6 });
    // pitch-black cropped shoulder/cloak mass
    sil(c, [[-175, 920], [-152, 645], [-98, 548], [-32, 515], [34, 530], [86, 588], [116, 702], [128, 920]]);
    painted(c, [[-175, 920], [-152, 645], [-98, 548], [-32, 515], [34, 530], [86, 588], [116, 702], [128, 920]], 'rgba(0,0,0,0)',
      { seed, washes: ['rgba(70,73,76,0.20)'],
        strokes: [{ pts: [[-60, 630], [-42, 790], [-55, 905]], w: 11, color: '#26282B', a: 0.6, seed: seed + 1 },
                  { pts: [[8, 605], [26, 780], [14, 905]], w: 9, color: '#1E2023', a: 0.6, seed: seed + 2 }] });
    // helmeted head, pure silhouette, face lost in black
    sil(c, [[-54, 524], [-60, 454], [-36, 416], [14, 404], [50, 426], [64, 472], [56, 520], [18, 542], [-32, 540]]);
    sil(c, [[-68, 450], [-12, 402], [56, 418], [70, 448], [28, 464], [-42, 466]]);
    rim(c, [[-70, 452], [0, 438], [72, 450]], 3.5, 0.5, seed + 4);
    rim(c, [[60, 456], [86, 592], [110, 722], [122, 852]], 4.5, 0.55, seed + 6);
    c.restore();
  };
  guard(168, 1, 91); guard(1752, -1, 101);
  sil(c, [[-60, 880], [120, 802], [300, 840], [420, 880]]);
  sil(c, [[1520, 880], [1700, 814], [1890, 848], [1990, 880]]);
});

function drawLayerImage(layer, factor, prog, focusX = 980, focusY = 430) {
  const s = 1 + 0.24 * prog * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-focusX - 26 * prog * factor, -focusY - 8 * prog * factor);
  ctx.translate(-MX, -MY);
  ctx.drawImage(layer, 0, 0);
  ctx.restore();
}
function camTransform(factor, prog, focusX = 980, focusY = 430) {
  const s = 1 + 0.24 * prog * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-focusX - 26 * prog * factor, -focusY - 8 * prog * factor);
}

// ---------- the Đạo Sĩ: pitch-black looming silhouette, fierce profile, crimson eye glint ----------
function drawPriest(c, t, lean) {
  const bobY = Math.sin(t * 1.25) * 2.5;
  const swayX = Math.sin(t * 0.85) * 3 + lean * 16;
  c.save(); c.translate(swayX, bobY);
  c.globalAlpha = 0.4; c.drawImage(smokeDark, 575, 130, 440, 400); c.globalAlpha = 1;
  // cloak tail streaming left-down in the wind: two narrow tapered streamers, not a block
  sil(c, [[668, 452], [584, 492], [548, 548], [584, 556], [652, 508]]);
  strokePath(c, [[636, 486], [578, 522], [556, 548]], { color: INK, width: 10, alpha: 0.9, seed: 128, bristles: 8 });
  // main cloak: angular mass, torn zigzag hem
  sil(c, [[702, 322], [654, 432], [624, 578], [606, 728], [632, 754], [660, 724], [694, 752], [726, 724], [758, 752], [792, 728], [826, 752], [858, 730], [886, 752], [918, 740], [936, 594], [910, 444], [868, 340], [806, 302], [738, 304]]);
  // interior fold hints: near-black dry-brush strokes inside the silhouette
  strokePath(c, [[716, 400], [692, 560], [682, 720]], { color: '#26282B', width: 9, alpha: 0.8, seed: 131, bristles: 7 });
  strokePath(c, [[792, 380], [782, 560], [790, 730]], { color: '#232527', width: 8, alpha: 0.8, seed: 132, bristles: 7 });
  strokePath(c, [[884, 430], [902, 585], [894, 728]], { color: '#2B2D30', width: 9, alpha: 0.8, seed: 133, bristles: 7 });
  // moonlit rim down the right (moon-side) cloak edge
  rim(c, [[868, 340], [910, 444], [936, 594], [918, 740]], 4, 0.8, 134);
  rim(c, [[806, 302], [738, 304], [702, 322]], 3, 0.5, 135);
  // inner lapel shadow wedge (slightly lifted value so the chest reads)
  sil(c, [[744, 378], [786, 456], [766, 552], [736, 470], [734, 416]], '#16181A');
  // hanging far sleeve fused into the cloak shadow, torn cuff
  sil(c, [[690, 364], [650, 472], [640, 630], [656, 690], [668, 658], [684, 696], [702, 640], [712, 472]]);
  // pointing arm: billowing sleeve with tattered cuff, animated bob
  const armBob = Math.sin(t * 1.45) * 4;
  c.save(); c.translate(0, armBob);
  sil(c, [[846, 352], [938, 382], [1018, 410], [1036, 432], [1020, 460], [930, 460], [850, 450], [832, 400]]);
  // tattered cuff teeth along the wrist edge
  for (let i = 0; i < 4; i++) {
    const cy0 = 418 + i * 11;
    sil(c, [[1024, cy0], [1048, cy0 + 7], [1026, cy0 + 13]]);
  }
  rim(c, [[856, 364], [952, 390], [1024, 414]], 3.5, 0.8, 141);
  strokePath(c, [[876, 410], [962, 430], [1018, 444]], { color: '#26282B', width: 8, alpha: 0.7, seed: 142, bristles: 7 });
  // black pointing hand: palm mass, long index, curled fingers — silhouette only
  sil(c, [[1028, 418], [1060, 422], [1072, 440], [1064, 464], [1040, 470], [1026, 452]]);
  sil(c, [[1058, 430], [1092, 438], [1096, 449], [1060, 447]]);           // index extended
  sil(c, [[1046, 462], [1062, 474], [1076, 476], [1060, 486], [1046, 478]]); // curled fingers
  sil(c, [[1042, 448], [1054, 464], [1052, 480], [1040, 472]]);
  rim(c, [[1034, 422], [1062, 424], [1074, 438]], 2.6, 0.7, 143);
  rim(c, [[1058, 430], [1094, 440]], 2.6, 0.75, 144); // index-finger top rim so the point reads
  c.restore();
  // ---- head & profile: silhouette thrust down-right, rim-lit brow/nose/chin ----
  const hy = Math.sin(t * 1.1 + 1) * 1.6;
  c.save(); c.translate(0, hy);
  // windswept hair streaming back-left from under the cap
  for (let i = 0; i < 5; i++) {
    const hy0 = 232 + i * 15;
    strokePath(c, [[752, hy0], [710 - i * 5, hy0 - 6 + Math.sin(t * 2 + i) * 3], [678 - i * 4, hy0 + 10 + Math.sin(t * 1.7 + i * 1.3) * 5], [658 - i * 3, hy0 + 26]],
      { color: INK, width: 7 - i * 0.5, alpha: 0.95, seed: 151 + i, bristles: 7 });
  }
  // cap ribbons streaming back-down (tapered silhouette shapes)
  sil(c, [[750, 222], [690, 196], [646, 204], [694, 230], [742, 240]]);
  sil(c, [[752, 250], [696, 240], [656, 256], [702, 268], [746, 262]]);
  // face profile silhouette: jutting brow, pointed nose, tight mouth, sunken chin
  sil(c, [[748, 190], [798, 202], [822, 240], [824, 258], [850, 292], [850, 302], [830, 310], [840, 326], [828, 350], [814, 370], [784, 384], [760, 370], [744, 340], [736, 284], [738, 228]]);
  // cap dome over the crown
  sil(c, [[740, 244], [746, 196], [782, 172], [818, 182], [828, 214], [806, 240], [774, 242], [752, 254]]);
  rim(c, [[756, 196], [788, 180], [820, 196]], 3, 0.55, 161);
  // moonlit rim tracing the profile (drawn just inside the silhouette edge)
  rim(c, [[796, 206], [818, 244], [822, 260], [846, 294], [828, 308], [836, 326], [826, 346], [812, 366]], 3.2, 0.85, 162);
  // the single fierce crimson eye glint under the brow ridge
  const glow = 0.6 + 0.4 * Math.sin(t * 3.1);
  const eg = c.createRadialGradient(806, 268, 1, 806, 268, 20);
  eg.addColorStop(0, `rgba(194,30,30,${0.5 * glow})`); eg.addColorStop(1, 'rgba(194,30,30,0)');
  c.fillStyle = eg; c.beginPath(); c.arc(806, 268, 20, 0, Math.PI * 2); c.fill();
  ellipse(c, 806, 268, 9, 3.8, CRIMSON_B, 1, -0.12);
  ellipse(c, 806, 268, 3.4, 2.8, '#E86A5A', 0.9 * glow, -0.12);
  // long beard fused to the jaw, spilling over the chest; rim on its moon edge
  sil(c, [[790, 356], [828, 382], [826, 448], [812, 518], [802, 534], [790, 462], [782, 396]]);
  for (let i = 0; i < 6; i++) {
    const bx = 794 + i * 6;
    strokePath(c, [[bx, 380], [bx - 2 + i, 448], [bx - 5 + Math.sin(t * 1.6) * 3, 504 - (i % 3) * 10]],
      { color: '#1E2022', width: 3.4, alpha: 0.45, seed: 171 + i, bristles: 5 });
  }
  rim(c, [[826, 386], [824, 448], [814, 514]], 2.8, 0.4, 172);
  c.restore();
  c.restore();
}

// ---------- the young Sử Tướng: kneeling bowed silhouette, crimson eruption behind the head ----------
function drawYoungRobe(c, t, shake) {
  c.save(); c.translate(1200, 738); c.rotate(Math.sin(t * 0.9) * 0.012); c.translate(-1200, -738);
  c.translate(shake * 0.4, 0);
  // kneeling robe mass: angular, torn hem, back arched
  sil(c, [[1092, 744], [1082, 642], [1102, 548], [1150, 486], [1220, 466], [1288, 500], [1322, 580], [1332, 744], [1296, 758], [1262, 730], [1226, 756], [1190, 732], [1152, 758], [1120, 732]]);
  strokePath(c, [[1146, 530], [1136, 645], [1144, 738]], { color: '#26282B', width: 9, alpha: 0.8, seed: 201, bristles: 7 });
  strokePath(c, [[1214, 498], [1212, 628], [1224, 738]], { color: '#232527', width: 8, alpha: 0.8, seed: 202, bristles: 7 });
  strokePath(c, [[1282, 550], [1298, 652], [1292, 740]], { color: '#2B2D30', width: 9, alpha: 0.8, seed: 203, bristles: 7 });
  rim(c, [[1242, 484], [1300, 546], [1324, 644], [1330, 742]], 4, 0.8, 204);
  // sash hinted with a lifted value band (still silhouette-dark)
  sil(c, [[1108, 604], [1312, 588], [1318, 624], [1114, 642]], '#1B1D20');
  // billowing raised sleeves: shoulder -> wide elbow -> wrist at the crown, torn cuffs
  const sleeve = (pts, seed) => { tracePoly(c, pts); c.fillStyle = INK; c.fill(); };
  sleeve([[1158, 536], [1098, 502], [1080, 442], [1092, 402], [1112, 388], [1126, 396], [1132, 442], [1146, 500]], 211);
  sleeve([[1266, 532], [1312, 496], [1322, 438], [1310, 400], [1290, 388], [1278, 398], [1274, 444], [1268, 498]], 212);
  // torn cuff teeth at the wrists
  sil(c, [[1096, 400], [1106, 382], [1116, 398], [1128, 384], [1134, 402], [1120, 408], [1106, 410]]);
  sil(c, [[1278, 398], [1288, 382], [1300, 400], [1310, 386], [1314, 404], [1298, 410], [1286, 408]]);
  rim(c, [[1098, 498], [1086, 442], [1098, 404]], 3, 0.6, 213);
  rim(c, [[1310, 494], [1318, 440], [1306, 402]], 3, 0.6, 214);
  c.restore();
}

function drawCrimsonBurst(c, t, energy) {
  if (energy <= 0.01) return;
  const pulse = 0.75 + 0.25 * Math.sin(t * 5.2);
  c.save();
  // wet ink-wash bloom behind the bowed head
  c.globalAlpha = energy * 0.85 * pulse;
  c.drawImage(crimsonWash, HEAD[0] - 270, HEAD[1] - 270, 540, 540);
  drawInkWash(c, HEAD[0], HEAD[1] - 10, 210, 170, `rgba(139,18,18,${0.30 * energy * pulse})`, 401, 8);
  c.globalAlpha = 1;
  // ragged dry-brush slashes (crimson + black ink) tearing outward
  for (const s of slashes) {
    const local = clamp((energy - s.reveal * 0.5) / 0.5, 0, 1);
    if (local <= 0.02) continue;
    const seg = s.pts.slice(0, Math.max(2, Math.floor(s.pts.length * local)));
    strokePath(c, seg, { color: s.color, width: s.w, alpha: 0.9 * pulse * ss(0, 0.3, local), seed: s.seed, bristles: 9 });
    if (s.color !== '#101112') {
      strokePath(c, seg, { color: CRIMSON_B, width: s.w * 0.38, alpha: 0.55 * pulse * ss(0, 0.3, local), seed: s.seed + 1, bristles: 6 });
    }
  }
  // wet splatter bursts (engine, fixed seed = deterministic subset grows with energy)
  drawSplatter(c, HEAD[0], HEAD[1] - 6, {
    radius: 185, count: Math.max(4, Math.floor(58 * energy)), color: CRIMSON,
    alpha: 0.9 * pulse, seed: 99,
  });
  drawSplatter(c, HEAD[0], HEAD[1] - 6, {
    radius: 120, count: Math.max(3, Math.floor(30 * energy)), color: CRIMSON_B,
    alpha: 0.85 * pulse, seed: 100,
  });
  drawSplatter(c, HEAD[0], HEAD[1] - 6, {
    radius: 210, count: Math.max(3, Math.floor(26 * energy)), color: '#101112',
    alpha: 0.55 * energy, seed: 101,
  });
  c.restore();
}

function drawYoungHead(c, t, shake, energy) {
  const tilt = 0.05 + Math.sin(t * 0.8) * 0.02; // bowed forward, slight sway
  c.save(); c.translate(HEAD[0] + shake, HEAD[1]); c.rotate(tilt); c.translate(-HEAD[0], -HEAD[1]);
  // bowed head silhouette: crown up-back, face shadowed down-left (no features — pure ink mass, smoothed)
  painted(c, [[1122, 356], [1142, 322], [1184, 306], [1228, 318], [1256, 356], [1264, 404], [1250, 452], [1212, 476], [1172, 480], [1140, 462], [1116, 428], [1110, 388]], INK, {});
  // hair mass over the crown/back with strands tearing upward
  painted(c, [[1118, 402], [1120, 346], [1150, 312], [1202, 300], [1242, 322], [1258, 362], [1256, 416], [1242, 442], [1236, 390], [1222, 350], [1190, 334], [1154, 340], [1132, 366], [1128, 402]], INK, {});
  // spiky loosened topknot
  sil(c, [[1178, 308], [1192, 284], [1204, 302], [1218, 282], [1224, 306], [1212, 318], [1188, 318]]);
  for (const s of flyStrands) {
    const wob = Math.sin(t * 2.6 + s.ph) * 7;
    strokePath(c, [[s.x0, s.y0], [s.x0 + s.dx * 0.55, s.y0 + s.dy * 0.6 + wob * 0.4], [s.x0 + s.dx, s.y0 + s.dy + wob]],
      { color: INK, width: 5, alpha: 0.95, seed: 235, bristles: 5 });
  }
  rim(c, [[1150, 318], [1202, 304], [1242, 322], [1258, 362]], 3.5, 0.8, 241); // moonlit crown rim
  rim(c, [[1250, 452], [1212, 476], [1182, 480]], 2.8, 0.5, 242);              // jaw/neck rim hint
  // hands gripping the crown from both sides: black masses with torn finger silhouettes
  // (read against the crimson burst + pale mist behind the head)
  const hand = (hx, hy, flip) => {
    c.save(); c.translate(hx, hy); c.scale(flip, 1);
    line(c, [[-4, 26], [-8, 62]], INK, 25); // forearm stub connecting palm to the sleeve cuff
    sil(c, [[-14, -26], [10, -30], [19, -8], [16, 26], [0, 36], [-14, 22], [-19, -2]]);
    // fingers: tapered black claws curling over the hair
    sil(c, [[-12, -24], [-20, -46], [-12, -54], [-4, -30]]);
    sil(c, [[-3, -28], [-4, -54], [4, -60], [7, -32]]);
    sil(c, [[7, -26], [13, -48], [21, -50], [17, -26]]);
    sil(c, [[15, -18], [25, -34], [31, -32], [22, -14]]);
    sil(c, [[15, 24], [23, 6], [19, -8], [11, 4]]); // thumb down the front edge
    rim(c, [[-14, -28], [-4, -52], [6, -58]], 2.4, 0.7, 251);
    rim(c, [[12, -24], [20, -44]], 2.2, 0.6, 252);
    c.restore();
  };
  hand(1110, 320, 1);
  hand(1256, 318, -1);
  c.restore();
}

function drawShadows(c, t, energy) {
  ellipse(c, 782, 744, 195, 25, 'rgba(8,9,10,0.55)', 1);
  const stretch = 1 + energy * 0.55;
  ellipse(c, 1205, 742, 170 * stretch, 24, 'rgba(8,9,10,0.6)', 1);
  ellipse(c, 1205, 742, 112 * stretch, 40, 'rgba(8,9,10,0.35)', 1);
  c.save();
  for (let i = 0; i < 6; i++) {
    const dir = i % 2 ? 1 : -1, len = (60 + energy * 190) * (0.5 + (i % 3) * 0.28);
    const wob = Math.sin(t * 2.2 + i * 1.7) * 10 * energy;
    const pts = [[1205 + dir * 60, 740], [1205 + dir * (60 + len * 0.5), 736 + wob * 0.4], [1205 + dir * (60 + len), 742 + wob]];
    strokePath(c, pts, { color: '#0A0B0C', width: 13 - i, alpha: 0.55 * energy, seed: 301 + i, bristles: 7 });
  }
  c.restore();
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 5);
  const prog = easeInOutCubic(tt / 5);
  const energy = ss(0.5, 3.2, tt);
  const flinch = clamp(gauss(tt, 1.9, 0.38) + gauss(tt, 3.7, 0.42), 0, 1);
  const shake = energy * (Math.sin(tt * 11) * 1.3 + Math.sin(tt * 23 + 1) * 0.7) + flinch * Math.sin(tt * 17) * 2.2;
  const lean = ss(0.3, 4.4, tt);
  const bleed = clamp(1 - tt / 0.55, 0, 1);

  ctx.fillStyle = '#C9CCCE'; ctx.fillRect(0, 0, W, H);
  drawLayerImage(skyLayer, 0.35, prog);
  drawLayerImage(citadelLayer, 0.62, prog);
  drawLayerImage(groundLayer, 0.85, prog);

  // bright mist bank glowing behind the figures (value separation for the black silhouettes)
  camTransform(0.9, prog);
  ctx.save(); ctx.globalAlpha = 0.75;
  ctx.drawImage(mistLight, 430, 300, 1150, 430);
  ctx.restore();
  for (const m of mistsMid) {
    const x = m.x + Math.sin(tt * 0.22 * m.sp * 0.1 + m.ph) * 70 + prog * -40;
    ctx.save(); ctx.globalAlpha = m.a * 0.5;
    ctx.drawImage(m.dark ? mistDark : mistLight, x - m.w / 2, m.y - 60, m.w, m.w * 0.34);
    ctx.restore();
  }
  ctx.restore();

  camTransform(1.0, prog);
  drawShadows(ctx, tt, energy);
  drawPriest(ctx, tt, lean);
  drawYoungRobe(ctx, tt, shake);
  drawCrimsonBurst(ctx, tt, energy);
  drawYoungHead(ctx, tt, shake, energy);
  // dark ink wisps curling around the pair, tightening with energy
  for (let i = 0; i < 4; i++) {
    const a = i * 1.7 + tt * 0.5;
    const wx = 1205 + Math.cos(a) * (215 - energy * 40), wy = 565 + Math.sin(a * 1.3) * 60 - energy * 30;
    ctx.save(); ctx.globalAlpha = 0.12 + energy * 0.18;
    ctx.translate(wx, wy); ctx.rotate(Math.sin(tt * 0.7 + i * 2) * 0.4);
    ctx.drawImage(smokeDark, -110, -110, 220, 220);
    ctx.restore();
  }
  ctx.restore();

  camTransform(1.22, prog);
  for (const m of mistsLow) {
    const x = m.x + Math.sin(tt * 0.2 * m.sp * 0.1 + m.ph) * 80;
    ctx.save(); ctx.globalAlpha = m.a * 0.55 * (0.75 + 0.25 * Math.sin(tt * 0.6 + m.ph));
    ctx.drawImage(mistLight, x - m.w / 2, m.y - 50, m.w, m.w * 0.3);
    ctx.restore();
  }
  ctx.restore();

  drawLayerImage(foregroundLayer, 1.35, prog);

  // floating ink motes (dark on pale) + a few crimson embers
  ctx.save();
  for (const m of motes) {
    const x = m.x + Math.sin(tt * m.sp + m.ph) * 26;
    const y = m.y + Math.sin(tt * m.sp * 0.7 + m.ph * 2) * 18 - ((tt * 6 * m.sp + m.ph * 40) % 60) * 0.4;
    ctx.globalAlpha = 0.35 + 0.35 * (0.5 + 0.5 * Math.sin(tt * 2 + m.ph));
    ctx.fillStyle = m.crim ? CRIMSON_B : '#2E3033';
    ctx.beginPath(); ctx.arc(x, y, m.r, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();

  // opening ink-bleed: emerge from black wash + dense mist over the first 0.5s
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(9,10,11,${bleed * 0.88})`; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.globalAlpha = bleed * 0.7;
    ctx.drawImage(mistDark, 300, 220, 1300, 420);
    ctx.restore();
    drawInkWash(ctx, W / 2, H / 2, 700, 300, `rgba(9,10,11,${bleed * 0.3})`, 401, 8);
  }

  drawInkVignette(ctx, W, H, 0.38);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.15;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();

  // brush calligraphy card: dark ink on the pale sky, crimson seal
  drawCalligraphyCard(ctx, 438, 208, ['Sử', 'Tướng'], {
    progress: ss(2.1, 3.1, tt),
    inkColor: '#151619', shadowColor: 'rgba(250,250,246,0.45)',
    sealColor: CRIMSON_B, sealText: 'TƯỞNG', fontSize: 86, align: 'center',
  });
};

window.renderAt(0);
window.SHOT_READY = true;
