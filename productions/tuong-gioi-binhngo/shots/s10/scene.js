// bn-s10 "Cây Đa Lớn Nơi Phong Ấn" — Bình Ngô thủy mặc, 1920x824, 5.5s, 24fps.
// Colossal ancient banyan filling the frame against a HIGH-KEY pale silver-mist sky;
// cascading ink aerial roots; tiny pitch-black Linh silhouette steps through foreground
// roots and raises the tortoise shell; at 3.0s a blinding hero-teal (#10B090) seal burst
// erupts from the root-gate; final 0.8s is a rapid Bình Ngô finale sting — sharp teal/
// crimson slashes + swirling black leaves/feathers (ref #16) slamming to pitch black.
// Deterministic: everything seeded at init (mulberry32); renderAt(t) is pure in t.
// Vietnamese strings are NFC precomposed; no char-by-char diacritic splitting.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic, easeOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush, drawSplatter,
  drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, MX = 280, MY = 160;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const CRIMSON = '#8B1212', CRIMSON_B = '#C21E1E', CRIMSON_D = '#4A0808';
const TEAL = '#10B090', TEAL_D = '#0B6E5B', TEAL_B = '#4AE6C4';
const INK = '#0B0C0D';
const GATE = { x: 1185, y: 585 };
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const fract = (x) => x - Math.floor(x);

// ---------- generic path helpers (adapted from pilot s01) ----------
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
function line(c, pts, color, width, alpha = 1) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke(); c.restore();
}
function strokePath(c, pts, { color = '#101112', width = 6, alpha = 0.9, seed = 3, bristles = 9 } = {}) {
  c.save(); c.globalAlpha = alpha;
  drawDryBrush(c, pts, { width, color, alpha: 1, seed, bristles, taper: true });
  c.restore();
}
function rim(c, pts, width = 3.5, alpha = 0.75, seed = 5) {
  strokePath(c, pts, { color: '#ECECE4', width, alpha, seed, bristles: 7 });
}
function ellipse(c, x, y, rx, ry, fill, alpha = 1, rot = 0) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill(); c.restore();
}
function painted(c, pts, fill, { seed = 7, washes = [] } = {}) {
  c.save();
  traceSmooth(c, pts); c.fillStyle = fill; c.fill();
  if (washes.length) {
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (const p of pts) { x0 = Math.min(x0, p[0]); y0 = Math.min(y0, p[1]); x1 = Math.max(x1, p[0]); y1 = Math.max(y1, p[1]); }
    const rng = mulberry32(seed);
    traceSmooth(c, pts); c.clip();
    for (let i = 0; i < 12; i++) {
      const col = washes[i % washes.length];
      const gx = x0 + rng() * (x1 - x0), gy = y0 + rng() * (y1 - y0);
      const gr = Math.max(x1 - x0, y1 - y0) * (0.18 + rng() * 0.34);
      const g = c.createRadialGradient(gx, gy, gr * 0.08, gx, gy, gr);
      g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = g; c.fillRect(x0 - 20, y0 - 20, (x1 - x0) + 40, (y1 - y0) + 40);
    }
  }
  c.restore();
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
const mistLight = makePuffSprite(640, 220, 'rgba(244,245,242,0.20)', 1011);
const mistDark = makePuffSprite(640, 220, 'rgba(16,17,19,0.20)', 1013, true);
const smokeDark = makePuffSprite(360, 360, 'rgba(12,13,14,0.24)', 1017, true);
const tealWash = makePuffSprite(440, 440, 'rgba(16,176,144,0.34)', 1019, true);
const paperTex = createPaperTexture(W, H, 110);

// ---------- precomputed deterministic detail ----------
const fallingLeaves = [], groundRoots = [], burstSparks = [], burstSlashes = [];
const stingBits = [], chargeMotes = [], fgRoots = [];
{
  const rng = mulberry32(10100);
  for (let i = 0; i < 34; i++) fallingLeaves.push({
    x: rng() * (W + 200) - 100, y0: rng() * H, sp: 14 + rng() * 30,
    ph: rng() * 7, sc: 0.32 + rng() * 0.5, rot: (rng() - 0.5) * 4,
  });
  for (let i = 0; i < 42; i++) groundRoots.push({
    x: -80 + rng() * (W + 160), y: 660 + rng() * 150, len: 120 + rng() * 320,
    w: 4 + rng() * 11, a: 0.35 + rng() * 0.5, bend: (rng() - 0.5) * 60, seed: 10200 + i,
  });
  for (let i = 0; i < 46; i++) burstSparks.push({
    a: rng() * Math.PI * 2, dist: 90 + rng() * 520, sp: 0.7 + rng() * 0.7,
    len: 14 + rng() * 46, w: 2 + rng() * 3.5, r: 1 + rng() * 2.6,
  });
  const dirs = [-2.75, -2.35, -1.9, -1.45, -0.95, -0.45, 0.1, 0.6, 1.05, 1.55, 2.1, 2.6, -3.1, 0.35];
  dirs.forEach((base, di) => {
    let a = base;
    let x = GATE.x + Math.cos(a) * 70, y = GATE.y + Math.sin(a) * 56;
    const pts = [[x, y]];
    const steps = 3;
    for (let sIdx = 0; sIdx < steps; sIdx++) {
      a += (mulberry32(10300 + di * 10 + sIdx)() - 0.5) * 0.5;
      const len = 70 + mulberry32(10400 + di * 10 + sIdx)() * 90;
      x += Math.cos(a) * len; y += Math.sin(a) * len * 0.82;
      pts.push([x, y]);
    }
    burstSlashes.push({ pts, w: 8 + (di % 4) * 3, seed: 10500 + di * 7, bright: di % 3 === 0 });
  });
  for (let i = 0; i < 30; i++) stingBits.push({
    a0: rng() * Math.PI * 2, r0: 60 + rng() * 420, r1: 420 + rng() * 780,
    spin: (2.2 + rng() * 2.6) * (rng() > 0.5 ? 1 : -1), sc: 0.7 + rng() * 1.7,
    feather: rng() < 0.45, rot: rng() * 6.28, drift: (rng() - 0.5) * 300,
  });
  for (let i = 0; i < 22; i++) chargeMotes.push({
    a0: rng() * Math.PI * 2, r0: 130 + rng() * 260, sp: 0.7 + rng() * 0.9,
    ph: rng() * 7, r: 1.2 + rng() * 2.2,
  });
  // foreground aerial roots the camera flies past (thick, at the frame edges)
  const fx = [70, 150, 265, 1720, 1825, 1905, 430, 1560];
  fx.forEach((x, i) => fgRoots.push({
    x, w: 16 + (i % 3) * 9, len: 520 + ((i * 137) % 320), sway: 3 + (i % 4) * 1.6,
    ph: i * 1.37, seed: 10600 + i * 3, rimSide: x < W / 2 ? 1 : -1,
  }));
}
const mistsLow = [];
{
  const rng = mulberry32(10700);
  for (let i = 0; i < 8; i++) mistsLow.push({
    x: rng() * W, y: 640 + rng() * 140, w: 420 + rng() * 380,
    a: 0.4 + rng() * 0.3, sp: 6 + rng() * 10, ph: rng() * 7,
  });
}

function makeLayer(drawFn) {
  const c = document.createElement('canvas'); c.width = W + MX * 2; c.height = H + MY * 2;
  const g = c.getContext('2d'); g.translate(MX, MY); drawFn(g); return c;
}
function barkHatch(c, x0, y0, x1, y1, seed, n, lightA = 0.10, darkA = 0.18) {
  const rng = mulberry32(seed);
  c.save();
  for (let i = 0; i < n; i++) {
    const x = x0 + rng() * (x1 - x0), y = y0 + rng() * (y1 - y0), len = 10 + rng() * 44;
    const isL = rng() > 0.52;
    c.strokeStyle = isL ? `rgba(238,239,235,${lightA * rng()})` : `rgba(6,7,8,${darkA * rng()})`;
    c.lineWidth = 1 + rng() * 2.4;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rng() - 0.5) * 8, y + len); c.stroke();
  }
  c.restore();
}
function hangingRoot(c, x0, y0, len, wdt, seed, shade = INK, alpha = 0.92) {
  const rng = mulberry32(seed);
  const segs = 5; const pts = [];
  let x = x0;
  for (let i = 0; i <= segs; i++) {
    const u = i / segs;
    pts.push([x + Math.sin(u * 5 + seed) * 7 * u, y0 + len * u]);
    x += (rng() - 0.5) * 14;
  }
  line(c, pts, shade, wdt, alpha);
  line(c, pts.map((p) => [p[0] + wdt * 0.32, p[1]]), 'rgba(238,239,235,0.5)', Math.max(1.2, wdt * 0.22), alpha * 0.55);
  return pts;
}

const skyLayer = makeLayer((c) => {
  // HIGH-KEY pale silver-mist sky
  const g = c.createLinearGradient(0, -MY, 0, H);
  g.addColorStop(0, '#B8BCBE'); g.addColorStop(0.42, '#CDCFCE');
  g.addColorStop(0.75, '#DEDFDB'); g.addColorStop(1, '#E6E7E4');
  c.fillStyle = g; c.fillRect(-MX, -MY, W + MX * 2, H + MY * 2);
  // dark ink cloud banks, top corners (canopy shadow weather)
  drawInkWash(c, 320, 70, 620, 150, 'rgba(42,44,47,0.36)', 111, 10);
  drawInkWash(c, 1620, 60, 640, 150, 'rgba(42,44,47,0.34)', 112, 10);
  drawInkWash(c, 960, 120, 560, 110, 'rgba(52,54,57,0.22)', 113, 9);
  const srng = mulberry32(114);
  for (let i = 0; i < 7; i++) {
    const y = 50 + srng() * 130, x0 = srng() * W * 0.8;
    strokePath(c, [[x0, y], [x0 + 200 + srng() * 220, y + (srng() - 0.5) * 20], [x0 + 380 + srng() * 260, y + (srng() - 0.5) * 26]],
      { color: '#3A3C3F', width: 8 + srng() * 10, alpha: 0.14 + srng() * 0.1, seed: 120 + i, bristles: 9 });
  }
  // bright mist glow behind the root-gate / Linh (value separation)
  drawInkWash(c, 1080, 540, 780, 240, 'rgba(247,248,244,0.38)', 115, 9);
  drawInkWash(c, 700, 620, 700, 170, 'rgba(240,241,237,0.28)', 116, 8);
  // faint distant banyan pillars dissolving in mist (depth)
  const rng = mulberry32(117);
  for (const [px, pw] of [[180, 34], [410, 26], [1560, 30], [1760, 40]]) {
    const pg = c.createLinearGradient(px - pw, 0, px + pw, 0);
    pg.addColorStop(0, 'rgba(90,93,96,0)');
    pg.addColorStop(0.5, 'rgba(96,99,102,0.55)');
    pg.addColorStop(1, 'rgba(90,93,96,0)');
    c.fillStyle = pg; c.fillRect(px - pw, 180, pw * 2, 560);
    void rng;
  }
});

const farCanopyLayer = makeLayer((c) => {
  // mid-distance hanging roots + soft canopy fringe, greyer (behind main trunk)
  const rng = mulberry32(121);
  for (let i = 0; i < 30; i++) {
    const x = 120 + rng() * 1700, len = 260 + rng() * 380;
    hangingRoot(c, x, 90 + rng() * 90, len, 2.5 + rng() * 4, 130 + i, '#3A3C3F', 0.5);
  }
  // canopy fringe blobs along the very top
  for (let i = 0; i < 16; i++) {
    const x = rng() * (W + 200) - 100, y = -30 + rng() * 90, r = 90 + rng() * 160;
    drawInkWash(c, x, y, r, r * 0.55, 'rgba(24,26,28,0.30)', 150 + i, 7);
  }
});

const treeLayer = makeLayer((c) => {
  // ---- main branches: thick gnarled limbs bursting from the trunk crown ----
  const limb = (pts, w0, seed, col = INK) => {
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    let prev = null;
    pts.forEach((p, i) => {
      const u = i / Math.max(1, pts.length - 1);
      if (prev) line(c, [prev, p], col, Math.max(5, w0 * (1 - u * 0.72)), 0.96);
      prev = p;
    });
    c.restore();
    void seed;
  };
  limb([[1180, 300], [980, 180], [760, 95], [520, 30]], 74);
  limb([[1200, 290], [1420, 170], [1660, 90], [1910, 20]], 70);
  limb([[1175, 320], [1030, 215], [900, 130], [800, 60]], 44);
  limb([[1210, 315], [1350, 220], [1500, 140], [1620, 70]], 42);
  // pale moonlit rim along the top of the two great limbs
  rim(c, [[520, 26], [760, 90], [980, 174], [1178, 292]], 3.5, 0.32, 161);
  rim(c, [[1910, 16], [1660, 84], [1420, 164], [1202, 284]], 3.5, 0.32, 162);

  // ---- colossal gnarled trunk: pitch-black mass, flared buttress roots at the foot ----
  const trunkPts = [
    [905, 880], [925, 690], [985, 520], [1035, 380], [1085, 285],
    [1140, 235], [1230, 228], [1295, 280], [1335, 390], [1385, 530],
    [1435, 695], [1470, 880],
  ];
  painted(c, trunkPts, INK, {
    seed: 171,
    washes: ['rgba(84,87,90,0.26)', 'rgba(30,32,35,0.5)', 'rgba(120,123,126,0.13)'],
  });
  // bark fissure streaks (vertical dry-brush, inside the mass)
  for (const [bx, seed] of [[1010, 181], [1065, 182], [1125, 183], [1285, 184], [1345, 185], [1405, 186]]) {
    strokePath(c, [[bx, 300], [bx - 14, 470], [bx - 4, 640], [bx - 18, 800]],
      { color: '#2B2D30', width: 8, alpha: 0.75, seed, bristles: 7 });
  }
  for (const [bx, seed] of [[1040, 191], [1190, 192], [1315, 193]]) {
    strokePath(c, [[bx, 330], [bx + 8, 500], [bx - 2, 690], [bx + 10, 820]],
      { color: '#050607', width: 10, alpha: 0.8, seed, bristles: 8 });
  }
  barkHatch(c, 960, 250, 1440, 880, 195, 420, 0.09, 0.16);
  // knots / burls
  const krng = mulberry32(196);
  for (let i = 0; i < 9; i++) {
    const x = 1020 + krng() * 380, y = 320 + krng() * 420, r = 8 + krng() * 16;
    ellipse(c, x, y, r * 1.5, r, '#050607', 0.45);
  }
  // white rim down the moonlit left edge of the trunk (sky side light)
  rim(c, [[1085, 285], [1035, 380], [985, 520], [930, 690], [910, 860]], 4.5, 0.65, 211);
  rim(c, [[1140, 236], [1230, 230]], 4, 0.5, 212);

  // ---- buttress root fins gripping the ground ----
  const fin = (pts) => sil(c, pts, INK);
  fin([[950, 880], [900, 700], [845, 640], [905, 615], [1010, 650], [1040, 880]]);
  fin([[1405, 880], [1395, 690], [1455, 620], [1515, 645], [1445, 720], [1460, 880]]);
  fin([[1020, 880], [990, 765], [930, 715], [985, 695], [1075, 735], [1090, 880]]);
  fin([[1335, 880], [1355, 755], [1430, 705], [1475, 730], [1405, 785], [1400, 880]]);
  rim(c, [[905, 618], [900, 700]], 3.5, 0.5, 221);
  rim(c, [[1455, 622], [1398, 692]], 3.5, 0.5, 222);

  // ---- the root-gate: torn arch opening in the trunk foot, pitch interior ----
  c.save();
  c.beginPath();
  c.moveTo(1072, 792); c.lineTo(1078, 620);
  c.quadraticCurveTo(1082, 498, 1185, 492);
  c.quadraticCurveTo(1288, 498, 1292, 620);
  c.lineTo(1298, 792); c.closePath();
  c.clip();
  const gg = c.createLinearGradient(1072, 0, 1298, 0);
  gg.addColorStop(0, '#141517'); gg.addColorStop(0.5, '#232527'); gg.addColorStop(1, '#101112');
  c.fillStyle = gg; c.fillRect(1062, 482, 246, 320);
  // inner root ribs converging into the dark
  for (const [rx, bend] of [[1108, 22], [1148, 8], [1222, -8], [1262, -22]]) {
    line(c, [[rx, 500], [rx + bend, 640], [rx + bend * 1.4, 792]], '#060708', 13, 0.85);
  }
  // faint carved seal groove ring deep inside the gate (barely lit until the burst)
  c.save(); c.globalAlpha = 0.5;
  c.strokeStyle = '#3A3C3F'; c.lineWidth = 4;
  c.beginPath(); c.ellipse(GATE.x, GATE.y, 62, 74, 0, 0, Math.PI * 2); c.stroke();
  c.beginPath(); c.ellipse(GATE.x, GATE.y, 40, 48, 0, 0, Math.PI * 2); c.stroke();
  c.restore();
  c.restore();
  // gate rim: pale sky-light on the left root lip, black torn teeth on the right
  rim(c, [[1078, 620], [1084, 500], [1185, 494]], 4.5, 0.7, 231);
  line(c, [[1292, 500], [1296, 620], [1300, 780]], 'rgba(238,239,235,0.35)', 3.5);
  for (let i = 0; i < 5; i++) {
    const ty = 520 + i * 52;
    sil(c, [[1294, ty], [1318, ty + 12], [1296, ty + 26]], INK);
  }
  // roots arching over the gate like a brow
  strokePath(c, [[1040, 560], [1100, 480], [1185, 455], [1272, 480], [1330, 565]],
    { color: INK, width: 20, alpha: 0.95, seed: 241, bristles: 9 });
  rim(c, [[1100, 478], [1185, 452], [1272, 478]], 3, 0.5, 242);

  // ---- canopy: dense ink leaf masses crowning the limbs ----
  const crng = mulberry32(251);
  const cluster = (cx, cy, rw, rh, seed) => {
    const r2 = mulberry32(seed);
    for (let i = 0; i < 26; i++) {
      const x = cx + (r2() - 0.5) * rw * 2, y = cy + (r2() - 0.5) * rh * 2;
      const rx = 26 + r2() * 62, ry2 = rx * (0.45 + r2() * 0.3);
      const rot = (r2() - 0.5) * 0.9;
      ellipse(c, x, y, rx, ry2, '#101112', 0.82, rot);
    }
    for (let i = 0; i < 10; i++) {
      const x = cx + (r2() - 0.5) * rw * 1.7, y = cy - rh * (0.2 + r2() * 0.5);
      ellipse(c, x, y, 12 + r2() * 20, 7 + r2() * 10, '#2E3033', 0.4, (r2() - 0.5) * 0.8);
    }
  };
  cluster(560, 40, 330, 80, 261); cluster(1350, 30, 360, 85, 262);
  cluster(950, 65, 240, 65, 263); cluster(1700, 80, 260, 70, 264);
  cluster(300, 90, 220, 70, 265); cluster(760, 120, 150, 55, 266);
  cluster(1620, 150, 170, 60, 267); cluster(1180, 20, 260, 60, 268);
  void crng;
  // hanging leaf strands off the canopy fringe
  const lrng = mulberry32(271);
  for (let i = 0; i < 34; i++) {
    const x = lrng() * (W + 100) - 50, y = 60 + lrng() * 130, len = 40 + lrng() * 90;
    const xEnd = x + (lrng() - 0.5) * 30;
    line(c, [[x, y], [(x + xEnd) / 2, y + len * 0.6], [xEnd, y + len]], '#141518', 3 + lrng() * 3, 0.8);
    ellipse(c, xEnd, y + len, 5 + lrng() * 5, 3 + lrng() * 4, '#101112', 0.85, lrng() * 3);
  }

  // ---- cascading aerial roots from the limbs (the signature banyan rain) ----
  const arng = mulberry32(281);
  for (let i = 0; i < 38; i++) {
    const x = 180 + arng() * 1580;
    const y0 = 70 + arng() * 150;
    const len = 240 + arng() * 460;
    hangingRoot(c, x, y0, len, 2.5 + arng() * 5, 290 + i, '#101112', 0.8);
  }
  // pillar roots that have reached the ground and rooted (secondary crowns)
  for (const [x, wdt, seed] of [[430, 20, 331], [655, 15, 332], [840, 12, 333], [1520, 17, 334], [1705, 23, 335], [520, 11, 336]]) {
    const pts = hangingRoot(c, x, 110 + (seed % 60), 650, wdt, seed, INK, 0.96);
    const tip = pts[pts.length - 1];
    ellipse(c, tip[0], 808, wdt * 1.35, 8, INK, 0.65);
    rim(c, pts.slice(0, 4).map((p) => [p[0] - wdt * 0.34, p[1]]), 2.6, 0.5, seed + 9);
  }
});

const groundLayer = makeLayer((c) => {
  const horizon = 648;
  const g = c.createLinearGradient(0, horizon, 0, H + MY);
  g.addColorStop(0, '#9A9D9F'); g.addColorStop(0.45, '#6E7174'); g.addColorStop(1, '#33363A');
  c.fillStyle = g; c.fillRect(-MX, horizon, W + MX * 2, H + MY - horizon);
  c.save(); c.beginPath(); c.rect(-MX, horizon, W + MX * 2, H + MY - horizon); c.clip();
  // perspective fan lines toward the gate
  for (let x = -300; x <= W + 300; x += 165) {
    line(c, [[1185 + (x - 1185) * 0.14, horizon], [x, H + 60]], 'rgba(14,15,16,0.24)', 3);
  }
  barkHatch(c, -MX, horizon, W + MX, H + MY * 0.4, 341, 700, 0.08, 0.2);
  // bright mist eating the horizon line
  drawInkWash(c, 900, 655, 850, 80, 'rgba(240,241,237,0.34)', 342, 8);
  c.restore();
});

// ---------- camera ----------
let camFx = 960, camFy = 430, camSc = 1;
function camFor(f) {
  const cxp = lerp(W / 2, camFx, f), cyp = lerp(H / 2, camFy, f);
  const s = 1 + (camSc - 1) * f;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-cxp, -cyp);
}
function drawLayer(layer, f) {
  camFor(f);
  ctx.drawImage(layer, -MX, -MY);
  ctx.restore();
}

// ---------- foreground roots the camera flies past (live, parallax 1.3) ----------
function drawForegroundRoots(t, fly) {
  for (const r of fgRoots) {
    // fly-through: roots sweep outward past the lens as the camera pushes in
    const out = (r.x - W / 2) * 0.55 * fly;
    const x = r.x + out + Math.sin(t * 0.9 + r.ph) * r.sway;
    const wdt = r.w * (1 + fly * 0.9);
    const len = r.len * (1 + fly * 0.25);
    const lean = (r.x - W / 2) * -0.06 * fly;
    const pts = [
      [x, -30],
      [x + Math.sin(t * 0.7 + r.ph) * 14 + lean * 0.4, len * 0.35],
      [x + Math.sin(t * 0.55 + r.ph * 2) * 20 + lean, len * 0.7],
      [x + Math.sin(t * 0.8 + r.ph) * 12 + lean * 1.3, len],
    ];
    line(ctx, pts, '#070809', wdt, 0.97);
    // thin sky rim on the lens-facing edge
    const rimPts = pts.map((p) => [p[0] + r.rimSide * wdt * 0.36, p[1]]);
    line(ctx, rimPts, 'rgba(240,241,236,0.75)', Math.max(2, wdt * 0.13), 0.8);
    // a few leaf tufts clinging at the tips
    ellipse(ctx, pts[3][0], pts[3][1], wdt * 0.75, wdt * 0.4, '#070809', 0.9, 0.4);
  }
}

// ---------- Linh: tiny sumi-e silhouette, bob hair, tattered cloak ----------
// poseU: walk phase (legs scissor); raiseP 0..1 lifts the shell arm overhead.
function drawLinh(t, lx, groundY, walkPhase, walking, raiseP, charge) {
  const bob = walking ? Math.abs(Math.sin(walkPhase)) * 5 : Math.sin(t * 1.6) * 2;
  const stride = walking ? Math.sin(walkPhase) * 26 : 0;
  ctx.save();
  ctx.translate(lx, groundY - bob);
  const sc = 1.28;
  ctx.scale(sc, sc);
  // trailing tattered cloak (wind streams back-left)
  const cloakWave = Math.sin(t * 3.1) * 6;
  sil(ctx, [[-8, -118], [-52, -104 + cloakWave * 0.4], [-86, -70], [-96, -30 + cloakWave], [-72, -36], [-64, -8], [-44, -34], [-30, -6], [-14, -44], [-6, -84]]);
  strokePath(ctx, [[-16, -100], [-46, -64], [-58, -34]], { color: '#26282B', width: 6, alpha: 0.8, seed: 401, bristles: 6 });
  // legs under the robe hem: tapered trouser silhouettes scissoring (no tube limbs, cloth wedges)
  sil(ctx, [[-6, -52], [10 + stride, -26], [16 + stride, -2], [6 + stride * 0.8, 0], [-2, -24], [-10, -44]]);
  sil(ctx, [[-14, -50], [-20 - stride, -24], [-24 - stride, -2], [-14 - stride * 0.85, -1], [-8 - stride * 0.4, -26], [-8, -42]]);
  // robe torso mass, angular, torn hem teeth
  sil(ctx, [[-22, -8], [-20, -64], [-8, -116], [10, -130], [26, -118], [30, -66], [26, -10], [16, -18], [6, -8], [-4, -18], [-12, -8]]);
  strokePath(ctx, [[-8, -118], [-10, -64], [-6, -16]], { color: '#26282B', width: 6, alpha: 0.8, seed: 402, bristles: 6 });
  strokePath(ctx, [[14, -116], [16, -60], [12, -14]], { color: '#232527', width: 5, alpha: 0.8, seed: 403, bristles: 6 });
  rim(ctx, [[18, -124], [28, -76], [27, -18]], 2.6, 0.75, 404);
  // sash wedge hint
  sil(ctx, [[-20, -78], [28, -82], [28, -70], [-19, -66]], '#1E2022');
  // far arm trailing back (billowing sleeve wedge)
  sil(ctx, [[-14, -112], [-38, -96], [-54, -70], [-44, -64], [-22, -84], [-8, -98]]);
  // near arm: billowing sleeve rising to raise the shell (low at waist -> high overhead)
  const handX = lerp(28, 52, raiseP), handY = lerp(-72, -152, raiseP);
  const elbowX = lerp(20, 34, raiseP), elbowY = lerp(-96, -118, raiseP);
  sil(ctx, [[8, -122], [elbowX - 12, elbowY + 6], [handX - 8, handY + 16], [handX + 4, handY + 4], [elbowX + 12, elbowY - 4], [16, -104]]);
  // forearm + claw hand gripping the shell (silhouette)
  sil(ctx, [[handX - 4, handY + 12], [handX + 2, handY - 6], [handX + 12, handY - 8], [handX + 10, handY + 8], [handX + 2, handY + 14]]);
  rim(ctx, [[10, -124], [elbowX - 4, elbowY - 2], [handX - 2, handY + 10]], 2.4, 0.7, 405);
  // ---- head: windswept bob + shadowed rightward profile, face in black ----
  const hy = Math.sin(t * 1.4 + 1) * 1.6;
  ctx.save(); ctx.translate(0, hy);
  // bob hair mass streaming back-left
  sil(ctx, [[-26, -146], [-52, -140], [-66, -124], [-52, -112], [-62, -102], [-40, -104], [-28, -94], [-16, -104], [-12, -126], [-14, -142]]);
  for (let i = 0; i < 3; i++) {
    strokePath(ctx, [[-24 - i * 7, -140 - i * 3], [-46 - i * 7, -136 + Math.sin(t * 3 + i * 2) * 3], [-60 - i * 5, -126 - i * 4]],
      { color: INK, width: 3.6, alpha: 0.95, seed: 411 + i, bristles: 5 });
  }
  // face profile mass thrusting right (toward the gate), features lost in shadow
  sil(ctx, [[-16, -152], [0, -158], [12, -150], [14, -140], [24, -132], [22, -128], [15, -126], [17, -118], [10, -108], [-2, -106], [-12, -114], [-18, -130]]);
  rim(ctx, [[0, -156], [12, -148], [13, -139], [22, -131], [14, -124], [16, -114]], 2.2, 0.85, 415);
  rim(ctx, [[-8, -158], [2, -160]], 2, 0.6, 416);
  ctx.restore();
  ctx.restore();

  // ---- the tortoise shell, raised in the hand (drawn in world space at the hand) ----
  const sway = Math.sin(t * 1.6) * 2;
  const sx = lx + handX * 1.28 + 16, sy = groundY - bob + handY * 1.28 + sway * 0.3;
  ctx.save();
  ctx.translate(sx, sy - 8);
  ctx.rotate(lerp(0.5, -0.15, raiseP));
  ctx.scale(1.5, 1.5);
  // charge glow halo
  if (charge > 0.02) {
    const gr = ctx.createRadialGradient(0, 0, 2, 0, 0, 90 * (0.4 + charge));
    gr.addColorStop(0, `rgba(74,230,196,${0.55 * charge})`);
    gr.addColorStop(0.5, `rgba(16,176,144,${0.3 * charge})`);
    gr.addColorStop(1, 'rgba(16,176,144,0)');
    ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(0, 0, 90 * (0.4 + charge), 0, Math.PI * 2); ctx.fill();
  }
  // shell dome: dark scute mass with teal-lit segment grooves
  const dome = [[-30, 8], [-28, -8], [-12, -20], [8, -23], [24, -14], [31, 2], [26, 12], [4, 16], [-18, 14]];
  traceSmooth(ctx, dome); ctx.fillStyle = '#101112'; ctx.fill();
  ctx.save(); traceSmooth(ctx, dome); ctx.clip();
  ctx.strokeStyle = charge > 0.05 ? TEAL_B : '#3E4043';
  ctx.globalAlpha = 0.35 + charge * 0.6;
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(-13, -19); ctx.quadraticCurveTo(-8, 0, -11, 15);
  ctx.moveTo(11, -20); ctx.quadraticCurveTo(7, 0, 12, 14);
  ctx.moveTo(-27, -3); ctx.quadraticCurveTo(0, 3, 28, -3);
  ctx.stroke();
  ctx.restore();
  // rim-light along the dome crown (pale, or teal when charged)
  ctx.save();
  ctx.strokeStyle = charge > 0.05 ? TEAL_B : '#ECECE4';
  ctx.globalAlpha = 0.5 + charge * 0.5;
  ctx.lineWidth = 2.6; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(-26, -4); ctx.quadraticCurveTo(-2, -24, 26, -8); ctx.stroke();
  ctx.restore();
  ctx.restore();
  return { sx, sy };
}

// small teal scarf streaming from Linh's neck (signature accent, used sparingly)
function drawScarf(t, lx, groundY, raiseP) {
  const ax = lx - 8, ay = groundY - 166;
  const len = 128, dirX = -1, dirY = 0.22;
  const segs = 16; const top = [], bot = [];
  for (let i = 0; i <= segs; i++) {
    const u = i / segs;
    const wave = Math.sin(u * 6 - t * 6) * 13 * Math.pow(u, 0.8) + Math.cos(u * 10 - t * 8) * 4 * u;
    const lift = raiseP * -8 * u;
    const x = ax + dirX * u * len;
    const y = ay + dirY * u * len + wave + lift;
    const w = 13 * (1 - u * 0.66);
    top.push([x, y - w * 0.5]); bot.push([x, y + w * 0.5]);
  }
  ctx.save();
  ctx.fillStyle = TEAL_D; ctx.globalAlpha = 0.9;
  ctx.beginPath(); ctx.moveTo(top[0][0], top[0][1] + 2);
  top.forEach((p) => ctx.lineTo(p[0], p[1] + 2));
  for (let i = bot.length - 1; i >= 0; i--) ctx.lineTo(bot[i][0], bot[i][1] + 2);
  ctx.closePath(); ctx.fill();
  ctx.fillStyle = TEAL; ctx.globalAlpha = 0.95;
  ctx.beginPath(); ctx.moveTo(top[0][0], top[0][1]);
  top.forEach((p) => ctx.lineTo(p[0], p[1]));
  for (let i = bot.length - 1; i >= 0; i--) ctx.lineTo(bot[i][0], bot[i][1]);
  ctx.closePath(); ctx.fill();
  ctx.restore();
}

// ---------- leaf / feather shapes (finale sting swarm, ref #16) ----------
function drawLeafBit(c, size, feather, rot) {
  c.save(); c.rotate(rot);
  if (feather) {
    // long tapered feather: vane with notched trailing edge + centre stem
    sil(c, [[0, -52], [13, -30], [15, -2], [9, 26], [3, 48], [-2, 30], [-7, 2], [-6, -28]], INK);
    sil(c, [[-2, 30], [-10, 40], [-4, 52]], INK);
    line(c, [[0, -48], [1, 0], [2, 46]], '#2E3033', 2.4, 0.7);
    for (let i = 0; i < 4; i++) {
      const yy = -34 + i * 18;
      line(c, [[1, yy], [11, yy + 8]], '#2E3033', 1.6, 0.55);
      line(c, [[0, yy + 4], [-8, yy + 12]], '#2E3033', 1.6, 0.55);
    }
  } else {
    // pointed leaf with stem
    sil(c, [[0, -26], [11, -8], [9, 12], [0, 26], [-9, 12], [-11, -8]], INK);
    line(c, [[0, -24], [0, 30]], 'rgba(238,239,235,0.5)', 1.8, 0.6);
    line(c, [[0, 24], [-4, 34]], INK, 2.4, 0.9);
  }
  c.restore();
}

// ---------- seal burst from the root-gate ----------
function drawBurst(t, burstP, chargePulse) {
  if (burstP <= 0.01 && chargePulse <= 0.01) return;
  const gx = GATE.x, gy = GATE.y;
  const pulse = 0.8 + 0.2 * Math.sin(t * 6);
  ctx.save();
  // teal wash bloom behind the gate
  ctx.globalAlpha = Math.max(burstP, chargePulse * 0.5) * 0.9 * pulse;
  const bs = 620 * (0.35 + burstP * 0.9);
  ctx.drawImage(tealWash, gx - bs / 2, gy - bs / 2, bs, bs);
  ctx.globalAlpha = 1;
  drawInkWash(ctx, gx, gy, 240 * burstP + 60, 190 * burstP + 50, `rgba(16,176,144,${0.34 * burstP * pulse})`, 501, 8);
  // blinding core flash (white-teal, decays fast after eruption)
  const flash = burstP * Math.exp(-Math.max(0, t - 3.0) * 2.2);
  if (flash > 0.02) {
    const fr = 300 * (0.4 + burstP) * flash + 60;
    const fg = ctx.createRadialGradient(gx, gy, 4, gx, gy, fr);
    fg.addColorStop(0, `rgba(240,255,251,${0.85 * flash})`);
    fg.addColorStop(0.35, `rgba(74,230,196,${0.5 * flash})`);
    fg.addColorStop(1, 'rgba(16,176,144,0)');
    ctx.fillStyle = fg; ctx.beginPath(); ctx.arc(gx, gy, fr, 0, Math.PI * 2); ctx.fill();
  }
  // light rays fanning from the gate
  ctx.save();
  ctx.globalAlpha = floorAlpha(burstP) * 0.16;
  ctx.fillStyle = TEAL;
  for (let i = 0; i < 9; i++) {
    const a = (i / 9) * Math.PI * 2 + 0.3;
    const rr = 520 * (0.4 + burstP * 0.8);
    ctx.save(); ctx.translate(gx, gy); ctx.rotate(a);
    ctx.beginPath(); ctx.moveTo(60, -9); ctx.lineTo(rr, 0); ctx.lineTo(60, 9); ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  ctx.restore();
  // expanding seal rings
  for (const [delay, lw] of [[0, 7], [0.18, 5], [0.38, 3.5]]) {
    const rp = ss(3.0 + delay, 4.3 + delay * 2, t);
    if (rp <= 0.01) continue;
    const r = 60 + rp * 560;
    ctx.save();
    ctx.globalAlpha = (1 - rp) * 0.85 * burstP;
    ctx.strokeStyle = TEAL; ctx.lineWidth = lw;
    ctx.beginPath(); ctx.ellipse(gx, gy, r * 1.12, r * 0.88, -0.08, 0, Math.PI * 2); ctx.stroke();
    ctx.strokeStyle = TEAL_B; ctx.lineWidth = Math.max(1.5, lw * 0.4);
    ctx.beginPath(); ctx.ellipse(gx, gy, r * 1.12, r * 0.88, -0.08, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
  }
  // rotating seal-glyph ring hugging the gate mouth
  if (burstP > 0.02) {
    ctx.save();
    ctx.translate(gx, gy);
    ctx.rotate(t * 0.7);
    ctx.globalAlpha = burstP * 0.9;
    for (let i = 0; i < 24; i++) {
      const a = (i / 24) * Math.PI * 2;
      const rr = 128 + (i % 2) * 16;
      ctx.save(); ctx.rotate(a); ctx.translate(rr, 0);
      ctx.fillStyle = i % 3 ? TEAL : TEAL_B;
      ctx.fillRect(-4, -11, 8, 22);
      ctx.restore();
    }
    ctx.restore();
  }
  // radial teal ink slashes tearing out of the gate
  for (const s of burstSlashes) {
    const local = clamp((burstP - 0.05) / 0.45, 0, 1);
    if (local <= 0.02) continue;
    const seg = s.pts.slice(0, Math.max(2, Math.floor(s.pts.length * local)));
    strokePath(ctx, seg, { color: s.bright ? TEAL_B : TEAL, width: s.w, alpha: 0.9 * pulse * ss(0, 0.3, local), seed: s.seed, bristles: 8 });
    strokePath(ctx, seg, { color: TEAL_D, width: s.w * 0.4, alpha: 0.5 * pulse * ss(0, 0.3, local), seed: s.seed + 1, bristles: 6 });
  }
  // sparks streaming outward
  const since = Math.max(0, t - 3.0);
  for (const sp of burstSparks) {
    const d = sp.dist * clamp(since * sp.sp * 1.4, 0, 1.25);
    if (d < 30) continue;
    const fade = clamp(1 - d / (sp.dist * 1.3), 0, 1) * burstP;
    if (fade <= 0.02) continue;
    const x = gx + Math.cos(sp.a) * d, y = gy + Math.sin(sp.a) * d * 0.86;
    ctx.save(); ctx.globalAlpha = fade;
    ctx.strokeStyle = TEAL_B; ctx.lineWidth = sp.w; ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + Math.cos(sp.a) * sp.len, y + Math.sin(sp.a) * sp.len * 0.86);
    ctx.stroke();
    ctx.fillStyle = '#EFFFF9';
    ctx.beginPath(); ctx.arc(x, y, sp.r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  // teal splatter fringe
  drawSplatter(ctx, gx, gy, { radius: 300, count: Math.max(3, Math.floor(52 * burstP)), color: TEAL, alpha: 0.85 * pulse, seed: 511 });
  drawSplatter(ctx, gx, gy, { radius: 190, count: Math.max(2, Math.floor(28 * burstP)), color: TEAL_B, alpha: 0.8 * pulse, seed: 512 });
  ctx.restore();
}
function floorAlpha(b) { return clamp(b, 0, 1); }

// charged gate rim (teal light leaking from the seal before it erupts)
function drawGateGlow(t, charge, burstP) {
  const a = Math.max(charge * (0.55 + 0.3 * Math.sin(t * 7)), burstP * 0.9);
  if (a <= 0.02) return;
  ctx.save();
  ctx.globalAlpha = a;
  ctx.strokeStyle = TEAL_B; ctx.lineWidth = 5; ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(1079, 705); ctx.lineTo(1084, 525);
  ctx.quadraticCurveTo(1092, 498, 1185, 494);
  ctx.quadraticCurveTo(1278, 498, 1287, 525);
  ctx.lineTo(1293, 705);
  ctx.stroke();
  ctx.strokeStyle = TEAL; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.ellipse(GATE.x, GATE.y + 6, 58, 70, 0, 0, Math.PI * 2); ctx.stroke();
  ctx.restore();
}

// ---------- calligraphy place card (dark ink on pale sky, teal seal) ----------
function drawPlaceCard(t) {
  const pIn = ss(0.9, 1.9, t), pOut = 1 - ss(4.35, 4.7, t);
  const p = Math.min(pIn, pOut);
  if (p <= 0.01) return;
  const e = easeOutCubic(p);
  ctx.save();
  ctx.globalAlpha = e;
  ctx.translate(215, 205 + (1 - e) * 16);
  ctx.font = 'italic 700 64px "Times New Roman", Georgia, serif';
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.shadowColor = 'rgba(250,250,246,0.55)'; ctx.shadowBlur = 12;
  ctx.fillStyle = '#151619';
  ctx.fillText('Cây Đa', 0, 0);
  ctx.font = 'italic 700 44px "Times New Roman", Georgia, serif';
  ctx.fillText('nơi phong ấn', 2, 52);
  ctx.shadowBlur = 0;
  // teal seal stamp beside the card
  ctx.fillStyle = TEAL;
  ctx.fillRect(342, 6, 24, 52);
  ctx.strokeStyle = 'rgba(255,255,255,0.5)'; ctx.lineWidth = 1.2;
  ctx.strokeRect(344, 8, 20, 48);
  ctx.fillStyle = '#f4f4f2';
  ctx.font = '700 10px Georgia, serif';
  ctx.textAlign = 'center';
  'ẤN'.split('').forEach((ch, i) => ctx.fillText(ch, 354, 24 + i * 12));
  ctx.restore();
}

// ---------- finale sting: slashes + swirling black leaves/feathers ----------
function drawSting(t) {
  const since = t - 4.7;
  if (since < 0) return;
  const p = clamp(since / 0.8, 0, 1);
  const slam = ss(4.7, 4.92, t);
  ctx.save();
  // sharp diagonal slashes tearing across (teal / crimson / black ink)
  const slashDefs = [
    { pts: [[240, 180], [860, 330], [1500, 470], [1960, 560]], col: TEAL, w: 34, seed: 601 },
    { pts: [[330, 690], [900, 520], [1480, 360], [1980, 250]], col: CRIMSON_B, w: 27, seed: 602 },
    { pts: [[150, 520], [760, 430], [1400, 330], [1900, 230]], col: INK, w: 21, seed: 603 },
  ];
  for (const s of slashDefs) {
    const seg = s.pts.slice(0, Math.max(2, Math.floor(s.pts.length * slam)));
    line(ctx, seg, s.col, s.w * 0.5, 0.9);
    strokePath(ctx, seg, { color: s.col, w: s.w, alpha: 0.95, seed: s.seed, bristles: 9 });
  }
  // swirling black leaves / feathers spiralling out from the burst centre
  const cxp = GATE.x, cyp = GATE.y - 120;
  for (const b of stingBits) {
    const ee = easeOutCubic(p);
    const ang = b.a0 + p * b.spin * 1.6;
    const rr = lerp(b.r0, b.r1, ee);
    const x = cxp + Math.cos(ang) * rr * 1.35 + b.drift * p;
    const y = cyp + Math.sin(ang) * rr * 0.78 - p * 90;
    const alpha = (1 - ss(5.05, 5.45, t) * 0.85) * ss(4.7, 4.85, t);
    if (alpha <= 0.02 || x < -220 || x > W + 220 || y < -220 || y > H + 220) continue;
    ctx.save();
    ctx.translate(x, y);
    ctx.globalAlpha = alpha;
    const sz = b.sc * (0.55 + p * 1.35);
    ctx.scale(sz, sz);
    drawLeafBit(ctx, 1, b.feather, b.rot + p * b.spin * 2.2);
    ctx.restore();
  }
  // one great feather sweeping close across the lens (ref #16 scale cue)
  const bu = clamp(since / 0.75, 0, 1);
  const bx = lerp(2100, -260, easeOutCubic(bu));
  const by = 300 + Math.sin(bu * 5.5) * 70 - bu * 130;
  ctx.save();
  ctx.translate(bx, by); ctx.rotate(-0.5 + bu * 0.7);
  ctx.scale(2.6, 2.6);
  ctx.globalAlpha = ss(4.7, 4.9, t) * (1 - ss(5.1, 5.45, t));
  drawLeafBit(ctx, 1, true, 0);
  ctx.restore();
  ctx.restore();
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 5.5);
  // camera: fly-through push-in toward the gate, surge on the burst, punch on the sting
  const fly = easeInOutCubic(clamp(tt / 3.2, 0, 1));
  const surge = ss(3.0, 3.45, tt) * 0.16;
  const stingPunch = ss(4.7, 4.95, tt) * 0.13;
  camSc = 1 + fly * 0.16 + surge + stingPunch;
  camFx = lerp(880, GATE.x, fly) + surge * 220;
  camFy = lerp(400, GATE.y - 60, fly) + surge * 160;

  const walkU = ss(0.15, 2.3, tt);
  const lx = lerp(600, 1035, easeInOutCubic(walkU));
  const groundY = lerp(742, 738, walkU);
  const walking = tt < 2.3 ? 1 : 0;
  const walkPhase = tt * 5.2;
  const raiseP = ss(1.9, 2.9, tt);
  const charge = ss(2.1, 3.0, tt);
  const burstP = ss(3.0, 3.6, tt);
  const bleed = clamp(1 - tt / 0.4, 0, 1);

  ctx.fillStyle = '#C9CCCE'; ctx.fillRect(0, 0, W, H);
  drawLayer(skyLayer, 0.3);
  drawLayer(farCanopyLayer, 0.55);
  drawLayer(groundLayer, 0.82);
  drawLayer(treeLayer, 0.92);

  // bright mist bank glowing behind Linh / gate (value separation)
  camFor(0.95);
  ctx.save(); ctx.globalAlpha = 0.55;
  ctx.drawImage(mistLight, 620, 360, 1100, 400);
  ctx.restore();
  ctx.restore();

  // Linh + scarf + shell (parallax 1.0)
  camFor(1.0);
  // contact shadow under her feet
  ellipse(ctx, lx + 4, groundY + 8, 62, 11, 'rgba(8,9,10,0.55)', 1);
  drawScarf(tt, lx, groundY, raiseP);
  // bright mist halo behind her body: pitch silhouette reads against the black trunk
  ctx.save(); ctx.globalAlpha = 0.8;
  ctx.drawImage(mistLight, lx - 230, groundY - 310, 460, 360);
  ctx.restore();
  drawLinh(tt, lx, groundY, walkPhase, walking, raiseP, charge);
  // charge motes spiralling from the shell toward the gate seal
  if (charge > 0.03) {
    for (const m of chargeMotes) {
      const u = fract(m.ph * 0.13 + tt * 0.14 * m.sp);
      const ang = m.a0 + tt * 1.2;
      const rr = lerp(m.r0, 78, u);
      const x = lerp(GATE.x + Math.cos(ang) * m.r0 * 0.4, GATE.x, u) + Math.cos(ang) * rr * 0.5;
      const y = lerp(GATE.y - 130 + Math.sin(ang) * 60, GATE.y, u) + Math.sin(ang) * rr * 0.34;
      ctx.save();
      ctx.globalAlpha = charge * (1 - u) * 0.9;
      ctx.fillStyle = TEAL_B;
      ctx.beginPath(); ctx.arc(x, y, m.r, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    }
  }
  ctx.restore();

  // gate glow + burst (in front of Linh, bursting toward camera)
  camFor(1.02);
  drawGateGlow(tt, charge, burstP);
  drawBurst(tt, burstP, charge);
  ctx.restore();

  // drifting falling leaves through the whole shot (dark on pale)
  camFor(1.08);
  for (const lf of fallingLeaves) {
    const yy = lf.y0 + ((tt * lf.sp + lf.ph * 60) % (H + 120)) - 60;
    const xx = lf.x + Math.sin(tt * 0.9 + lf.ph) * 36;
    ctx.save();
    ctx.translate(xx, yy);
    ctx.scale(lf.sc, lf.sc);
    ctx.globalAlpha = 0.5;
    drawLeafBit(ctx, 1, false, lf.rot + tt * 0.8);
    ctx.restore();
  }
  ctx.restore();

  // foreground roots flying past the lens + low mist
  camFor(1.3);
  drawForegroundRoots(tt, fly);
  for (const m of mistsLow) {
    const x = m.x + Math.sin(tt * 0.18 * m.sp * 0.1 + m.ph) * 70;
    ctx.save(); ctx.globalAlpha = m.a * 0.5;
    ctx.drawImage(mistLight, x - m.w / 2, m.y - 55, m.w, m.w * 0.3);
    ctx.restore();
  }
  ctx.restore();

  // opening ink-bleed (first 0.4s)
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(9,10,11,${bleed * 0.5})`; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.globalAlpha = bleed * 0.4;
    ctx.drawImage(mistDark, 300, 200, 1300, 430); ctx.restore();
  }

  // finale sting (screen space: slashes + feather swarm slam across everything)
  drawSting(tt);

  // slam to pitch black
  const black = ss(4.98, 5.36, tt);
  if (black > 0.01) {
    ctx.fillStyle = `rgba(2,2,3,${black})`; ctx.fillRect(0, 0, W, H);
  }

  drawInkVignette(ctx, W, H, 0.3);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.13;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();

  drawPlaceCard(tt);
};

window.renderAt(0);
window.SHOT_READY = true;
