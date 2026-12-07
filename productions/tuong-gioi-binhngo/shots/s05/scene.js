// bn-s05 "Xứ Thanh Giang — Tộc Rùa": Bình Ngô thủy mặc, 1920x824, 6.0s, 24fps.
// High-key pale silver-mist lake; colossal Elder Turtle silhouette like a mountain with carved
// shell plates; tiny Linh on a stone ledge (foreground left) holding up the tortoise shell
// glowing Hero Teal #10B090 with ancient runes. Epic slow pull-back: opens close on
// Linh + glowing shell, reveals the whole Turtle Elder + 'Xứ Thanh Giang' calligraphy card.
// Deterministic: everything seeded at init (mulberry32); renderAt(t) is pure.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush,
  drawCalligraphyCard, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, MX = 460, MY = 280;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const INK = '#0B0C0D';
const TEAL = '#10B090', TEAL_D = '#0B6E5B', TEAL_B = '#4AE6C4', TEAL_X = '#8FF5DC';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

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
function sil(c, pts, fill = INK) { tracePoly(c, pts); c.fillStyle = fill; c.fill(); }
function strokePath(c, pts, { color = '#101112', width = 6, alpha = 0.9, seed = 3, bristles = 9 } = {}) {
  c.save(); c.globalAlpha = alpha;
  drawDryBrush(c, pts, { width, color, alpha: 1, seed, bristles });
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

// ---------- sprites ----------
function makePuffSprite(w, h, inner, seed) {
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
    g.strokeStyle = 'rgba(248,248,244,0.12)';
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
const mistDark = makePuffSprite(640, 220, 'rgba(16,17,19,0.20)', 37);
const smokeDark = makePuffSprite(300, 300, 'rgba(12,13,14,0.22)', 41);
const paperTex = createPaperTexture(W, H, 101);

// ---------- precomputed deterministic detail ----------
const SHELL_C = [405, 415];            // held shell centre (world)
const DOME_C = [1050, 575], DOME_RX = 415, DOME_RY = 420; // turtle shell dome ellipse
const turtleHatch = [];
{
  const rng = mulberry32(5205);
  let guard = 0;
  while (turtleHatch.length < 190 && guard++ < 4000) {
    const x = 640 + rng() * 820, y = 170 + rng() * 395;
    const v = Math.pow((x - DOME_C[0]) / DOME_RX, 2) + Math.pow((y - DOME_C[1]) / DOME_RY, 2);
    if (v > 0.92 || y > 568) continue;
    turtleHatch.push({ x, y, len: 10 + rng() * 30, ang: (rng() - 0.5) * 0.5, lite: rng() > 0.55, a: 0.07 + rng() * 0.16 });
  }
}
// ancient rune glyphs on the held shell (local shell coords, shell 270 wide)
const runeGlyphs = [];
{
  const rng = mulberry32(5206);
  const rows = [
    { y: -62, xs: [-62, 0, 62] },
    { y: -30, xs: [-98, -48, 4, 54, 98] },
    { y: 2, xs: [-108, -56, 0, 56, 108] },
    { y: 32, xs: [-78, -26, 26, 78] },
  ];
  for (const row of rows) for (const x of row.xs) {
    runeGlyphs.push({ x: x + (rng() - 0.5) * 6, y: row.y + (rng() - 0.5) * 5,
      type: Math.floor(rng() * 6), s: 9 + rng() * 6, ph: rng() * 7, seed: Math.floor(rng() * 9000) });
  }
}
const mistsMid = [], mistsLow = [], motes = [], sparks = [], reflDashes = [];
{
  const rng = mulberry32(5207);
  for (let i = 0; i < 9; i++) mistsMid.push({ x: rng() * W, y: 360 + rng() * 240, w: 440 + rng() * 420, a: 0.35 + rng() * 0.3, ph: rng() * 7, dark: rng() > 0.6 });
  for (let i = 0; i < 7; i++) mistsLow.push({ x: rng() * W, y: 640 + rng() * 140, w: 400 + rng() * 360, a: 0.4 + rng() * 0.3, ph: rng() * 7 });
  for (let i = 0; i < 42; i++) motes.push({ x: rng() * W, y: 120 + rng() * 520, r: 0.8 + rng() * 1.8, ph: rng() * 7, sp: 0.4 + rng() * 1.1 });
  for (let i = 0; i < 28; i++) sparks.push({ ox: (rng() - 0.5) * 240, ph: rng(), sp: 0.25 + rng() * 0.35, sway: 14 + rng() * 26, r: 1.6 + rng() * 2.2, sPh: rng() * 7 });
  for (let i = 0; i < 26; i++) reflDashes.push({ x: 590 + rng() * 210, y: 612 + rng() * 165, len: 12 + rng() * 26, ph: rng() * 7, horiz: rng() > 0.05 });
}

// ---------- static layers ----------
function makeLayer(drawFn) {
  const c = document.createElement('canvas'); c.width = W + MX * 2; c.height = H + MY * 2;
  const g = c.getContext('2d'); g.translate(MX, MY); drawFn(g); return c;
}
function stoneHatch(c, x0, y0, x1, y1, seed, n) {
  const rng = mulberry32(seed);
  c.save();
  for (let i = 0; i < n; i++) {
    const x = x0 + rng() * (x1 - x0), y = y0 + rng() * (y1 - y0), len = 8 + rng() * 30;
    const isL = rng() > 0.5;
    c.strokeStyle = isL ? `rgba(238,239,235,${0.12 * rng()})` : `rgba(8,9,10,${0.22 * rng()})`;
    c.lineWidth = 1 + rng() * 2.2;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + len * (rng() - 0.3), y + (rng() - 0.5) * 6); c.stroke();
  }
  c.restore();
}

const skyLayer = makeLayer((c) => {
  const g = c.createLinearGradient(0, -MY, 0, H);
  g.addColorStop(0, '#B8BCBE'); g.addColorStop(0.42, '#CDCFCE'); g.addColorStop(0.76, '#E0E1DC'); g.addColorStop(1, '#E7E8E3');
  c.fillStyle = g; c.fillRect(-MX, -MY, W + MX * 2, H + MY * 2);
  // dark ink storm banks, kept to the top-right so the calligraphy corner stays pale
  drawInkWash(c, 1660, 70, 640, 150, 'rgba(40,42,45,0.42)', 11, 10);
  drawInkWash(c, 1060, 45, 620, 130, 'rgba(44,46,49,0.36)', 12, 9);
  drawInkWash(c, 180, 55, 380, 95, 'rgba(52,54,57,0.20)', 14, 7);
  const srng = mulberry32(15);
  for (let i = 0; i < 8; i++) {
    const y = 50 + srng() * 130, x0 = 900 + srng() * 800;
    strokePath(c, [[x0, y], [x0 + 200 + srng() * 220, y + (srng() - 0.5) * 20], [x0 + 380 + srng() * 260, y + (srng() - 0.5) * 26]],
      { color: '#3A3C3F', width: 9 + srng() * 10, alpha: 0.14 + srng() * 0.12, seed: 100 + i, bristles: 9 });
  }
  // pale clearing behind the Xứ Thanh Giang card (upper left)
  drawInkWash(c, 300, 135, 430, 190, 'rgba(242,243,238,0.36)', 16, 8);
  // huge pale moon, upper right, rim behind the turtle dome
  const mx = 1555, my = 185, mr = 138;
  const halo = c.createRadialGradient(mx, my, mr * 0.6, mx, my, mr * 1.9);
  halo.addColorStop(0, 'rgba(250,250,246,0.45)'); halo.addColorStop(1, 'rgba(250,250,246,0)');
  c.fillStyle = halo; c.fillRect(mx - mr * 2, my - mr * 2, mr * 4, mr * 4);
  c.save(); c.beginPath(); c.arc(mx, my, mr, 0, Math.PI * 2); c.clip();
  const mg = c.createLinearGradient(mx - mr, my - mr, mx + mr, my + mr);
  mg.addColorStop(0, '#FAF9F4'); mg.addColorStop(0.7, '#EAE8DE'); mg.addColorStop(1, '#D9D6CA');
  c.fillStyle = mg; c.fillRect(mx - mr, my - mr, mr * 2, mr * 2);
  const mrng = mulberry32(18);
  for (let i = 0; i < 16; i++) {
    const x = mx + (mrng() - 0.5) * mr * 1.7, y = my + (mrng() - 0.5) * mr * 1.7, r = 10 + mrng() * 42;
    const bg = c.createRadialGradient(x, y, 2, x, y, r);
    bg.addColorStop(0, `rgba(150,152,148,${0.08 + mrng() * 0.13})`); bg.addColorStop(1, 'rgba(150,152,148,0)');
    c.fillStyle = bg; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fill();
  }
  drawInkWash(c, mx - 40, my + 96, 260, 34, 'rgba(52,54,57,0.10)', 19, 8);
  c.restore();
  c.save(); c.strokeStyle = 'rgba(90,92,94,0.32)'; c.lineWidth = 2.5;
  c.beginPath(); c.arc(mx, my, mr, Math.PI * 0.9, Math.PI * 1.75); c.stroke(); c.restore();
  // distant birds
  const brng = mulberry32(21);
  for (let i = 0; i < 6; i++) {
    const x = 1160 + brng() * 190, y = 110 + brng() * 140, s = 8 + brng() * 8; // keep birds off the moon disc
    c.strokeStyle = 'rgba(24,25,27,0.75)'; c.lineWidth = 2.2; c.lineCap = 'round';
    c.beginPath(); c.moveTo(x - s, y); c.quadraticCurveTo(x - s * 0.3, y - s * 0.55, x, y); c.quadraticCurveTo(x + s * 0.3, y - s * 0.55, x + s, y); c.stroke();
  }
  // ink specks in the pale
  const rng = mulberry32(17);
  for (let i = 0; i < 80; i++) {
    const x = rng() * W, y = rng() * H * 0.62;
    c.fillStyle = `rgba(30,31,33,${0.08 + rng() * 0.26})`;
    c.beginPath(); c.arc(x, y, 0.6 + rng() * 1.3, 0, Math.PI * 2); c.fill();
  }
});

const farLayer = makeLayer((c) => {
  // far misty ridges left & right (centre hidden behind the turtle), fading into the lake mist
  const ridge = (pts, colTop, colBot, seed) => {
    tracePoly(c, pts); const g = c.createLinearGradient(0, 420, 0, 580);
    g.addColorStop(0, colTop); g.addColorStop(1, colBot);
    c.fillStyle = g; c.fill();
    c.save(); tracePoly(c, pts); c.clip();
    for (let i = 0; i < 60; i++) {
      const rng = mulberry32(seed + i);
      const x = -100 + rng() * (W + 200), y = 430 + rng() * 150;
      c.strokeStyle = `rgba(20,21,23,${0.10 + rng() * 0.14})`; c.lineWidth = 1.5 + rng() * 2;
      c.beginPath(); c.moveTo(x, y); c.lineTo(x + 14 + rng() * 30, y + (rng() - 0.5) * 8); c.stroke();
    }
    c.restore();
    rim(c, pts.slice(0, Math.floor(pts.length / 2) + 2).map(p => [p[0], p[1] + 2]), 2.5, 0.35, seed);
  };
  ridge([[-MX, 580], [-MX, 502], [-320, 482], [-200, 460], [-60, 478], [60, 490], [150, 462], [240, 436], [340, 466], [430, 480], [520, 458], [600, 450], [700, 478], [760, 502], [820, 580]], '#8B8E91', 'rgba(226,227,222,0.9)', 700);
  ridge([[1180, 580], [1260, 494], [1350, 470], [1440, 456], [1530, 476], [1620, 490], [1700, 464], [1780, 448], [1870, 472], [1960, 488], [W + MX, 472], [W + MX, 580]], '#83868A', 'rgba(226,227,222,0.9)', 710);
  // tiny lake pavilion on the left shore + a small watch tower on the right ridge (scale cues)
  const tower = (x, baseY, s, col) => {
    sil(c, [[x - 16 * s, baseY], [x - 14 * s, baseY - 52 * s], [x + 14 * s, baseY - 52 * s], [x + 16 * s, baseY]], col);
    sil(c, [[x - 30 * s, baseY - 52 * s], [x - 20 * s, baseY - 68 * s], [x + 20 * s, baseY - 68 * s], [x + 30 * s, baseY - 52 * s], [x + 22 * s, baseY - 46 * s], [x - 22 * s, baseY - 46 * s]], col);
    c.fillStyle = 'rgba(238,239,234,0.9)'; c.fillRect(x - 4 * s, baseY - 40 * s, 8 * s, 13 * s);
  };
  tower(196, 506, 0.72, '#4A4C4F');
  sil(c, [[128, 528], [150, 506], [168, 506], [190, 528], [182, 540], [136, 540]], '#3A3C3F'); // boathouse blob on shore
  // mist band eating the ridge bases
  drawInkWash(c, 300, 552, 620, 70, 'rgba(240,241,237,0.42)', 720, 8);
  drawInkWash(c, 1620, 548, 620, 70, 'rgba(240,241,237,0.42)', 721, 8);
});

const waterLayer = makeLayer((c) => {
  const g = c.createLinearGradient(0, 556, 0, H + MY);
  g.addColorStop(0, '#D8DAD6'); g.addColorStop(0.35, '#B4B7B5'); g.addColorStop(0.72, '#8A8D8C'); g.addColorStop(1, '#666968');
  c.fillStyle = g; c.fillRect(-MX, 556, W + MX * 2, H + MY - 556 + MY);
  c.save(); c.beginPath(); c.rect(-MX, 556, W + MX * 2, H + MY - 556 + MY); c.clip();
  // swirling current arcs (seeded, static base; live ripples added per-frame)
  const rng = mulberry32(730);
  for (let i = 0; i < 120; i++) {
    const x = rng() * W, y = 575 + rng() * 270, rx = 40 + rng() * 170, a0 = rng() * Math.PI * 2, sweep = 0.5 + rng() * 1.4;
    c.strokeStyle = rng() > 0.5 ? `rgba(244,245,241,${0.16 + rng() * 0.3})` : `rgba(28,30,32,${0.12 + rng() * 0.24})`;
    c.lineWidth = 1.5 + rng() * 3;
    c.beginPath(); c.ellipse(x, y, rx, rx * 0.30, 0, a0, a0 + sweep); c.stroke();
  }
  for (let i = 0; i < 60; i++) { // horizontal current streaks
    const x = rng() * W, y = 580 + rng() * 260, len = 60 + rng() * 220;
    c.strokeStyle = rng() > 0.45 ? `rgba(246,247,243,${0.12 + rng() * 0.22})` : `rgba(24,26,28,${0.10 + rng() * 0.18})`;
    c.lineWidth = 1.5 + rng() * 2.5;
    c.beginPath(); c.moveTo(x, y + Math.sin(x * 0.01 + i) * 5); c.lineTo(x + len, y + (rng() - 0.5) * 8); c.stroke();
  }
  // dark smeared reflection of the turtle dome in the water
  c.save(); c.globalAlpha = 0.20; c.drawImage(smokeDark, 600, 545, 920, 330); c.restore();
  c.save(); c.globalAlpha = 0.35; c.drawImage(mistDark, 640, 560, 840, 180); c.restore();
  // moon glitter path, upper-right water
  const mrng = mulberry32(731);
  for (let i = 0; i < 70; i++) {
    const y = 585 + mrng() * 230, x = 1460 + (mrng() - 0.5) * 240 * (y - 560) / 240 + (mrng() - 0.5) * 60, len = 12 + mrng() * 44;
    c.strokeStyle = `rgba(250,250,245,${0.25 + mrng() * 0.4})`; c.lineWidth = 1.5 + mrng() * 2.5;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + len, y); c.stroke();
  }
  // horizon mist line
  drawInkWash(c, W / 2, 562, 1050, 46, 'rgba(244,245,241,0.5)', 732, 9);
  drawInkWash(c, 260, 575, 500, 40, 'rgba(244,245,241,0.34)', 733, 7);
  c.restore();
});

const ledgeLayer = makeLayer((c) => {
  // foreground stone ledge, bottom-left: flat top where Linh stands (feet y=702), jagged fall to the water
  const rockPts = [[-MX, H + MY], [-MX, 796], [-160, 748], [20, 722], [150, 706], [280, 699], [430, 699], [545, 707], [622, 732], [664, 778], [700, 838], [640, 862], [560, 838], [470, 868], [380, 840], [290, 868], [200, 842], [110, 868], [20, 842], [-70, 870]];
  const g = c.createLinearGradient(0, 695, 0, H + 40);
  g.addColorStop(0, '#494D51'); g.addColorStop(0.35, '#232527'); g.addColorStop(1, '#0B0C0D');
  tracePoly(c, rockPts); c.fillStyle = g; c.fill();
  c.save(); tracePoly(c, rockPts); c.clip();
  for (let i = 0; i < 12; i++) { // lighter wet-rock wash faces
    const rng = mulberry32(740 + i);
    const gx = rng() * 760 - 60, gy = 710 + rng() * 150, r = 60 + rng() * 130;
    const gr = c.createRadialGradient(gx, gy, 4, gx, gy, r);
    gr.addColorStop(0, 'rgba(120,124,128,0.20)'); gr.addColorStop(1, 'rgba(120,124,128,0)');
    c.fillStyle = gr; c.fillRect(gx - r, gy - r, r * 2, r * 2);
  }
  stoneHatch(c, -80, 700, 700, H + 60, 741, 520);
  // cracks
  const crng = mulberry32(742);
  for (let i = 0; i < 10; i++) {
    let x = crng() * 640, y = 712 + crng() * 60;
    c.strokeStyle = 'rgba(5,6,7,0.65)'; c.lineWidth = 2 + crng() * 2;
    c.beginPath(); c.moveTo(x, y);
    for (let sIdx = 0; sIdx < 4; sIdx++) { x += (crng() - 0.5) * 55; y += 14 + crng() * 26; c.lineTo(x, y); }
    c.stroke();
  }
  // wet teal glints on the water-facing slope (shell light catching the rock)
  const grng = mulberry32(743);
  for (let i = 0; i < 22; i++) {
    const x = 520 + grng() * 170, y = 722 + grng() * 110;
    c.strokeStyle = `rgba(74,230,196,${0.25 + grng() * 0.4})`; c.lineWidth = 2 + grng() * 2;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + 10 + grng() * 26, y + (grng() - 0.5) * 6); c.stroke();
  }
  c.restore();
  // moonlit top edge rim
  rim(c, [[-160, 752], [20, 724], [150, 708], [280, 701], [430, 701], [545, 709], [622, 734]], 4, 0.75, 744);
  rim(c, [[622, 734], [664, 780], [698, 836]], 3, 0.4, 745);
});

const foregroundLayer = makeLayer((c) => {
  // cropped dark rocks framing the pull-back: right-bottom boulder + left edge sliver
  const rock = (pts, seed) => {
    tracePoly(c, pts); c.fillStyle = '#101112'; c.fill();
    c.save(); tracePoly(c, pts); c.clip();
    stoneHatch(c, 1600, 700, W + MX, H + MY, seed, 260);
    c.restore();
    rim(c, pts.slice(0, 4), 3.5, 0.5, seed + 1);
  };
  rock([[1660, H + MY], [1685, 772], [1780, 742], [1905, 756], [2010, 792], [2060, 860], [2050, H + MY]], 750);
  rock([[-MX, H + MY], [-MX, 850], [-330, 826], [-300, H + MY]], 760);
});

// ---------- camera: epic pull-back (close on Linh -> wide reveal) ----------
function camIn(factor, prog) {
  const s = 1 + 0.62 * (1 - prog) * factor;
  const fx = lerp(455, 970, prog), fy = lerp(500, 400, prog);
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s); ctx.translate(-fx, -fy);
}
function drawLayer(layer, factor, prog) {
  camIn(factor, prog);
  ctx.drawImage(layer, -MX, -MY);
  ctx.restore();
}

// ---------- the Elder Turtle: monumental ink silhouette, carved shell plates ----------
const DOME_PTS = [[638, 500], [648, 395], [700, 295], [790, 215], [905, 168], [1030, 152], [1155, 168], [1275, 215], [1365, 295], [1428, 395], [1452, 500], [1442, 556], [1250, 576], [1050, 582], [845, 578], [665, 562]];
function drawTurtle(c, t, prog) {
  const drop = ss(0.8, 5.2, t);                       // head slowly bows toward Linh
  const breath = Math.sin(t * 0.7) * 2.5;
  const shellPulse = 0.55 + 0.45 * Math.sin(t * 2.1);
  c.save(); c.translate(0, breath * 0.35);
  // legs first (pillars into the lake), toes splayed at the waterline
  const leg = (x0, x1, seed) => {
    sil(c, [[x0, 505], [x1, 505], [x1 - 12, 632], [x1 - 22, 696], [x1 - 128, 702], [x0 + 18, 640]], '#101112');
    for (let i = 0; i < 3; i++) { // claw toes, half-submerged
      const tx = x0 + 26 + i * 34;
      sil(c, [[tx, 696], [tx + 9, 710], [tx + 24, 698], [tx + 14, 692]]);
    }
    rim(c, [[x0 + 4, 530], [x0 + 16, 640], [x0 + 30, 694]], 3.5, 0.55, seed);
    for (let i = 0; i < 4; i++) { // scale bands on the leg
      const y = 555 + i * 38;
      line(c, [[x0 + 16, y], [(x0 + x1) / 2, y + 5], [x1 - 20, y]], 'rgba(6,7,8,0.7)', 5);
      line(c, [[x0 + 16, y - 6], [(x0 + x1) / 2, y - 2], [x1 - 20, y - 6]], 'rgba(236,237,231,0.16)', 2);
    }
    strokePath(c, [[(x0 + x1) / 2 - 14, 540], [(x0 + x1) / 2 - 6, 620], [(x0 + x1) / 2 - 16, 688]], { color: '#26282B', width: 10, alpha: 0.7, seed: seed + 2, bristles: 7 });
  };
  leg(738, 858, 801); leg(1308, 1428, 811);
  // short tail stub dipping toward the water at the rear
  sil(c, [[1446, 486], [1478, 534], [1490, 582], [1470, 578], [1456, 532], [1442, 508]]);
  rim(c, [[1450, 498], [1474, 540], [1484, 574]], 3, 0.5, 821);
  // shell dome: mountain mass with carved plates
  const dg = c.createLinearGradient(0, 150, 0, 585);
  dg.addColorStop(0, '#2A2C2F'); dg.addColorStop(0.5, '#17181B'); dg.addColorStop(1, '#0B0C0D');
  traceSmooth(c, DOME_PTS); c.fillStyle = dg; c.fill();
  c.save(); traceSmooth(c, DOME_PTS); c.clip();
  // tonal wash blobs (seeded fresh each call = identical plates every frame)
  {
    const rng = mulberry32(555);
    for (let i = 0; i < 14; i++) {
      const gx = 660 + rng() * 780, gy = 180 + rng() * 380, r = 90 + rng() * 220;
      const gr = c.createRadialGradient(gx, gy, 6, gx, gy, r);
      const lite = rng() > 0.45;
      gr.addColorStop(0, lite ? 'rgba(105,109,113,0.17)' : 'rgba(4,5,6,0.30)');
      gr.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = gr; c.fillRect(gx - r, gy - r, r * 2, r * 2);
    }
  }
  for (const h of turtleHatch) {
    c.strokeStyle = h.lite ? `rgba(238,239,235,${h.a * 0.28})` : `rgba(5,6,7,${h.a + 0.08})`;
    c.lineWidth = 1.6;
    c.beginPath(); c.moveTo(h.x, h.y); c.lineTo(h.x + Math.cos(h.ang) * h.len, h.y + Math.sin(h.ang) * h.len); c.stroke();
  }
  // marginal rim band + one faint mid arc, then large plate dividers in profile:
  // curved grooves from the spine down to the rim = the costal scutes seen from the side
  c.strokeStyle = 'rgba(4,5,6,0.85)'; c.lineWidth = 7;
  c.beginPath(); c.ellipse(DOME_C[0], DOME_C[1], DOME_RX * 0.86, DOME_RY * 0.86, 0, Math.PI, Math.PI * 2); c.stroke();
  c.strokeStyle = 'rgba(238,239,235,0.13)'; c.lineWidth = 2;
  c.beginPath(); c.ellipse(DOME_C[0], DOME_C[1] - 6, DOME_RX * 0.86, DOME_RY * 0.86 - 6, 0, Math.PI * 1.06, Math.PI * 1.94); c.stroke();
  for (const dx of [-300, -175, -50, 75, 200, 315]) {
    const topX = DOME_C[0] + dx, topY = DOME_C[1] - Math.sqrt(Math.max(0, 1 - (dx / DOME_RX) ** 2)) * DOME_RY + 30;
    const botX = topX + 38, midX = topX + (dx < -100 ? -16 : dx > 100 ? 30 : 10), midY = (topY + 560) / 2;
    c.strokeStyle = 'rgba(4,5,6,0.55)'; c.lineWidth = 6; c.lineCap = 'round';
    c.beginPath(); c.moveTo(topX, topY); c.quadraticCurveTo(midX, midY, botX, 562); c.stroke();
    c.strokeStyle = 'rgba(238,239,235,0.09)'; c.lineWidth = 2;
    c.beginPath(); c.moveTo(topX - 5, topY + 4); c.quadraticCurveTo(midX - 5, midY, botX - 5, 558); c.stroke();
  }
  // short segment ticks inside the marginal band
  for (let deg = -170; deg <= -10; deg += 16) {
    const a = deg * Math.PI / 180;
    line(c, [[DOME_C[0] + Math.cos(a) * DOME_RX * 0.88, DOME_C[1] + Math.sin(a) * DOME_RY * 0.88],
             [DOME_C[0] + Math.cos(a) * DOME_RX * 1.0, DOME_C[1] + Math.sin(a) * DOME_RY * 1.0]], 'rgba(4,5,6,0.5)', 4);
  }
  // faint teal energy cracks seeping through the front plates (shell-light answering)
  const crackA = 0.08 + 0.12 * shellPulse * ss(0.2, 2.5, t);
  line(c, [[712, 330], [742, 372], [728, 414], [754, 452]], TEAL, 2.5, crackA);
  line(c, [[1330, 320], [1358, 362], [1344, 402]], TEAL, 2.5, crackA * 0.6);
  c.restore();
  // moonlit rim along the dome crest, then the scalloped marginal rim at the base
  rim(c, [[700, 340], [782, 238], [905, 182], [1032, 162], [1160, 180], [1262, 226]], 3.5, 0.5, 831);
  c.save(); c.strokeStyle = 'rgba(238,239,235,0.38)'; c.lineWidth = 3;
  for (let x = 668; x <= 1440; x += 88) {
    c.beginPath(); c.ellipse(x + 44, 566, 44, 22, 0, 0, Math.PI); c.stroke();
  }
  c.restore();
  // belly shadow between the legs
  sil(c, [[842, 548], [1080, 586], [1312, 550], [1300, 598], [1080, 614], [856, 600]], '#060707');
  // ----- neck & head held HIGH at the dome shoulder, bowing down-left toward Linh -----
  // (kept well clear of the held shell so the two silhouettes never merge)
  c.save();
  c.translate(590, 340); c.translate(-drop * 14, drop * 34 + Math.sin(t * 0.9) * 2); c.rotate(drop * 0.07); c.translate(-590, -340);
  const ng = c.createLinearGradient(540, 290, 790, 430);
  ng.addColorStop(0, '#1E2023'); ng.addColorStop(1, '#0B0C0D');
  traceSmooth(c, [[786, 330], [698, 300], [622, 296], [570, 316], [540, 348], [548, 384], [590, 406], [662, 418], [738, 428], [782, 404], [790, 360]]);
  c.fillStyle = ng; c.fill();
  // neck folds
  for (const [fx0, fy0, fx1, fy1] of [[632, 312, 622, 408], [692, 318, 684, 420], [744, 332, 738, 416]]) {
    line(c, [[fx0, fy0], [fx0 - 12, (fy0 + fy1) / 2], [fx1, fy1]], 'rgba(238,239,235,0.07)', 3);
    line(c, [[fx0 + 9, fy0 + 4], [fx0 - 3, (fy0 + fy1) / 2], [fx1 + 9, fy1]], 'rgba(4,5,6,0.55)', 4);
  }
  // head: ancient profile facing left-down — brow, blunt snout, jaw, chin beard
  traceSmooth(c, [[636, 272], [592, 280], [554, 300], [528, 328], [514, 356], [518, 382], [540, 398], [572, 410], [604, 410], [628, 394], [644, 362], [648, 316], [644, 288]]);
  c.fillStyle = INK; c.fill();
  // swept crown horn + crest spines along the neck top
  sil(c, [[632, 282], [674, 244], [688, 252], [660, 292], [642, 296]]);
  rim(c, [[636, 278], [674, 248]], 3, 0.6, 841);
  for (const [sx, sy, ex, ey] of [[680, 302, 698, 272], [730, 318, 750, 290]]) {
    sil(c, [[sx, sy], [ex, ey], [sx + 22, sy + 10]]);
  }
  // brow ridge + closed ancient eye: the only facial mark, a teal slit glint
  rim(c, [[530, 318], [560, 328], [582, 342]], 4, 0.8, 842);
  const eyeGlow = 0.55 + 0.45 * Math.sin(t * 1.8);
  const eg = c.createRadialGradient(562, 338, 1, 562, 338, 26);
  eg.addColorStop(0, `rgba(16,176,144,${0.34 * eyeGlow})`); eg.addColorStop(1, 'rgba(16,176,144,0)');
  c.fillStyle = eg; c.beginPath(); c.arc(562, 338, 26, 0, Math.PI * 2); c.fill();
  ellipse(c, 562, 338, 12, 3.6, TEAL_B, 0.45 + 0.4 * eyeGlow, 0.35);
  // snout + jaw rim-light so the profile reads against the pale water/mist
  rim(c, [[532, 318], [518, 350], [524, 376], [544, 392]], 3.5, 0.8, 843);
  rim(c, [[544, 392], [576, 404], [604, 406]], 3, 0.6, 844);
  line(c, [[526, 378], [562, 386], [596, 388]], 'rgba(4,5,6,0.8)', 3.5); // mouth seam shadow under snout rim
  // beard: four separated tapered strand locks under the chin, swaying
  for (let i = 0; i < 3; i++) {
    const bx = 560 + i * 12, sway = Math.sin(t * 1.4 + i * 1.3) * 5, len = 20 + (i % 2) * 8;
    sil(c, [[bx, 402], [bx + 6, 404], [bx - 14 + sway, 402 + len], [bx - 6 + sway * 0.5, 402 + len * 0.62]]);
  }
  rim(c, [[786, 336], [780, 396], [752, 424]], 3, 0.35, 855); // neck-back moon rim into the dome
  c.restore();
  c.restore();
}

// ---------- living water over the turtle's feet ----------
function drawWaterFront(c, t, shellGlow) {
  c.save();
  // expanding ripple rings around legs, tail, ledge base
  const rings = [[798, 702, 1.0], [1368, 708, 1.0], [1502, 626, 0.7], [560, 752, 1.5], [405, 760, 1.2]];
  rings.forEach(([cx, cy, sc], ci) => {
    for (let i = 0; i < 3; i++) {
      const u = (t * 0.16 + i / 3 + ci * 0.17) % 1;
      const rx = (26 + u * 165) * sc, ry = rx * 0.30;
      c.strokeStyle = `rgba(246,247,243,${(1 - u) * 0.55})`; c.lineWidth = 3.5 - u * 2;
      c.beginPath(); c.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); c.stroke();
      c.strokeStyle = `rgba(24,26,28,${(1 - u) * 0.28})`; c.lineWidth = 2;
      c.beginPath(); c.ellipse(cx, cy + 5, rx * 0.97, ry * 0.97, 0, 0, Math.PI * 2); c.stroke();
    }
  });
  // slow swirling current arcs travelling around the leg bases
  for (const [cx, cy] of [[798, 702], [1368, 708]]) {
    for (let i = 0; i < 3; i++) {
      const a0 = t * 0.35 + i * 2.1, rx = 90 + i * 55;
      c.strokeStyle = 'rgba(246,247,243,0.4)'; c.lineWidth = 3;
      c.beginPath(); c.ellipse(cx, cy, rx, rx * 0.3, 0, a0, a0 + 1.5); c.stroke();
      c.strokeStyle = 'rgba(24,26,28,0.22)';
      c.beginPath(); c.ellipse(cx, cy, rx * 0.9, rx * 0.27, 0, a0 + 2.4, a0 + 3.6); c.stroke();
    }
  }
  // teal reflection of the held shell shimmering on the water right of the ledge
  for (const d of reflDashes) {
    const a = (0.06 + 0.18 * (0.5 + 0.5 * Math.sin(t * 2.2 + d.ph))) * shellGlow;
    c.strokeStyle = d.horiz ? `rgba(74,230,196,${a})` : `rgba(16,176,144,${a * 0.85})`;
    c.lineWidth = d.horiz ? 3 : 2.4; c.lineCap = 'round';
    c.beginPath();
    if (d.horiz) { c.moveTo(d.x, d.y); c.lineTo(d.x + d.len, d.y); }
    else { c.moveTo(d.x + Math.sin(t * 1.7 + d.ph) * 3, d.y); c.lineTo(d.x + Math.sin(t * 1.7 + d.ph + 1) * 3, d.y + d.len); }
    c.stroke();
  }
  c.restore();
}

// ---------- tiny Linh + the glowing tortoise shell ----------
function drawRune(c, g, t) {
  const a = 0.6 + 0.4 * Math.sin(t * 2.3 + g.ph);
  c.save(); c.translate(g.x, g.y);
  c.strokeStyle = TEAL; c.globalAlpha = a; c.lineWidth = 3.6; c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath();
  if (g.type === 0) { c.ellipse(0, 0, g.s, g.s * 0.72, 0.2, 0, Math.PI * 2); }
  else if (g.type === 1) { c.moveTo(-g.s, 3); c.lineTo(-g.s * 0.35, -g.s * 0.7); c.lineTo(0, 3); c.lineTo(g.s * 0.35, -g.s * 0.7); c.lineTo(g.s, 3); }
  else if (g.type === 2) { c.moveTo(0, -g.s * 0.8); c.lineTo(g.s * 0.85, g.s * 0.6); c.lineTo(-g.s * 0.85, g.s * 0.6); c.closePath(); }
  else if (g.type === 3) { for (let i = -1; i <= 1; i++) { c.moveTo(i * g.s * 0.55, -g.s * 0.6); c.lineTo(i * g.s * 0.55, g.s * (0.2 + Math.abs(i) * 0.25)); } }
  else if (g.type === 4) { for (let i = 0; i < 5; i++) { const aa = i / 4 * Math.PI; c.moveTo(Math.cos(aa) * g.s - 2, -Math.sin(aa) * g.s * 0.5); c.lineTo(Math.cos(aa) * g.s + 2, -Math.sin(aa) * g.s * 0.5 + 1); } }
  else { c.arc(0, 0, g.s * 0.7, 0.4, 4.6); c.moveTo(g.s * 0.4, -g.s * 0.5); c.lineTo(g.s * 0.9, g.s * 0.5); }
  c.stroke();
  c.strokeStyle = TEAL_X; c.globalAlpha = a * 0.75; c.lineWidth = 1.4; c.stroke();
  c.globalAlpha = a; c.fillStyle = TEAL_B;
  c.beginPath(); c.arc(0, 0, 2.2, 0, Math.PI * 2); c.fill();
  c.restore();
}

function drawLinhShell(c, t) {
  const bob = Math.sin(t * 1.35) * 2.2;
  const shellBob = Math.sin(t * 1.6 + 0.6) * 3;
  const pulse = 0.7 + 0.3 * Math.sin(t * 2.4);
  // Linh drawn 1.15x about her feet and planted left (feet x=330 on the ledge top),
  // so she reads as a clear tiny figure against the pale water, shell held overhead
  c.save(); c.translate(330, 702); c.scale(1.15, 1.15); c.translate(-400, -702);
  // shell glow halo BEHIND the figure (robe stays pitch black; glow only spills on the sky/water)
  const haloG0 = c.createRadialGradient(SHELL_C[0], SHELL_C[1] - 30, 10, SHELL_C[0], SHELL_C[1] - 30, 230);
  haloG0.addColorStop(0, `rgba(16,176,144,${0.20 * pulse})`); haloG0.addColorStop(0.6, `rgba(16,176,144,${0.07 * pulse})`); haloG0.addColorStop(1, 'rgba(16,176,144,0)');
  c.fillStyle = haloG0; c.beginPath(); c.arc(SHELL_C[0], SHELL_C[1] - 30, 230, 0, Math.PI * 2); c.fill();
  ellipse(c, 402, 706, 98, 12, 'rgba(6,7,8,0.55)', 1);
  c.save(); c.translate(400, 702); c.rotate(Math.sin(t * 0.8) * 0.011); c.translate(-400, -702);
  // tattered sash streamers blowing left from the waist (narrow ribbons)
  const flut = Math.sin(t * 2.6) * 8;
  sil(c, [[362, 620], [302, 624 + flut * 0.3], [276, 640 + flut], [310, 644 + flut * 0.5], [358, 638]]);
  sil(c, [[364, 636], [316, 652 + flut * 0.6], [300, 672 + flut], [332, 668 + flut * 0.4], [364, 652]]);
  // robe/cloak mass ending above the ankles, then two planted legs with pale ledge between
  sil(c, [[322, 662], [336, 640], [350, 578], [366, 542], [404, 530], [442, 540], [456, 582], [462, 642], [472, 662], [446, 650], [420, 664], [392, 650], [364, 664], [340, 650]]);
  strokePath(c, [[364, 580], [358, 640], [364, 656]], { color: '#26282B', width: 9, alpha: 0.8, seed: 901, bristles: 7 });
  strokePath(c, [[406, 556], [404, 630], [410, 654]], { color: '#232527', width: 8, alpha: 0.8, seed: 902, bristles: 7 });
  strokePath(c, [[442, 592], [452, 640], [450, 656]], { color: '#2B2D30', width: 8, alpha: 0.75, seed: 903, bristles: 7 });
  sil(c, [[352, 614], [460, 608], [462, 636], [354, 642]], '#1B1D20'); // sash band
  rim(c, [[444, 548], [456, 596], [462, 650], [468, 660]], 3.5, 0.75, 904);
  rim(c, [[366, 546], [352, 600], [340, 650], [334, 660]], 3, 0.55, 905);
  sil(c, [[366, 656], [392, 656], [390, 698], [374, 698], [366, 674]]); // left leg + foot on ledge
  sil(c, [[416, 656], [442, 656], [446, 698], [428, 698], [420, 672]]); // right leg
  rim(c, [[370, 664], [374, 694]], 2.6, 0.55, 906);
  rim(c, [[442, 664], [444, 694]], 2.6, 0.55, 907);
  // raised billowing sleeves up to the shell rim (wide cloth, torn cuffs — no tube arms)
  c.save(); c.translate(0, shellBob * 0.55);
  sil(c, [[370, 552], [310, 524], [288, 472], [280, 428], [306, 414], [332, 442], [354, 500], [374, 542]]); // left sleeve, cuff at shell rim
  sil(c, [[440, 552], [500, 518], [522, 468], [530, 428], [504, 414], [478, 444], [456, 502], [436, 542]]); // right sleeve
  rim(c, [[296, 500], [284, 452], [288, 424]], 3.5, 0.8, 910);
  rim(c, [[516, 496], [526, 452], [522, 424]], 3.5, 0.8, 911);
  for (let i = 0; i < 3; i++) sil(c, [[284 + i * 10, 422], [290 + i * 10, 408], [298 + i * 10, 421]]);
  for (let i = 0; i < 3; i++) sil(c, [[502 + i * 10, 422], [508 + i * 10, 408], [516 + i * 10, 421]]);
  // fold strokes inside the sleeves so the cloth reads as cloth, not sails
  strokePath(c, [[344, 530], [316, 486], [302, 452]], { color: '#2B2D30', width: 8, alpha: 0.75, seed: 912, bristles: 6 });
  strokePath(c, [[470, 528], [496, 484], [510, 450]], { color: '#2B2D30', width: 8, alpha: 0.75, seed: 913, bristles: 6 });
  // teal light spilling onto the sleeve tops near the shell
  line(c, [[288, 430], [302, 452]], TEAL, 4, 0.4 * pulse);
  line(c, [[526, 432], [514, 454]], TEAL, 4, 0.4 * pulse);
  c.restore();
  // head from behind/three-quarter: wide bob-hair mass rim-lit on both edges,
  // a hint of upturned profile at the right edge, strands streaming into the pale water light
  c.save(); c.translate(0, bob - 8);
  // bob hair mass, rounded with a subtly uneven lower edge
  traceSmooth(c, [[382, 462], [396, 448], [418, 444], [436, 454], [447, 472], [450, 498], [442, 522], [428, 536], [410, 540], [394, 534], [382, 518], [376, 496], [377, 476]]);
  c.fillStyle = '#17181B'; c.fill();
  rim(c, [[384, 460], [378, 492], [386, 522]], 3.5, 0.7, 920);
  rim(c, [[443, 468], [448, 498], [441, 526]], 3.5, 0.8, 921);
  rim(c, [[446, 492], [456, 504], [448, 514]], 2.8, 0.85, 922); // nose profile hint
  rim(c, [[392, 534], [410, 544], [430, 538]], 2.8, 0.55, 923); // shoulder line under the hair separates head from robe
  line(c, [[446, 480], [450, 504]], TEAL_B, 2.5, 0.4 * pulse); // shell-light on the hair edge
  sil(c, [[398, 450], [404, 432], [416, 428], [422, 442], [412, 454]]); // loosened topknot tuft
  c.restore(); // head
  // ---- the held tortoise shell: dark dome, glowing teal rim + runes ----
  c.save(); c.translate(SHELL_C[0], SHELL_C[1] - 30 + shellBob); c.rotate(-0.05 + Math.sin(t * 1.3) * 0.02); c.scale(0.94, 0.94);
  const haloG = c.createRadialGradient(0, -10, 10, 0, -10, 190);
  haloG.addColorStop(0, `rgba(16,176,144,${0.16 * pulse})`); haloG.addColorStop(1, 'rgba(16,176,144,0)');
  c.fillStyle = haloG; c.beginPath(); c.arc(0, -10, 190, 0, Math.PI * 2); c.fill();
  const shellPts = [[-138, 28], [-122, -28], [-82, -70], [-32, -90], [32, -90], [82, -70], [122, -28], [138, 28], [92, 52], [0, 62], [-92, 52]];
  const sg = c.createLinearGradient(0, -92, 0, 62);
  sg.addColorStop(0, '#0E3A30'); sg.addColorStop(0.45, '#0A211C'); sg.addColorStop(1, '#0A0C0B');
  traceSmooth(c, shellPts); c.fillStyle = sg; c.fill();
  c.save(); traceSmooth(c, shellPts); c.clip();
  for (const k of [0.82, 0.62, 0.42]) {
    c.strokeStyle = 'rgba(4,6,6,0.6)'; c.lineWidth = 4;
    c.beginPath(); c.ellipse(0, 58, 138 * k, 150 * k, 0, Math.PI, Math.PI * 2); c.stroke();
    c.strokeStyle = `rgba(74,230,196,${0.20 * pulse})`; c.lineWidth = 1.6;
    c.beginPath(); c.ellipse(0, 54, 138 * k, 150 * k - 4, 0, Math.PI * 1.08, Math.PI * 1.92); c.stroke();
  }
  for (const deg of [-165, -140, -115, -90, -65, -40, -15]) {
    const a = deg * Math.PI / 180;
    line(c, [[Math.cos(a) * 138 * 0.35, 58 + Math.sin(a) * 150 * 0.35], [Math.cos(a) * 136, 58 + Math.sin(a) * 148]], 'rgba(4,6,6,0.55)', 4);
  }
  for (const g of runeGlyphs) drawRune(c, g, t);
  c.restore();
  // glowing rim: thick teal along the lower edge, bright core
  c.strokeStyle = TEAL; c.globalAlpha = 0.75 + 0.25 * pulse; c.lineWidth = 6; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-134, 26);
  c.quadraticCurveTo(-70, 54, 0, 60); c.quadraticCurveTo(70, 54, 134, 26); c.stroke();
  c.strokeStyle = TEAL_X; c.lineWidth = 2; c.globalAlpha = 0.8 * pulse;
  c.beginPath(); c.moveTo(-130, 24); c.quadraticCurveTo(-70, 50, 0, 56); c.quadraticCurveTo(70, 50, 130, 24); c.stroke();
  c.globalAlpha = 1;
  // black hands gripping the rim ends (silhouettes over the glow, rim-lit knuckles)
  const handGrip = (hx, flip) => {
    c.save(); c.translate(hx, 30); c.scale(flip, 1);
    sil(c, [[-14, -14], [7, -18], [15, -4], [11, 13], [-2, 19], [-13, 9]]);
    sil(c, [[-7, -14], [-11, -26], [-4, -29], [0, -15]]);
    sil(c, [[3, -16], [3, -28], [10, -28], [10, -14]]);
    rim(c, [[-10, -16], [-5, -26]], 2.4, 0.8, 940 + hx);
    line(c, [[-6, -12], [4, -14]], TEAL_B, 2.5, 0.55 * pulse);
    c.restore();
  };
  handGrip(-118, 1); handGrip(118, -1);
  c.restore(); // shell
  c.restore(); // Linh sway
  c.restore(); // Linh scale/plant wrap
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  const prog = easeInOutCubic(tt / 6);           // pull-back 1.62x close -> 1.0 wide
  const shellGlow = 0.65 + 0.35 * Math.sin(tt * 2.4) * 0.5 + 0.2 * ss(0, 6, tt);
  const bleed = clamp(1 - tt / 0.35, 0, 1);

  ctx.fillStyle = '#C9CCCE'; ctx.fillRect(0, 0, W, H);
  drawLayer(skyLayer, 0.35, prog);
  drawLayer(farLayer, 0.55, prog);

  // bright mist glow behind the turtle dome (separates the black mass from the pale sky)
  camIn(0.7, prog);
  ctx.save(); ctx.globalAlpha = 0.55; ctx.drawImage(mistLight, 480, 120, 1250, 520); ctx.restore();
  for (const m of mistsMid) {
    const x = m.x + Math.sin(tt * 0.18 + m.ph) * 65 - prog * 30;
    ctx.save(); ctx.globalAlpha = m.a * 0.45;
    ctx.drawImage(m.dark ? mistDark : mistLight, x - m.w / 2, m.y - 55, m.w, m.w * 0.32);
    ctx.restore();
  }
  ctx.restore();

  drawLayer(waterLayer, 0.78, prog);

  camIn(0.82, prog); drawTurtle(ctx, tt, prog); ctx.restore();
  camIn(0.95, prog); drawWaterFront(ctx, tt, shellGlow); ctx.restore();

  drawLayer(ledgeLayer, 1.12, prog);
  camIn(1.12, prog); drawLinhShell(ctx, tt); ctx.restore();

  // rising teal sparks off the shell (foreground plane, drift with Linh's layer)
  camIn(1.12, prog);
  for (const s of sparks) {
    const u = (tt * s.sp + s.ph) % 1;
    const x = 336 + s.ox + Math.sin(tt * 1.6 + s.sPh) * s.sway * u; // world shell centre after Linh scale-wrap
    const y = 337 - 20 - u * 210;
    ctx.globalAlpha = (1 - u) * (0.45 + 0.4 * Math.sin(tt * 3 + s.sPh)) * shellGlow;
    ctx.fillStyle = TEAL_B;
    ctx.beginPath(); ctx.arc(x, y, s.r, 0, Math.PI * 2); ctx.fill();
  }
  ctx.globalAlpha = 1; ctx.restore();

  camIn(1.25, prog);
  for (const m of mistsLow) {
    const x = m.x + Math.sin(tt * 0.16 + m.ph) * 75;
    ctx.save(); ctx.globalAlpha = m.a * 0.5 * (0.78 + 0.22 * Math.sin(tt * 0.6 + m.ph));
    ctx.drawImage(mistLight, x - m.w / 2, m.y - 45, m.w, m.w * 0.3);
    ctx.restore();
  }
  ctx.restore();

  drawLayer(foregroundLayer, 1.35, prog);

  // drifting ink motes in the pale (screen space)
  ctx.save();
  for (const m of motes) {
    const x = (m.x + Math.sin(tt * m.sp + m.ph) * 24) % W;
    const y = m.y + Math.sin(tt * m.sp * 0.7 + m.ph * 2) * 14;
    ctx.globalAlpha = 0.22 + 0.25 * (0.5 + 0.5 * Math.sin(tt * 1.8 + m.ph));
    ctx.fillStyle = '#2E3033';
    ctx.beginPath(); ctx.arc(x < 0 ? x + W : x, y, m.r, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();

  // opening ink-bleed, short so the close-up reads immediately
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(9,10,11,${bleed * 0.5})`; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.globalAlpha = bleed * 0.45;
    ctx.drawImage(mistDark, 300, 220, 1300, 420);
    ctx.restore();
  }

  drawInkVignette(ctx, W, H, 0.36);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.14;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();

  // calligraphy card revealed by the pull-back: dark ink on pale mist, teal seal
  drawCalligraphyCard(ctx, 298, 122, ['Xứ Thanh', 'Giang'], {
    progress: ss(3.2, 4.4, tt),
    inkColor: '#151619', shadowColor: 'rgba(250,250,246,0.5)',
    sealColor: TEAL, sealText: 'TƯỞNG', fontSize: 76, align: 'center',
  });
};

window.renderAt(0);
window.SHOT_READY = true;
