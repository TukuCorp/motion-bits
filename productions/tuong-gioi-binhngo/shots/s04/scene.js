// bn-s04 "Mâm Lễ Rơi Xuống Hồ" — Bình Ngô thủy mặc, 1920x824, 6.0s, 24fps.
// Beat 1 (0-2.5s): ancestral altar foreground — crimson incense embers glow, the bowl
// cracks then shatters in slow-mo (shards, flying embers, ink/crimson splatter, smoke).
// Beat 2 (2.5-6.0s): camera tilt-pans right/down across the misty lake shore as Linh's
// pitch-black silhouette tips backward off her rock, plunges into mirror-black water,
// and white+teal (#10B090) portal ripples expand across the frame.
// Value key (pilot rules): HIGH-KEY pale silver-mist sky (#B8BCBE-#E6E7E4), pitch-black
// #0B0C0D sumi-e silhouettes with thin white rim-lights, NO cartoon faces/eyes/tube arms.
// Accent discipline: crimson (#8B1212/#C21E1E) beat 1 -> teal beat 2, rest monochrome.
// Deterministic: everything seeded at init (mulberry32); renderAt(t) pure function of t.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic, easeOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush, drawSplatter,
  drawCalligraphyCard, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const CRIMSON = '#8B1212', CRIMSON_B = '#C21E1E', CRIMSON_D = '#4A0808';
const TEAL = '#10B090', TEAL_B = '#4AE6C4', TEAL_D = '#0B6E5B';
const INK = '#0B0C0D';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

// ---------- path helpers ----------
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
function rim(c, pts, width = 3.5, alpha = 0.75, seed = 5) {
  strokePath(c, pts, { color: '#ECECE4', width, alpha, seed, bristles: 7 });
}
function lineSeg(c, pts, color, width, alpha = 1) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke(); c.restore();
}
function ellipse(c, x, y, rx, ry, fill, alpha = 1, rot = 0) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill(); c.restore();
}

// ---------- sprites (edge-masked puffs) ----------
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
const paperTex = createPaperTexture(W, H, 104);

// ---------- precomputed deterministic detail ----------
const SHATTER_T = 1.05;
const BOWL = { x: 500, y: 442, rx: 130, ryBody: 126 };
const TABLE_TOP = 578;
const SPLASH = { x: 2285, y: 702 };
const IMPACT_T = 4.25;
const LINH_FEET = { x: 1905, y: 656 };

const rngInit = mulberry32(20261207);
// far ridge pts (world, for parallax layer)
const ridgeFar = [], ridgeNear = [];
{
  const rng = mulberry32(601);
  for (let i = 0; i <= 55; i++) {
    const x = -300 + i * 62;
    ridgeFar.push([x, 402 - (Math.sin(i * 0.62 + 0.5) * 0.5 + 0.5) * 88 - rng() * 46]);
    ridgeNear.push([x, 454 - (Math.sin(i * 0.43 + 2.1) * 0.5 + 0.5) * 52 - rng() * 30]);
  }
}
// water reflection streaks
const waterStreaks = [];
{
  const rng = mulberry32(602);
  for (let i = 0; i < 150; i++) {
    waterStreaks.push({ x: rng() * 2900 - 200, y: 445 + rng() * 345, len: 22 + rng() * 130, a: 0.05 + rng() * 0.22, w: 1 + rng() * 2.6, ph: rng() * 7, teal: rng() > 0.9 });
  }
}
// mist bands over water + high mist
const mists = [];
{
  const rng = mulberry32(603);
  for (let i = 0; i < 11; i++) mists.push({ x: rng() * 2900, y: 395 + rng() * 300, w: 420 + rng() * 460, a: 0.35 + rng() * 0.35, ph: rng() * 7, sp: 3 + rng() * 7, dark: rng() > 0.7, fore: i > 7 });
}
// reeds at rock waterlines
const reeds = [];
{
  const rng = mulberry32(604);
  const clumps = [905, 985, 1645, 1705];
  for (const cx of clumps) {
    for (let i = 0; i < 5; i++) {
      reeds.push({ x: cx + (rng() - 0.5) * 60, y: 700 + rng() * 40, h: 68 + rng() * 82, lean: (rng() - 0.5) * 40, ph: rng() * 7, head: rng() > 0.6 });
    }
  }
}
// incense sticks
const sticks = [];
{
  const leans = [-0.20, -0.11, -0.03, 0.06, 0.15];
  const lens = [148, 176, 192, 168, 142];
  leans.forEach((lean, i) => sticks.push({ lean, len: lens[i], fallDir: i < 2 ? -1 : 1, ph: i * 1.7 }));
}
// bowl coals
const coals = [];
{
  const rng = mulberry32(605);
  for (let i = 0; i < 16; i++) {
    coals.push({ x: (rng() - 0.5) * 160, y: (rng() - 0.5) * 12, r: 1.6 + rng() * 2.4, ph: rng() * 7 });
  }
}
// cracks on the bowl (local pts, rim -> body)
const cracks = [
  [[-82, 2], [-74, 32], [-84, 62], [-68, 90]],
  [[20, 2], [26, 34], [17, 66], [27, 94]],
  [[78, 2], [70, 32], [80, 62], [64, 86]],
  [[-20, 2], [-15, 36], [-24, 70], [-13, 98]],
];
// flying embers (slow-mo eruption from the bowl)
const embers = [];
{
  const rng = mulberry32(606);
  for (let i = 0; i < 52; i++) {
    const a = -Math.PI / 2 + (rng() - 0.5) * 1.9;
    const sp = 110 + rng() * 290;
    embers.push({ x: BOWL.x + (rng() - 0.5) * 180, y: BOWL.y - 6, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, r: 1.6 + rng() * 3.6, delay: rng() * 0.16, trail: 0.5 + rng() * 0.9 });
  }
}
// bowl shards
const shards = [];
{
  const rng = mulberry32(607);
  for (let i = 0; i < 18; i++) {
    const a = (rng() < 0.5 ? Math.PI : 0) + (rng() - 0.5) * 1.5;
    const sp = 90 + rng() * 260;
    const s = 12 + rng() * 30;
    shards.push({
      x: BOWL.x + (rng() - 0.5) * 240, y: BOWL.y + rng() * 55,
      vx: Math.cos(a) * sp, vy: -(60 + rng() * 230),
      rot: rng() * 6.3, spin: (rng() - 0.5) * 7, delay: rng() * 0.1,
      pts: [[-s, 0], [s * 0.7, -s * 0.4], [s * 0.4, s * 0.55], [-s * 0.5, s * 0.35]],
    });
  }
}
// ink + crimson droplets in slow-mo arcs
const droplets = [];
{
  const rng = mulberry32(608);
  for (let i = 0; i < 80; i++) {
    const a = rng() * Math.PI * 2;
    const sp = 70 + Math.pow(rng(), 0.7) * 310;
    droplets.push({ x: BOWL.x, y: BOWL.y + 10, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 70, r: 1.5 + rng() * 5.5, crim: rng() > 0.42, delay: rng() * 0.14 });
  }
}
// smoke puffs bursting from the shattered bowl
const smokes = [];
{
  const rng = mulberry32(609);
  for (let i = 0; i < 10; i++) smokes.push({ x: BOWL.x + (rng() - 0.5) * 200, y: BOWL.y - rng() * 30, vx: (rng() - 0.5) * 120, vy: -(50 + rng() * 110), delay: rng() * 0.25 });
}
// splash droplets (at impact)
const splashDrops = [];
{
  const rng = mulberry32(610);
  for (let i = 0; i < 46; i++) {
    const a = -Math.PI / 2 + (rng() - 0.5) * 2.2;
    const sp = 140 + rng() * 380;
    splashDrops.push({ vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, r: 1.6 + rng() * 4.2, teal: rng() > 0.55, delay: rng() * 0.08 });
  }
}
// splash crown spikes
const crownSpikes = [];
{
  const rng = mulberry32(611);
  for (let i = 0; i < 9; i++) crownSpikes.push({ dx: (i - 4) * 26 + (rng() - 0.5) * 12, h: 40 + rng() * 85, lean: (rng() - 0.5) * 0.8, teal: i % 2 === 0 });
}
// distant islet silhouettes in the water
const islets = [
  { x: 1180, w: 230, h: 34 }, { x: 1500, w: 150, h: 24 }, { x: 2620, w: 280, h: 40 },
];
// tiny distant birds
const birds = [];
{
  const rng = mulberry32(612);
  for (let i = 0; i < 6; i++) birds.push({ x: rng() * 2600, y: 130 + rng() * 130, s: 8 + rng() * 8, ph: rng() * 7 });
}

// ---------- camera ----------
let CAM = { panX: 0, panY: 0, zoom: 1.08, panP: 0 };
function cam(factor) {
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(CAM.zoom, CAM.zoom);
  ctx.translate(-W / 2 - CAM.panX * factor, -H / 2 - CAM.panY * factor);
}
function camEnd() { ctx.restore(); }

// ---------- sky / far shore (parallax 0.30) ----------
function drawFar(t) {
  // HIGH-KEY pale silver-mist sky
  const g = ctx.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#B8BCBE'); g.addColorStop(0.45, '#CFD1CF'); g.addColorStop(0.78, '#DFE0DB'); g.addColorStop(1, '#E6E7E4');
  ctx.fillStyle = g; ctx.fillRect(-400, -200, W + 800, H + 400);
  cam(0.30);
  // dark storm-cloud bank across the top, drifting almost imperceptibly
  const drift = Math.sin(t * 0.1) * 14;
  drawInkWash(ctx, 380 + drift, 36, 430, 105, 'rgba(42,44,47,0.20)', 11, 9);
  drawInkWash(ctx, 1400 + drift, 26, 470, 100, 'rgba(42,44,47,0.18)', 12, 9);
  drawInkWash(ctx, 880 - drift, 118, 420, 80, 'rgba(52,54,57,0.14)', 13, 8);
  drawInkWash(ctx, 2100, 140, 400, 85, 'rgba(60,62,65,0.12)', 14, 8);
  // pale moon, dimmed by mist, upper area (visible in beat 1, exits slowly)
  const mx = 1560, my = 118, mr = 76;
  const halo = ctx.createRadialGradient(mx, my, mr * 0.6, mx, my, mr * 1.9);
  halo.addColorStop(0, 'rgba(250,250,246,0.42)'); halo.addColorStop(1, 'rgba(250,250,246,0)');
  ctx.fillStyle = halo; ctx.fillRect(mx - mr * 2, my - mr * 2, mr * 4, mr * 4);
  ctx.save();
  ctx.beginPath(); ctx.arc(mx, my, mr, 0, Math.PI * 2); ctx.clip();
  const mg = ctx.createLinearGradient(mx - mr, my - mr, mx + mr, my + mr);
  mg.addColorStop(0, '#F2F0E8'); mg.addColorStop(0.7, '#E2E0D4'); mg.addColorStop(1, '#C9C6B8');
  ctx.fillStyle = mg; ctx.fillRect(mx - mr, my - mr, mr * 2, mr * 2);
  drawInkWash(ctx, mx - 16, my - 34, 150, 26, 'rgba(52,54,57,0.16)', 19, 6);
  ctx.restore();
  ctx.save(); ctx.strokeStyle = 'rgba(90,92,94,0.32)'; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.arc(mx, my, mr, Math.PI * 0.8, Math.PI * 1.65); ctx.stroke(); ctx.restore();
  // far mountain ridges dissolving into mist
  const ridge = (pts, baseY, topCol, botCol) => {
    ctx.beginPath();
    ctx.moveTo(-400, 560);
    ctx.lineTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length - 1; i++) {
      const mid = [(pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2];
      ctx.quadraticCurveTo(pts[i][0], pts[i][1], mid[0], mid[1]);
    }
    ctx.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);
    ctx.lineTo(3000, 560); ctx.closePath();
    const rg = ctx.createLinearGradient(0, 260, 0, baseY + 40);
    rg.addColorStop(0, topCol); rg.addColorStop(1, botCol);
    ctx.fillStyle = rg; ctx.fill();
  };
  ridge(ridgeFar, 430, 'rgba(84,86,89,0.55)', 'rgba(214,216,212,0.55)');
  ridge(ridgeNear, 470, 'rgba(52,54,57,0.72)', 'rgba(196,198,195,0.62)');
  // (ridges stay smooth mist-washed masses; texture comes from the mist sprites)
  // birds
  ctx.save(); ctx.strokeStyle = 'rgba(24,25,27,0.5)'; ctx.lineWidth = 2; ctx.lineCap = 'round';
  for (const b of birds) {
    const flap = Math.sin(t * 2.2 + b.ph) * b.s * 0.4;
    const bx = b.x + Math.sin(t * 0.16 + b.ph) * 22;
    ctx.beginPath();
    ctx.moveTo(bx - b.s, b.y + flap * 0.4);
    ctx.quadraticCurveTo(bx - b.s * 0.3, b.y - b.s * 0.5 - flap * 0.5, bx, b.y);
    ctx.quadraticCurveTo(bx + b.s * 0.3, b.y - b.s * 0.5 - flap * 0.5, bx + b.s, b.y + flap * 0.4);
    ctx.stroke();
  }
  ctx.restore();
  camEnd();
}

// ---------- water base (screen space) + world streaks ----------
function drawWater(t) {
  const horizon = 438 - CAM.panY * 0.35;
  const g = ctx.createLinearGradient(0, horizon, 0, H);
  g.addColorStop(0, '#8B8F91'); g.addColorStop(0.10, '#5C6063'); g.addColorStop(0.26, '#33363A'); g.addColorStop(0.52, '#16181B'); g.addColorStop(1, '#0A0B0C');
  ctx.fillStyle = g; ctx.fillRect(0, horizon, W, H - horizon);
  // pale sky reflection band right under the horizon (mirror-water read)
  const rg = ctx.createLinearGradient(0, horizon, 0, horizon + 130);
  rg.addColorStop(0, 'rgba(232,233,228,0.26)'); rg.addColorStop(1, 'rgba(232,233,228,0)');
  ctx.fillStyle = rg; ctx.fillRect(0, horizon, W, 130);
  cam(0.72);
  ctx.save(); ctx.lineCap = 'round';
  for (const s of waterStreaks) {
    const x = s.x + Math.sin(t * 0.45 + s.ph) * 9;
    ctx.globalAlpha = s.a * (0.75 + 0.25 * Math.sin(t * 0.8 + s.ph * 2));
    ctx.strokeStyle = s.teal ? TEAL_B : '#E8EAE4';
    ctx.lineWidth = s.w;
    ctx.beginPath(); ctx.moveTo(x, s.y); ctx.lineTo(x + s.len, s.y + Math.sin(s.ph) * 2); ctx.stroke();
  }
  ctx.restore();
  // distant islets
  for (const isl of islets) {
    sil(ctx, [[isl.x - isl.w / 2, 486], [isl.x - isl.w * 0.3, 486 - isl.h * 0.5], [isl.x - isl.w * 0.05, 486 - isl.h * 0.62], [isl.x + isl.w * 0.22, 486 - isl.h * 0.38], [isl.x + isl.w / 2, 486]], 'rgba(28,30,33,0.85)');
  }
  camEnd();
}

// ---------- foreground rocks + reeds ----------
function drawRocks() {
  // left promontory under the altar shrine
  sil(ctx, [[-260, 900], [-140, 712], [60, 672], [330, 662], [620, 678], [800, 706], [940, 790], [1020, 900]]);
  // right spit under Linh
  sil(ctx, [[1620, 900], [1680, 722], [1780, 664], [1985, 654], [2105, 686], [2180, 780], [2210, 900]]);
  // rock shading: dry-brush hatching + pale top rim so the masses read against black water
  strokePath(ctx, [[-60, 730], [220, 700], [520, 706], [760, 742]], { color: '#34373B', width: 13, alpha: 0.45, seed: 701, bristles: 8 });
  strokePath(ctx, [[60, 800], [320, 772], [640, 796]], { color: '#26292D', width: 11, alpha: 0.5, seed: 702, bristles: 8 });
  strokePath(ctx, [[1720, 726], [1880, 692], [2040, 706], [2140, 760]], { color: '#34373B', width: 13, alpha: 0.45, seed: 703, bristles: 8 });
  strokePath(ctx, [[1780, 806], [1980, 786], [2140, 826]], { color: '#26292D', width: 11, alpha: 0.5, seed: 704, bristles: 8 });
  rim(ctx, [[40, 682], [330, 666], [640, 686], [800, 712]], 3.5, 0.32, 705);
  rim(ctx, [[1760, 676], [1985, 660], [2095, 692]], 3.5, 0.32, 706);
}
function drawReeds(t) {
  ctx.save(); ctx.lineCap = 'round';
  for (const r of reeds) {
    const sway = Math.sin(t * 1.25 + r.ph) * (10 + r.h * 0.06);
    const tipX = r.x + r.lean + sway, tipY = r.y - r.h;
    ctx.strokeStyle = INK; ctx.lineWidth = 4.6;
    ctx.beginPath(); ctx.moveTo(r.x, r.y);
    ctx.quadraticCurveTo(r.x + r.lean * 0.4 + sway * 0.3, r.y - r.h * 0.6, tipX, tipY);
    ctx.stroke();
    ctx.strokeStyle = 'rgba(236,237,231,0.5)'; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.moveTo(r.x - 2, r.y - 4);
    ctx.quadraticCurveTo(r.x + r.lean * 0.4 - 2 + sway * 0.3, r.y - r.h * 0.6, tipX - 2, tipY + 6);
    ctx.stroke();
    if (r.head) ellipse(ctx, tipX, tipY - 2, 2.6, 6, INK, 1, r.lean * 0.01);
  }
  ctx.restore();
}

// ---------- altar: tablets + table (static masses, drawn under the bowl) ----------
function drawAltarBack(t) {
  const cx = BOWL.x;
  // ancestral tablets behind the bowl: tall central plaque + two flanking, pale glyph strokes
  const tablet = (x, topY, wBadge, seed) => {
    const top = topY, bot = TABLE_TOP - 6, hw = wBadge / 2;
    // rectangular plaque with chamfered crown corners, darker than the sky behind it
    sil(ctx, [[x - hw, bot - 24], [x - hw, top + 16], [x - hw * 0.8, top], [x + hw * 0.8, top], [x + hw, top + 16], [x + hw, bot - 24]], '#26282B');
    ctx.save(); ctx.strokeStyle = 'rgba(238,239,235,0.7)'; ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(x - hw, bot - 26); ctx.lineTo(x - hw, top + 16); ctx.lineTo(x - hw * 0.8, top); ctx.lineTo(x + hw * 0.8, top); ctx.lineTo(x + hw, top + 16); ctx.lineTo(x + hw, bot - 26);
    ctx.stroke(); ctx.restore();
    // flared stand at the foot (keeps it a shrine tablet, not a tombstone)
    sil(ctx, [[x - hw - 16, bot], [x - hw - 7, bot - 26], [x + hw + 7, bot - 26], [x + hw + 16, bot]], '#17181A');
    rim(ctx, [[x - hw - 8, bot - 24], [x + hw + 8, bot - 24]], 2.6, 0.55, seed + 1);
    // inscription as two vertical columns of short ticks (script texture, no letter shapes)
    const rng = mulberry32(seed + 2);
    ctx.save(); ctx.strokeStyle = 'rgba(240,241,236,0.45)'; ctx.lineWidth = 2.4; ctx.lineCap = 'round';
    for (const colX of [x - hw * 0.36, x + hw * 0.36]) {
      for (let i = 0; i < 6; i++) {
        const gy = top + 32 + i * 21, gw = hw * (0.22 + rng() * 0.2), jx = colX + (rng() - 0.5) * 10;
        ctx.beginPath(); ctx.moveTo(jx - gw / 2, gy); ctx.lineTo(jx + gw / 2, gy + (rng() - 0.5) * 3); ctx.stroke();
      }
    }
    ctx.restore();
  };
  tablet(cx - 262, 432, 106, 801);
  tablet(cx, 368, 116, 811);
  tablet(cx + 262, 432, 106, 821);
  // table: slab top, apron panel with pale weave stripe, legs + crossbar
  sil(ctx, [[cx - 365, TABLE_TOP], [cx + 365, TABLE_TOP], [cx + 380, TABLE_TOP + 26], [cx - 380, TABLE_TOP + 26]]);
  rim(ctx, [[cx - 365, TABLE_TOP + 2], [cx, TABLE_TOP - 2], [cx + 365, TABLE_TOP + 2]], 4, 0.8, 841);
  sil(ctx, [[cx - 330, TABLE_TOP + 26], [cx + 330, TABLE_TOP + 26], [cx + 318, TABLE_TOP + 86], [cx - 318, TABLE_TOP + 86]], '#33363A');
  ctx.save(); ctx.strokeStyle = 'rgba(238,239,235,0.5)'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(cx - 318, TABLE_TOP + 72); ctx.lineTo(cx + 318, TABLE_TOP + 72); ctx.stroke();
  ctx.strokeStyle = 'rgba(238,239,235,0.30)'; ctx.lineWidth = 2;
  for (let x = cx - 300; x < cx + 300; x += 30) { ctx.beginPath(); ctx.moveTo(x, TABLE_TOP + 78); ctx.lineTo(x, TABLE_TOP + 86); ctx.stroke(); }
  ctx.restore();
  sil(ctx, [[cx - 330, TABLE_TOP + 84], [cx - 286, TABLE_TOP + 84], [cx - 302, 716], [cx - 336, 716]], '#2C2E31');
  sil(ctx, [[cx + 286, TABLE_TOP + 84], [cx + 330, TABLE_TOP + 84], [cx + 336, 716], [cx + 302, 716]], '#2C2E31');
  sil(ctx, [[cx - 312, 672], [cx + 312, 672], [cx + 312, 688], [cx - 312, 688]], '#1E2022');
}

// ---------- the incense bowl: intact -> cracked -> shattered halves ----------
// Flat-topped bowl silhouette (front view): the opening ellipse sits INSIDE the
// straight top edge, so the rim can never float past the body like a plate.
function bowlPath(c) {
  c.beginPath();
  c.moveTo(-138, -2); c.lineTo(138, -2);
  c.quadraticCurveTo(132, 44, 92, 88);
  c.quadraticCurveTo(54, 120, 0, 126);
  c.quadraticCurveTo(-54, 120, -92, 88);
  c.quadraticCurveTo(-132, 44, -138, -2);
  c.closePath();
}
function drawBowlBody(c, flip) {
  // half-bowl local polygon (rim centre top, jagged torn edge down the middle)
  const pts = flip === 1
    ? [[0, -3], [-142, 2], [-128, 40], [-90, 92], [-38, 120], [0, 126], [-5, 82], [5, 54], [-4, 22]]
    : [[0, -3], [142, 2], [128, 40], [90, 92], [38, 120], [0, 126], [5, 82], [-5, 54], [4, 22]];
  traceSmooth(c, pts);
  c.fillStyle = '#141518'; c.fill();
  // decorative pale bands on the body curve
  c.save(); traceSmooth(c, pts); c.clip();
  c.strokeStyle = 'rgba(238,239,235,0.55)'; c.lineWidth = 3;
  for (const [dy, hw2, sag] of [[52, 112, 20], [84, 92, 16]]) {
    c.beginPath();
    c.moveTo(flip * -hw2, dy);
    c.quadraticCurveTo(0, dy + sag, flip * hw2, dy);
    c.stroke();
  }
  c.strokeStyle = 'rgba(238,239,235,0.35)'; c.lineWidth = 2.4;
  for (let i = -3; i <= 3; i++) {
    if (flip * i > 3) continue;
    c.beginPath(); c.moveTo(flip * i * 24, 62); c.lineTo(flip * i * 24, 78); c.stroke();
  }
  // torn edge highlight on the break
  c.strokeStyle = 'rgba(238,239,235,0.8)'; c.lineWidth = 3;
  c.beginPath();
  c.moveTo(0, -2); c.lineTo(flip * -5, 34); c.lineTo(flip * 4, 68); c.lineTo(flip * -5, 98); c.lineTo(0, 122);
  c.stroke();
  c.restore();
}
function drawBowl(t) {
  const dt = t - SHATTER_T;
  const crackP = ss(0.55, SHATTER_T, t);
  const burst = ss(0, 0.35, dt);
  ctx.save();
  if (dt < 0) {
    // intact bowl
    ctx.translate(BOWL.x, BOWL.y);
    bowlPath(ctx);
    const bg = ctx.createLinearGradient(0, -8, 0, 130);
    bg.addColorStop(0, '#232527'); bg.addColorStop(0.55, '#141518'); bg.addColorStop(1, '#0B0C0D');
    ctx.fillStyle = bg; ctx.fill();
    ctx.save(); traceSmooth(ctx, [[-142, 2], [-128, 40], [-90, 92], [-38, 120], [0, 126], [38, 120], [90, 92], [128, 40]]); ctx.clip();
    ctx.strokeStyle = 'rgba(238,239,235,0.55)'; ctx.lineWidth = 3;
    for (const [dy, hw2, sag] of [[52, 112, 20], [84, 92, 16]]) { ctx.beginPath(); ctx.moveTo(-hw2, dy); ctx.quadraticCurveTo(0, dy + sag, hw2, dy); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(238,239,235,0.3)'; ctx.lineWidth = 2.4;
    for (let i = -4; i <= 4; i++) { ctx.beginPath(); ctx.moveTo(i * 24, 62); ctx.lineTo(i * 24, 78); ctx.stroke(); }
    ctx.restore();
    // foot
    sil(ctx, [[-38, 122], [38, 122], [30, 136], [-30, 136]], '#101112');
    // opening seen from slightly above: thin dark ellipse tucked inside the wider body top,
    // crimson coal pool glowing in it, sticks planted in the ash mound at its centre
    ellipse(ctx, 0, -2, 124, 13, '#0A0B0C', 1);
    ctx.save();
    ctx.beginPath(); ctx.ellipse(0, -2, 124, 13, 0, 0, Math.PI * 2); ctx.clip();
    const pool = ctx.createRadialGradient(0, 0, 4, 0, 0, 82);
    pool.addColorStop(0, `rgba(194,30,30,${0.34 + 0.08 * Math.sin(t * 2.8)})`); pool.addColorStop(1, 'rgba(194,30,30,0)');
    ctx.fillStyle = pool; ctx.fillRect(-132, -16, 264, 32);
    ctx.restore();
    ellipse(ctx, 0, 1, 40, 7, '#232527', 1); // ash mound where the sticks plant
    for (const coal of coals) {
      const pulse = 0.65 + 0.35 * Math.sin(t * 3.1 + coal.ph);
      ellipse(ctx, coal.x, coal.y, coal.r * 2.6, coal.r * 1.7, CRIMSON, 0.35 * pulse);
      ellipse(ctx, coal.x, coal.y, coal.r, coal.r * 0.75, CRIMSON_B, 0.95 * pulse);
    }
    // rim arcs: pale front edge sitting on the body, dimmer back edge inside the opening
    ctx.save(); ctx.lineCap = 'round';
    ctx.strokeStyle = '#6A6D70'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.ellipse(0, -2, 124, 13, 0, Math.PI * 1.06, Math.PI * 1.94); ctx.stroke();
    ctx.strokeStyle = 'rgba(240,241,236,0.85)'; ctx.lineWidth = 3.5;
    ctx.beginPath(); ctx.ellipse(0, -2, 124, 13, 0, Math.PI * 0.06, Math.PI * 0.94); ctx.stroke();
    ctx.restore();
    // cracks spreading before the break
    if (crackP > 0.01) {
      ctx.save(); ctx.strokeStyle = '#E9EAE3'; ctx.lineWidth = 2.6; ctx.lineCap = 'round';
      for (const cr of cracks) {
        const n = Math.max(2, Math.floor(cr.length * crackP));
        ctx.beginPath();
        cr.slice(0, n).forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
        ctx.stroke();
      }
      ctx.restore();
    }
    // crimson glow pool at the bowl mouth, strengthening as it cracks
    const glowA = 0.16 + crackP * 0.3 + 0.05 * Math.sin(t * 2.6);
    const cg = ctx.createRadialGradient(0, 0, 8, 0, 0, 230);
    cg.addColorStop(0, `rgba(194,30,30,${glowA})`); cg.addColorStop(1, 'rgba(194,30,30,0)');
    ctx.fillStyle = cg; ctx.beginPath(); ctx.arc(0, 0, 230, 0, Math.PI * 2); ctx.fill();
  } else {
    // shattered: two halves tumbling apart in slow-mo
    const fade = 1 - ss(1.5, 2.3, dt);
    if (fade > 0.02) {
      ctx.globalAlpha = fade;
      const travel = Math.min(dt, 1.6);
      const half = (flip, vx, rotMax) => {
        ctx.save();
        ctx.translate(BOWL.x + vx * travel, BOWL.y + 150 * dt * dt);
        ctx.rotate(flip * rotMax * ss(0, 1.5, dt));
        drawBowlBody(ctx, flip);
        sil(ctx, [[flip * -36, 120], [flip * 32, 120], [flip * 26, 134], [flip * -28, 134]], '#101112');
        ellipse(ctx, flip * -71, -1, 71, 8, '#2E3033', 1);
        ellipse(ctx, flip * -71, -1, 58, 4.5, CRIMSON_D, 0.9);
        ctx.restore();
      };
      half(1, -165, -1.35);
      half(-1, 175, 1.25);
    }
    // wet burst bloom + splatter at the break instant
    ctx.save(); ctx.globalAlpha = burst * (1 - ss(0.8, 1.8, dt)) * 0.95;
    const rg2 = ctx.createRadialGradient(BOWL.x, BOWL.y + 10, 10, BOWL.x, BOWL.y + 10, 260);
    rg2.addColorStop(0, `rgba(139,18,18,${0.5 * burst})`); rg2.addColorStop(1, 'rgba(139,18,18,0)');
    ctx.fillStyle = rg2; ctx.beginPath(); ctx.arc(BOWL.x, BOWL.y + 10, 260, 0, Math.PI * 2); ctx.fill();
    drawSplatter(ctx, BOWL.x, BOWL.y + 8, { radius: 200, count: Math.floor(46 * burst), color: CRIMSON, alpha: 0.9, seed: 99 });
    drawSplatter(ctx, BOWL.x, BOWL.y + 8, { radius: 130, count: Math.floor(26 * burst), color: CRIMSON_B, alpha: 0.85, seed: 100 });
    drawSplatter(ctx, BOWL.x, BOWL.y + 8, { radius: 230, count: Math.floor(24 * burst), color: INK, alpha: 0.8, seed: 101 });
    ctx.restore();
  }
  ctx.restore();
}

// ---------- incense sticks: smouldering upright -> toppling after the break ----------
function drawSticks(t) {
  const dt = t - SHATTER_T;
  for (const s of sticks) {
    const fall = dt > 0 ? ss(0, 1.5, dt) : 0;
    const ang = -Math.PI / 2 + s.lean + s.fallDir * fall * 1.15;
    const bx = BOWL.x + Math.sin(s.lean) * 22 + (dt > 0 ? s.fallDir * 120 * Math.min(dt, 1.2) : 0);
    const by = BOWL.y - 4 + (dt > 0 ? 120 * dt * dt : 0);
    const tx = bx + Math.cos(ang) * s.len, ty = by + Math.sin(ang) * s.len;
    const mx2 = bx + Math.cos(ang) * s.len * 0.55, my2 = by + Math.sin(ang) * s.len * 0.55 + Math.sin(t * 1.7 + s.ph) * 2;
    ctx.lineCap = 'round';
    ctx.strokeStyle = '#1C1D20'; ctx.lineWidth = 8.5;
    ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(mx2, my2, tx, ty); ctx.stroke();
    ctx.strokeStyle = 'rgba(238,239,235,0.35)'; ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.moveTo(bx - 2, by); ctx.quadraticCurveTo(mx2 - 2, my2, tx - 2, ty); ctx.stroke();
    // glowing crimson tip
    const pulse = 0.7 + 0.3 * Math.sin(t * 3.4 + s.ph * 3);
    const emberFade = dt > 0 ? 1 - ss(1.2, 2.2, dt) * 0.7 : 1;
    ellipse(ctx, tx, ty, 8, 6, CRIMSON, 0.32 * pulse * emberFade);
    ellipse(ctx, tx, ty, 3.6, 2.8, CRIMSON_B, 0.95 * pulse * emberFade);
    // smoke wisp curling up from the tip before the break
    if (dt < 0.4) {
      for (let k = 0; k < 3; k++) {
        const age = ((t * 0.32 + s.ph + k * 0.33) % 1);
        const sxp = tx + Math.sin(age * 9 + s.ph) * 16 * age + age * 26;
        const syp = ty - age * 112;
        const sz = 26 + age * 72;
        ctx.save();
        ctx.globalAlpha = (1 - age) * 0.2 * (dt > 0 ? 1 - ss(0, 0.4, dt) : 1);
        ctx.drawImage(smokeDark, sxp - sz / 2, syp - sz / 2, sz, sz);
        ctx.restore();
      }
    }
  }
}

// ---------- shatter particles: embers, shards, droplets, smoke ----------
function drawShatterParticles(t) {
  const dt0 = t - SHATTER_T;
  if (dt0 < 0) return;
  ctx.save();
  // smoke bursts expanding and thinning
  for (const sm of smokes) {
    const dt = dt0 - sm.delay;
    if (dt < 0 || dt > 2.0) continue;
    const x = sm.x + sm.vx * dt, y = sm.y + sm.vy * dt;
    const sz = 110 + dt * 210;
    ctx.save(); ctx.globalAlpha = 0.32 * (1 - dt / 2.0) * ss(0, 0.2, dt);
    ctx.drawImage(smokeDark, x - sz / 2, y - sz / 2, sz, sz);
    ctx.restore();
  }
  // shards tumbling
  for (const sh of shards) {
    const dt = dt0 - sh.delay;
    if (dt < 0) continue;
    const x = sh.x + sh.vx * dt, y = sh.y + sh.vy * dt + 190 * dt * dt;
    ctx.save();
    ctx.globalAlpha = 1 - ss(1.6, 2.3, dt0);
    ctx.translate(x, y); ctx.rotate(sh.rot + sh.spin * dt);
    tracePoly(ctx, sh.pts); ctx.fillStyle = '#17181A'; ctx.fill();
    ctx.strokeStyle = 'rgba(238,239,235,0.6)'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(sh.pts[0][0], sh.pts[0][1]); ctx.lineTo(sh.pts[1][0], sh.pts[1][1]); ctx.stroke();
    ctx.restore();
  }
  // droplets (ink + crimson) on slow-mo gravity arcs, stretched along velocity
  for (const d of droplets) {
    const dt = dt0 - d.delay;
    if (dt < 0 || dt > 2.4) continue;
    const x = d.x + d.vx * dt, y = d.y + d.vy * dt + 210 * dt * dt;
    const vy2 = d.vy + 420 * dt;
    const ang = Math.atan2(vy2, d.vx);
    ctx.save();
    ctx.globalAlpha = (1 - ss(1.25, 1.85, dt)) * 0.95;
    ctx.translate(x, y); ctx.rotate(ang);
    ctx.fillStyle = d.crim ? (d.r > 4 ? CRIMSON : CRIMSON_B) : '#101112';
    ctx.beginPath(); ctx.ellipse(0, 0, d.r * 2.1, d.r * 0.72, 0, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  // embers: glowing crimson dots with short fading trails
  for (const e of embers) {
    const dt = dt0 - e.delay;
    if (dt < 0) continue;
    const x = e.x + e.vx * dt, y = e.y + e.vy * dt + 240 * dt * dt;
    const x0 = e.x + e.vx * Math.max(0, dt - 0.07 * e.trail), y0 = e.y + e.vy * Math.max(0, dt - 0.07 * e.trail) + 240 * Math.pow(Math.max(0, dt - 0.07 * e.trail), 2);
    const a = (1 - ss(1.2, 1.85, dt)) * (0.7 + 0.3 * Math.sin(t * 9 + e.x));
    ctx.save(); ctx.globalAlpha = a;
    ctx.strokeStyle = CRIMSON; ctx.lineWidth = e.r * 1.1; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x, y); ctx.stroke();
    ctx.fillStyle = CRIMSON_B;
    ctx.beginPath(); ctx.arc(x, y, e.r, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#F0765F';
    ctx.beginPath(); ctx.arc(x, y, e.r * 0.45, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  ctx.restore();
}

// ---------- Linh: pitch-black sumi-e silhouette, angular profile, tattered cloak ----------
function drawLinh(c, t) {
  // fall choreography: stand -> tip backward -> airborne arc -> splash -> submerge
  const tip = ss(2.9, 3.7, t) * 0.62;
  const airP = easeInOutCubic(ss(3.7, IMPACT_T, t));
  const sub = ss(IMPACT_T, IMPACT_T + 0.8, t);
  let fx = LINH_FEET.x, fy = LINH_FEET.y;
  let rot = Math.sin(t * 0.9) * 0.012 + tip + airP * 1.38;
  if (airP > 0) {
    fx = lerp(LINH_FEET.x, 2020, airP);
    fy = lerp(LINH_FEET.y, 600, airP) - Math.sin(Math.PI * airP) * 64;
  }
  if (sub > 0) { fx += sub * 55; fy += sub * 175; rot += sub * 0.25; }
  const alpha = (1 - sub * 0.88) * (1 - ss(IMPACT_T + 0.35, IMPACT_T + 0.62, t));
  if (alpha <= 0.02) return;
  c.save();
  c.globalAlpha = alpha;
  c.translate(fx, fy); c.rotate(rot); c.scale(1.12, 1.12);
  // cloak streamers: filled tapered ribbons trailing behind (wind standing, trail falling)
  const stream = (y0, len, wid, ph) => {
    const top = [], bot = [];
    for (let i = 0; i <= 5; i++) {
      const u = i / 5;
      const px = 16 + u * len;
      const py = y0 + Math.sin(u * 5.2 - t * 3.1 + ph) * 24 * u + u * u * 30;
      const wHalf = wid * 0.5 * (1 - u * 0.72);
      top.push([px, py - wHalf]);
      bot.unshift([px, py + wHalf]);
    }
    traceSmooth(c, [...top, ...bot]);
    c.fillStyle = INK; c.fill();
  };
  stream(-208, 128, 38, 0);
  stream(-148, 152, 42, 1.9);
  // legs: wide tapered trouser masses, pointed shoes (silhouette, no tubes)
  sil(c, [[6, -152], [42, -142], [50, -42], [44, -5], [14, -3], [8, -72]]);              // back leg
  sil(c, [[10, -6], [62, -4], [64, 3], [12, 3]]);                                         // back shoe
  sil(c, [[-38, -146], [-2, -138], [-12, -82], [-40, -38], [-32, -5], [-60, -4], [-54, -36], [-70, -80]]); // front leg, bent
  sil(c, [[-58, -5], [-92, -3], [-94, 3], [-56, 3]]);                                    // front shoe, toe left
  // torso + cloak skirt: one angular mass, torn zigzag hem
  sil(c, [[-38, -252], [-6, -262], [34, -250], [52, -188], [66, -98], [40, -70], [18, -98], [0, -66], [-26, -98], [-50, -70], [-64, -102], [-52, -196]]);
  // interior fold strokes (near-black lift inside the silhouette)
  strokePath(c, [[-16, -240], [-22, -150], [-18, -84]], { color: '#2B2D30', width: 8, alpha: 0.8, seed: 911, bristles: 7 });
  strokePath(c, [[14, -238], [10, -150], [16, -82]], { color: '#232527', width: 8, alpha: 0.8, seed: 912, bristles: 7 });
  strokePath(c, [[36, -220], [44, -150], [40, -92]], { color: '#2E3033', width: 7, alpha: 0.7, seed: 913, bristles: 7 });
  // (sash omitted: silhouette stays pure black)
  // wide tapered sleeve reaching forward-down at 45deg, torn cuff, claw hand out of it
  const raise = ss(2.7, 3.6, t) * 26; // sleeve lifts a little as she loses her balance
  sil(c, [[-18, -248], [-116, -168 - raise * 0.7], [-98, -124 - raise * 0.5], [-38, -176], [-12, -208]]);
  for (let i = 0; i < 3; i++) {
    const u0 = i / 2;
    const cx0 = -116 + u0 * 18, cy0 = -168 - raise * 0.7 + u0 * 44;
    sil(c, [[cx0, cy0], [cx0 - 16, cy0 + 8], [cx0 - 2, cy0 + 16]]);
  }
  sil(c, [[-122, -166 - raise * 0.7], [-104, -172 - raise * 0.7], [-100, -148 - raise * 0.5], [-114, -140 - raise * 0.5], [-126, -150 - raise * 0.6]]); // hand mass in cuff
  sil(c, [[-120, -144 - raise * 0.5], [-132, -124 - raise * 0.4], [-122, -118 - raise * 0.4], [-110, -140 - raise * 0.5]]); // finger spike 1
  sil(c, [[-108, -140 - raise * 0.5], [-114, -118 - raise * 0.4], [-104, -116 - raise * 0.4], [-98, -136 - raise * 0.5]]); // finger spike 2
  rim(c, [[-22, -242], [-82, -204 - raise * 0.5], [-112, -170 - raise * 0.7]], 3.2, 0.8, 921);
  // far sleeve hanging at the back side
  sil(c, [[30, -242], [58, -212], [62, -142], [44, -138], [34, -192]]);
  sil(c, [[42, -140], [58, -128], [56, -112], [44, -122]]);
  // rim-lights: moonlit edges so the black mass separates from pale mist and black water
  rim(c, [[-40, -248], [-52, -190], [-58, -108]], 3.6, 0.55, 931);       // front torso edge
  rim(c, [[34, -248], [50, -188], [60, -104], [52, -76]], 3.6, 0.5, 932); // back cloak edge
  // ---- head: angular profile facing left, windswept bob, face lost in black ----
  const hy = Math.sin(t * 1.15 + 1) * 1.8;
  c.save(); c.translate(0, hy);
  // bob hair mass: angular wedge with a straight cut at the jaw
  sil(c, [[28, -308], [2, -324], [-26, -308], [-32, -288], [-17, -284], [-6, -293], [3, -279], [7, -258], [32, -256], [36, -274], [30, -294]]);
  // face profile silhouette: brow, nose, lips, chin thrust left (short nose, no beak)
  sil(c, [[-12, -300], [-24, -288], [-28, -274], [-41, -259], [-41, -253], [-30, -249], [-34, -240], [-32, -235], [-25, -227], [-8, -223], [6, -231], [2, -255], [-2, -277], [-4, -296]]);
  // (hair is the bob mass itself; no flyaway strands — they read as spikes at this scale)
  // pale rim tracing brow->nose->chin and the bob's straight cut
  rim(c, [[-22, -286], [-27, -274], [-38, -260], [-30, -250], [-32, -238], [-23, -228]], 3, 0.9, 951);
  rim(c, [[6, -260], [22, -258], [30, -262]], 2.8, 0.75, 952);
  c.restore();
  c.restore();
}

// ---------- splash crown + expanding portal ripples ----------
function drawRipplesAndSplash(t) {
  const dtI = t - IMPACT_T;
  if (dtI < 0) return;
  ctx.save();
  // teal portal glow pool at the impact point, breathing slowly
  const poolA = ss(0, 0.4, dtI) * (0.5 + 0.12 * Math.sin(t * 1.8));
  const pg = ctx.createRadialGradient(SPLASH.x, SPLASH.y, 6, SPLASH.x, SPLASH.y, 140);
  pg.addColorStop(0, `rgba(16,176,144,${0.42 * poolA})`);
  pg.addColorStop(0.55, `rgba(16,176,144,${0.16 * poolA})`);
  pg.addColorStop(1, 'rgba(16,176,144,0)');
  ctx.fillStyle = pg;
  ctx.beginPath(); ctx.ellipse(SPLASH.x, SPLASH.y, 150, 50, 0, 0, Math.PI * 2); ctx.fill();
  // foam collar at the impact point while the first rings are born
  ctx.save();
  ctx.globalAlpha = ss(0, 0.25, dtI) * (1 - ss(0.7, 1.5, dtI)) * 0.85;
  ctx.strokeStyle = '#F2F3EE'; ctx.lineWidth = 5;
  ctx.beginPath(); ctx.ellipse(SPLASH.x, SPLASH.y, 74, 25, 0, 0, Math.PI * 2); ctx.stroke();
  ctx.strokeStyle = TEAL; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.ellipse(SPLASH.x, SPLASH.y, 52, 17, 0, 0, Math.PI * 2); ctx.stroke();
  ctx.restore();
  // concentric rings: faint full ellipse + bright broken arcs, alternating white/teal
  for (let i = 0; i < 9; i++) {
    const age = dtI - i * 0.26;
    if (age < 0) continue;
    const rx = 28 + easeOutCubic(clamp(age / 1.45, 0, 1)) * 880 + age * 50;
    const ry = rx * 0.30;
    const fade = (1 - clamp(age / 1.55, 0, 1)) * ss(0, 0.12, age);
    if (fade <= 0.01) continue;
    const teal = i % 2 === 0;
    const col = teal ? TEAL : '#F2F3EE';
    ctx.save();
    ctx.lineCap = 'round';
    ctx.globalAlpha = fade * 0.34;
    ctx.strokeStyle = col;
    ctx.lineWidth = lerp(5, 1.4, clamp(age / 1.55, 0, 1));
    ctx.beginPath(); ctx.ellipse(SPLASH.x, SPLASH.y, rx, ry, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.globalAlpha = fade * 0.85;
    ctx.lineWidth = lerp(7, 1.8, clamp(age / 1.55, 0, 1));
    ctx.setLineDash([rx * 0.55, rx * 0.38]);
    ctx.lineDashOffset = -(i * 1.7 + age * 0.6) * 60;
    ctx.beginPath(); ctx.ellipse(SPLASH.x, SPLASH.y, rx, ry, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();
  }
  // splash crown spikes at impact, collapsing over ~0.8s
  const crownP = ss(0, 0.18, dtI) * (1 - ss(0.35, 0.85, dtI));
  if (crownP > 0.01) {
    for (const sp of crownSpikes) {
      const h = sp.h * crownP;
      ctx.save();
      ctx.globalAlpha = crownP * 0.95;
      ctx.translate(SPLASH.x + sp.dx, SPLASH.y + 6); ctx.rotate(sp.lean);
      ctx.fillStyle = sp.teal ? TEAL : '#EEF0E9';
      ctx.beginPath();
      ctx.moveTo(-9, 0); ctx.lineTo(0, -h); ctx.lineTo(10, 0); ctx.closePath(); ctx.fill();
      ctx.restore();
    }
  }
  // droplets arcing out and falling back
  for (const d of splashDrops) {
    const dt = dtI - d.delay;
    if (dt < 0 || dt > 1.1) continue;
    const x = SPLASH.x + d.vx * dt, y = SPLASH.y + d.vy * dt + 520 * dt * dt;
    if (y > SPLASH.y + 26) continue;
    ctx.save();
    ctx.globalAlpha = (1 - dt / 1.1) * 0.95;
    ctx.fillStyle = d.teal ? TEAL_B : '#F2F3EE';
    ctx.beginPath(); ctx.arc(x, y, d.r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  ctx.restore();
}

// ---------- mist sprites ----------
function drawMists(t, fore) {
  for (const m of mists) {
    if (m.fore !== fore) continue;
    const x = m.x + Math.sin(t * 0.12 * m.sp * 0.22 + m.ph) * 80 - CAM.panX * (fore ? 0.12 : 0.02);
    ctx.save();
    ctx.globalAlpha = m.a * (fore ? 0.6 : 0.5) * (0.8 + 0.2 * Math.sin(t * 0.5 + m.ph));
    ctx.drawImage(m.dark ? mistDark : mistLight, x - m.w / 2, m.y - m.w * 0.17, m.w, m.w * 0.34);
    ctx.restore();
  }
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  const panP = ss(1.9, 3.9, tt);
  const panE = easeInOutCubic(panP);
  const pushIn = 1.38 + ss(0, SHATTER_T, tt) * 0.17; // hero close-up on the altar bowl
  CAM = {
    panP,
    panX: lerp(-320, 1035, panE), // bowl (x500) -> splash (x2285)
    panY: lerp(66, 55, panE),
    zoom: lerp(pushIn, 1.0, panE),
  };

  drawFar(tt);
  drawWater(tt);

  // mid mist over the water (moves with the pan, drawn in screen space via pan offset)
  ctx.save(); ctx.translate(-CAM.panX * 0.55, -CAM.panY * 0.4);
  drawMists(tt, false);
  ctx.restore();

  // world-space foreground action
  cam(1.0);
  drawRipplesAndSplash(tt);   // rings pass behind the rocks
  drawRocks();
  drawReeds(tt);
  drawAltarBack(tt);
  drawSticks(tt);
  drawBowl(tt);
  drawShatterParticles(tt);
  drawLinh(ctx, tt);
  camEnd();

  // low foreground mist drifting across the bottom (fastest parallax)
  cam(1.18);
  drawMists(tt, true);
  camEnd();

  // opening ink-bleed: brief emerge from black wash (gone by the 0.08s still's read)
  const bleed = clamp(1 - tt / 0.35, 0, 1);
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(9,10,11,${bleed * 0.5})`; ctx.fillRect(0, 0, W, H);
  }

  drawInkVignette(ctx, W, H, 0.34);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.14;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();

  // quiet character card once Linh is gone under the ripples (dark ink on pale sky, teal seal)
  drawCalligraphyCard(ctx, 340, 196, ['Linh'], {
    progress: ss(5.0, 5.6, tt),
    inkColor: '#151619', shadowColor: 'rgba(250,250,246,0.45)',
    sealColor: TEAL, sealText: 'TƯỞNG', fontSize: 72, align: 'center',
  });
};

window.renderAt(0);
window.SHOT_READY = true;
