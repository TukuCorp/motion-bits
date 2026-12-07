// bn-s09 "Gặp Cuội Dưới Trăng" — Bình Ngô thủy mặc, 1920x824, 5.0s, 24fps.
// High-key pale silver-mist (#B8BCBE->#E6E7E4), huge pale moon, pitch-black (#0B0C0D)
// angular sumi-e silhouettes (Linh + Chú Cuội) on a dark rocky ridge, thin white rim-light.
// ONLY accent: hero teal #10B090 (Linh's ribbon, Cuội's lantern core+glow, calligraphy seal).
// Slow serene pull-back, drifting multi-plane mist. Deterministic renderAt(t): all seeded at init.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush,
  drawCalligraphyCard, drawInkVignette, drawFlowingRibbon,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, MX = 260, MY = 140;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const INK = '#0B0C0D';
const TEAL = '#10B090', TEAL_B = '#4AE6C4', TEAL_D = '#0B6E5B';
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
function sil(c, pts, fill = INK) { tracePoly(c, pts); c.fillStyle = fill; c.fill(); }
function silSmooth(c, pts, fill = INK) { traceSmooth(c, pts); c.fillStyle = fill; c.fill(); }
function strokePath(c, pts, { color = '#101112', width = 6, alpha = 0.9, seed = 3, bristles = 9 } = {}) {
  c.save(); c.globalAlpha = alpha;
  drawDryBrush(c, pts, { width, color, alpha: 1, seed, bristles, taper: true });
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
const mistLight = makePuffSprite(640, 220, 'rgba(246,247,243,0.22)', 31);
const mistDark = makePuffSprite(640, 220, 'rgba(70,73,76,0.16)', 37, true);
const paperTex = createPaperTexture(W, H, 101);
// pre-rendered vignette sprite (drawn as a cheap blit per frame instead of a full-screen gradient)
const vignetteSprite = (() => {
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  drawInkVignette(c.getContext('2d'), W, H, 0.30);
  return c;
})();

// ---------- precomputed deterministic detail ----------
const mistsMid = [], mistsLow = [], motes = [], lanternMotes = [];
{
  const rng = mulberry32(909);
  for (let i = 0; i < 8; i++) mistsMid.push({ x: rng() * W, y: 540 + rng() * 120, w: 460 + rng() * 440, a: 0.4 + rng() * 0.3, sp: 5 + rng() * 9, ph: rng() * 7, dark: rng() > 0.7 });
  for (let i = 0; i < 7; i++) mistsLow.push({ x: rng() * W, y: 665 + rng() * 110, w: 420 + rng() * 380, a: 0.45 + rng() * 0.3, sp: 7 + rng() * 11, ph: rng() * 7 });
  for (let i = 0; i < 34; i++) motes.push({ x: 200 + rng() * 1500, y: 160 + rng() * 520, r: 0.8 + rng() * 1.8, ph: rng() * 7, sp: 0.4 + rng() * 1.0 });
  for (let i = 0; i < 14; i++) lanternMotes.push({ x: 880 + rng() * 150, y: 520 + rng() * 160, r: 1 + rng() * 2.2, ph: rng() * 7, sp: 0.8 + rng() * 1.6 });
}
const ridgeCrest = [[-MX, 780], [80, 742], [300, 714], [470, 728], [650, 692], [810, 680], [905, 696], [1050, 682], [1240, 704], [1420, 726], [1640, 716], [1850, 756], [W + MX, 800]];

// ---------- static layers ----------
function makeLayer(drawFn) {
  const c = document.createElement('canvas'); c.width = W + MX * 2; c.height = H + MY * 2;
  const g = c.getContext('2d'); g.translate(MX, MY); drawFn(g); return c;
}
function stoneHatch(c, x0, y0, x1, y1, seed, n) {
  const rng = mulberry32(seed);
  c.save();
  for (let i = 0; i < n; i++) {
    const x = x0 + rng() * (x1 - x0), y = y0 + rng() * (y1 - y0), len = 8 + rng() * 32;
    const isL = rng() > 0.48;
    c.strokeStyle = isL ? `rgba(238,239,235,${0.10 * rng()})` : `rgba(8,9,10,${0.20 * rng()})`;
    c.lineWidth = 1 + rng() * 2.4;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + len * (rng() - 0.3), y + (rng() - 0.5) * 7); c.stroke();
  }
  c.restore();
}

const skyLayer = makeLayer((c) => {
  const g = c.createLinearGradient(0, -MY, 0, H);
  g.addColorStop(0, '#B8BCBE'); g.addColorStop(0.42, '#CCCFCC'); g.addColorStop(0.75, '#DEDFDA'); g.addColorStop(1, '#E6E7E2');
  c.fillStyle = g; c.fillRect(-MX, -MY, W + MX * 2, H + MY * 2);
  // dark ink clouds banking top-right / top-centre (left sky stays clean for the calligraphy card)
  drawInkWash(c, 1420, 60, 640, 130, 'rgba(52,54,57,0.38)', 11, 10);
  drawInkWash(c, 900, 40, 520, 110, 'rgba(58,60,63,0.26)', 12, 9);
  drawInkWash(c, 1780, 150, 420, 100, 'rgba(60,62,65,0.24)', 14, 8);
  const srng = mulberry32(15);
  for (let i = 0; i < 7; i++) {
    const y = 36 + srng() * 120, x0 = 700 + srng() * 1050;
    strokePath(c, [[x0, y], [x0 + 200 + srng() * 240, y + (srng() - 0.5) * 20], [x0 + 380 + srng() * 260, y + (srng() - 0.5) * 26]],
      { color: '#404245', width: 8 + srng() * 10, alpha: 0.14 + srng() * 0.12, seed: 100 + i, bristles: 9 });
  }
  // huge luminous pale moon, centre-right, brighter than the sky
  const mx = 1330, my = 288, mr = 302;
  const halo = c.createRadialGradient(mx, my, mr * 0.6, mx, my, mr * 1.9);
  halo.addColorStop(0, 'rgba(252,251,245,0.55)'); halo.addColorStop(1, 'rgba(252,251,245,0)');
  c.fillStyle = halo; c.fillRect(mx - mr * 2, my - mr * 2, mr * 4, mr * 4);
  c.save();
  c.beginPath(); c.arc(mx, my, mr, 0, Math.PI * 2); c.clip();
  const mg = c.createLinearGradient(mx - mr, my - mr, mx + mr, my + mr);
  mg.addColorStop(0, '#FBFAF4'); mg.addColorStop(0.65, '#EDEAE0'); mg.addColorStop(1, '#DCD9CC');
  c.fillStyle = mg; c.fillRect(mx - mr, my - mr, mr * 2, mr * 2);
  const mrng = mulberry32(18);
  for (let i = 0; i < 22; i++) {
    const x = mx + (mrng() - 0.5) * mr * 1.7, y = my + (mrng() - 0.5) * mr * 1.7, r = 14 + mrng() * 58;
    const bg = c.createRadialGradient(x, y, 2, x, y, r);
    bg.addColorStop(0, `rgba(152,154,150,${0.07 + mrng() * 0.13})`); bg.addColorStop(1, 'rgba(152,154,150,0)');
    c.fillStyle = bg; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fill();
  }
  // ink-cloud band drifting across the moon's lower third
  drawInkWash(c, mx - 60, my + 165, 300, 60, 'rgba(70,72,75,0.32)', 19, 8);
  strokePath(c, [[mx - 240, my + 154], [mx - 40, my + 172], [mx + 140, my + 160]], { color: '#595B5E', width: 13, alpha: 0.28, seed: 20, bristles: 8 });
  c.restore();
  c.save(); c.strokeStyle = 'rgba(96,98,100,0.30)'; c.lineWidth = 2.5;
  c.beginPath(); c.arc(mx, my, mr, Math.PI * 0.9, Math.PI * 1.75); c.stroke(); c.restore();
  // faint ink specks + three distant birds left of the figures (clear of the card)
  const rng = mulberry32(17);
  for (let i = 0; i < 80; i++) {
    const x = rng() * W, y = rng() * H * 0.62;
    c.fillStyle = `rgba(30,31,33,${0.08 + rng() * 0.26})`;
    c.beginPath(); c.arc(x, y, 0.6 + rng() * 1.3, 0, Math.PI * 2); c.fill();
  }
  for (const [x, y, s] of [[520, 345, 11], [585, 322, 8], [645, 352, 9]]) {
    c.strokeStyle = 'rgba(24,25,27,0.75)'; c.lineWidth = 2.2; c.lineCap = 'round';
    c.beginPath(); c.moveTo(x - s, y); c.quadraticCurveTo(x - s * 0.3, y - s * 0.55, x, y); c.quadraticCurveTo(x + s * 0.3, y - s * 0.55, x + s, y); c.stroke();
  }
  // paper grain baked into the sky once (instead of a full-screen blend every frame)
  c.save(); c.globalAlpha = 0.16; c.drawImage(paperTex, 0, 0); c.restore();
});

const distantLayer = makeLayer((c) => {
  // far pale mountain ridges: smooth rolling sumi-e ridges (no triangles), low so sky + moon stay clean
  const farRidge = (baseY, peakY, col, seed) => {
    const rng = mulberry32(seed);
    const pts = [[-MX, H + MY], [-MX, baseY - 18]];
    let x = -MX;
    while (x < W + MX) {
      const stepW = 240 + rng() * 200;
      const y = peakY + rng() * (baseY - peakY) * 0.55;
      pts.push([x + stepW * 0.5, y]);
      pts.push([x + stepW, baseY - 10 - rng() * 22]);
      x += stepW;
    }
    pts.push([W + MX, baseY - 14], [W + MX, H + MY]);
    traceSmooth(c, pts); c.fillStyle = col; c.fill();
  };
  farRidge(618, 516, '#AEB1B2', 21);
  farRidge(634, 552, '#9FA2A4', 22);
  // far shore hill (right): Làng Đa sits on it, dissolving into mist
  sil(c, [[1180, 640], [1300, 592], [1480, 574], [1680, 566], [1880, 578], [2020, 600], [2180, 640], [2180, 760], [1180, 760]], '#7E8184');
  drawInkWash(c, 1520, 600, 520, 70, 'rgba(232,234,230,0.30)', 23, 8);
  // village houses: small angular thatched roofs, mist-faded greys (no windows lit — lantern is the only light)
  const house = (hx, baseY, w, h, col, roofCol) => {
    c.save(); c.globalAlpha = 0.92;
    sil(c, [[hx - w / 2, baseY], [hx - w / 2, baseY - h], [hx + w / 2, baseY - h], [hx + w / 2, baseY]], col);
    sil(c, [[hx - w * 0.68, baseY - h + 4], [hx - w * 0.44, baseY - h - h * 0.62], [hx + w * 0.44, baseY - h - h * 0.62], [hx + w * 0.68, baseY - h + 4], [hx + w * 0.52, baseY - h + 12], [hx - w * 0.52, baseY - h + 12]], roofCol);
    c.fillStyle = '#2B2D30'; c.fillRect(hx - w * 0.09, baseY - h * 0.55, w * 0.18, h * 0.55);
    c.restore();
  };
  house(1385, 590, 172, 70, '#63666A', '#2E3033');
  house(1538, 596, 134, 56, '#6E7174', '#36383B');
  house(1658, 592, 104, 48, '#787B7E', '#3F4245');
  drawInkWash(c, 1500, 578, 430, 46, 'rgba(236,238,234,0.22)', 24, 7);
  // banyan: main trunk + secondary aerial trunks reaching the shore, staggered jagged leaf clusters with moon gaps between
  const bx = 1762;
  sil(c, [[bx - 24, 588], [bx - 12, 500], [bx - 5, 468], [bx + 12, 468], [bx + 17, 502], [bx + 26, 588], [bx + 42, 594], [bx + 18, 574], [bx - 24, 574], [bx - 40, 594]]); // trunk + root flare
  line(c, [[bx - 88, 588], [bx - 96, 452]], '#2A2C2E', 9);   // aerial trunk left
  line(c, [[bx + 84, 588], [bx + 92, 446]], '#2A2C2E', 8);   // aerial trunk right
  line(c, [[bx - 4, 480], [bx - 104, 436]], '#222426', 11);
  line(c, [[bx + 2, 474], [bx + 88, 424]], '#222426', 10);
  line(c, [[bx, 470], [bx - 24, 414]], '#222426', 10);
  line(c, [[bx - 8, 488], [bx - 140, 458]], '#222426', 7);
  line(c, [[bx + 8, 484], [bx + 136, 454]], '#222426', 7);
  const canopyRng = mulberry32(61);
  const clusters = [[bx - 118, 424, 66, 38], [bx - 30, 390, 78, 44], [bx + 66, 412, 68, 40], [bx - 2, 442, 84, 38], [bx - 156, 452, 44, 26], [bx + 120, 444, 50, 28]];
  for (const [cx2, cy2, rx, ry] of clusters) {
    const pts = [];
    const n = 14;
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2;
      const rr = 0.66 + canopyRng() * 0.52;
      pts.push([cx2 + Math.cos(a) * rx * rr, cy2 + Math.sin(a) * ry * rr]);
    }
    tracePoly(c, pts); c.fillStyle = '#2C2E30'; c.fill();
    // dripping leaf points along the cluster's underside
    for (let d = 0; d < 3; d++) {
      const dx2 = cx2 - rx * 0.5 + d * rx * 0.5 + (canopyRng() - 0.5) * 14;
      sil(c, [[dx2 - 9, cy2 + ry * 0.55], [dx2 + 9, cy2 + ry * 0.55], [dx2 + (canopyRng() - 0.5) * 8, cy2 + ry + 12 + canopyRng() * 10]], '#2C2E30');
    }
  }
  // hanging aerial roots: thin verticals fading into the mist at the shore
  const rr2 = mulberry32(62);
  for (let i = 0; i < 13; i++) {
    const x = bx - 158 + i * 26 + (rr2() - 0.5) * 12;
    const len = 44 + rr2() * 76;
    line(c, [[x, 456 + rr2() * 16], [x + (rr2() - 0.5) * 8, 456 + len]], '#333638', 2.4, 0.65);
  }
  drawInkWash(c, bx, 564, 290, 52, 'rgba(238,239,235,0.24)', 63, 7);
});

const ridgeLayer = makeLayer((c) => {
  // dark rocky ink ridge: angular crest, faceted rock faces, mist-faded base
  c.beginPath();
  c.moveTo(ridgeCrest[0][0], ridgeCrest[0][1]);
  for (const p of ridgeCrest) c.lineTo(p[0], p[1]);
  c.lineTo(W + MX, H + MY); c.lineTo(-MX, H + MY); c.closePath();
  const g = c.createLinearGradient(0, 650, 0, H + MY);
  g.addColorStop(0, '#0B0C0D'); g.addColorStop(0.55, '#141618'); g.addColorStop(1, '#1E2023');
  c.fillStyle = g; c.fill();
  c.save();
  c.beginPath();
  c.moveTo(ridgeCrest[0][0], ridgeCrest[0][1]);
  for (const p of ridgeCrest) c.lineTo(p[0], p[1]);
  c.lineTo(W + MX, H + MY); c.lineTo(-MX, H + MY); c.closePath(); c.clip();
  // rock facet planes (lifted-value angular faces)
  const facets = [
    [[-60, 790], [300, 716], [470, 760], [380, 840], [60, 880]],
    [[520, 700], [760, 682], [900, 740], [720, 830], [560, 800]],
    [[980, 700], [1240, 712], [1330, 790], [1090, 850], [980, 780]],
    [[1440, 760], [1720, 780], [1880, 850], [1560, 920], [1440, 850]],
    [[120, 830], [520, 790], [700, 870], [420, 950], [140, 930]],
  ];
  const facetCols = ['rgba(78,82,85,0.13)', 'rgba(66,70,73,0.12)', 'rgba(84,87,90,0.11)', 'rgba(60,63,66,0.13)', 'rgba(72,75,78,0.11)'];
  facets.forEach((f, i) => sil(c, f, facetCols[i % facetCols.length]));
  stoneHatch(c, -MX, 660, W + MX, H + MY, 71, 900);
  // dry-brush rock cracks
  const crackRng = mulberry32(72);
  for (let i = 0; i < 10; i++) {
    let x = crackRng() * W, y = 700 + crackRng() * 100;
    const pts = [[x, y]];
    for (let sIdx = 0; sIdx < 3; sIdx++) { x += (crackRng() - 0.5) * 70; y += 16 + crackRng() * 26; pts.push([x, y]); }
    strokePath(c, pts, { color: '#3C3F42', width: 3.5 + crackRng() * 3.5, alpha: 0.3, seed: 300 + i, bristles: 6 });
  }
  // mist eating the ridge base
  drawInkWash(c, 500, 828, 700, 100, 'rgba(234,236,232,0.16)', 73, 8);
  drawInkWash(c, 1500, 838, 640, 100, 'rgba(234,236,232,0.15)', 74, 8);
  c.restore();
  // moonlit rim along the crest, brightest behind the figures' promontory
  rim(c, ridgeCrest.slice(4, 8), 2.6, 0.38, 75);
  line(c, [ridgeCrest[0], ridgeCrest[1], ridgeCrest[2]], 'rgba(236,237,231,0.30)', 2.5);
  line(c, [ridgeCrest[5], ridgeCrest[6], ridgeCrest[7]], 'rgba(236,237,231,0.28)', 2.5);
});

const foregroundLayer = makeLayer((c) => {
  // near rock lips bottom corners, grounding the frame
  sil(c, [[-MX, H + MY], [-MX, 800], [60, 782], [300, 818], [430, 856], [470, H + MY]]);
  sil(c, [[W + MX, H + MY], [W + MX, 812], [1840, 796], [1640, 832], [1520, 868], [1500, H + MY]]);
  line(c, [[-MX, 800], [60, 782], [300, 818]], 'rgba(236,237,231,0.35)', 3);
  line(c, [[W + MX, 812], [1840, 796], [1640, 832]], 'rgba(236,237,231,0.30)', 3);
  stoneHatch(c, -MX, 780, 480, H + MY, 81, 160);
  stoneHatch(c, 1480, 790, W + MX, H + MY, 82, 160);
});

// ---------- camera helpers: slow pull-back (start tighter, settle wider) ----------
function drawLayerImage(layer, factor, prog, focusX = 1000, focusY = 470) {
  const s = 1 + (1 - prog) * 0.15 * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-focusX + (1 - prog) * 30 * factor, -focusY + (1 - prog) * 12 * factor);
  ctx.translate(-MX, -MY);
  ctx.drawImage(layer, 0, 0);
  ctx.restore();
}
function camTransform(factor, prog, focusX = 1000, focusY = 470) {
  const s = 1 + (1 - prog) * 0.15 * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-focusX + (1 - prog) * 30 * factor, -focusY + (1 - prog) * 12 * factor);
}

// ---------- Linh: young woman in profile, windswept bob, tattered cloak, teal ribbon ----------
function drawLinh(c, t) {
  const sway = Math.sin(t * 0.9) * 3;
  c.save(); c.translate(sway, Math.sin(t * 1.15 + 0.6) * 2);
  // teal ribbon streaming left from her shoulder/neck, fluttering (behind the body)
  drawFlowingRibbon(c, 824, 474, t, { length: 300, width: 25, dir: -1, speed: 2.6, amp: 20, seed: 13 });
  // cloak/dress mass, angular, torn zigzag hem at the crest
  sil(c, [[766, 696], [754, 606], [768, 532], [792, 472], [828, 444], [862, 468], [874, 538], [882, 618], [890, 696], [862, 706], [840, 686], [818, 708], [794, 686], [776, 706]]);
  strokePath(c, [[796, 520], [788, 625], [794, 700]], { color: '#26282B', width: 9, alpha: 0.8, seed: 211, bristles: 7 });
  strokePath(c, [[842, 500], [848, 620], [844, 700]], { color: '#232527', width: 8, alpha: 0.8, seed: 212, bristles: 7 });
  // cloak tail streaming left-down, fused into the dress mass (short, so it reads as cloth not a fin)
  sil(c, [[776, 552], [738, 582], [720, 624], [742, 626], [764, 596]]);
  rim(c, [[862, 468], [874, 538], [882, 618], [888, 694]], 4, 0.8, 214); // moon-side edge
  // near arm: billowing sleeve reaching gently toward the lantern, torn cuff
  const reach = Math.sin(t * 1.3) * 3;
  sil(c, [[846, 484], [884, 520], [902, 568], [896, 612], [876, 620], [868, 578], [850, 528]]);
  sil(c, [[896, 604], [912, 612], [908, 630], [892, 626]]);
  rim(c, [[884, 520], [900, 566], [896, 606]], 3, 0.7, 215);
  // ---- head in right profile: angular brow/nose/chin, no facial features, pure silhouette ----
  const hy = Math.sin(t * 1.05 + 1) * 1.6;
  c.save(); c.translate(0, hy);
  // solid head/neck mass bridging hair to profile (no pale gap inside the bob)
  sil(c, [[796, 462], [800, 384], [828, 356], [858, 368], [876, 402], [884, 452], [866, 496], [840, 508], [816, 494], [802, 466]]);
  // windswept bob hair: mass over crown/back, jagged bob spikes at the nape
  sil(c, [[788, 462], [790, 396], [812, 362], [846, 352], [872, 374], [880, 404], [862, 412], [852, 390], [834, 376], [818, 392], [814, 428], [820, 458], [806, 474], [796, 474]]);
  sil(c, [[792, 452], [776, 468], [788, 478], [800, 462]]);
  sil(c, [[802, 466], [792, 486], [806, 488], [812, 470]]);
  sil(c, [[790, 420], [768, 428], [782, 444], [796, 436]]);
  // face profile silhouette thrust right: forehead, pointed nose, small chin
  sil(c, [[842, 366], [866, 390], [872, 414], [892, 444], [894, 454], [876, 460], [880, 476], [870, 494], [852, 504], [832, 500], [822, 478], [820, 430]]);
  rim(c, [[848, 374], [868, 398], [870, 416], [889, 446]], 3.2, 0.85, 221); // brow->nose moon rim
  rim(c, [[876, 462], [878, 478], [866, 494]], 2.6, 0.6, 222);
  rim(c, [[814, 364], [846, 354], [870, 374]], 3, 0.6, 223); // crown rim
  // two short tapered locks at the nape, angled down-back with the wind (kept small so the bob silhouette stays clean)
  for (let i = 0; i < 2; i++) {
    const y0 = 430 + i * 20;
    const wob = Math.sin(t * 2.2 + i * 1.3) * 4;
    sil(c, [[804, y0 - 8], [772 - i * 3, y0 - 2 + wob * 0.4], [752 - i * 6, y0 + 14 + wob], [778 - i * 3, y0 + 12 + wob * 0.5], [802, y0 + 8]]);
  }
  c.restore();
  c.restore();
}

// ---------- Chú Cuội: tall hunched elder, pointed beard, one arm pointing to Làng Đa, lantern in the other ----------
function drawCuoi(c, t) {
  const sway = Math.sin(t * 0.8 + 0.4) * 2.5;
  c.save(); c.translate(sway, Math.sin(t * 1.0) * 2);
  // robe mass, angular, torn hem on the crest
  sil(c, [[922, 692], [916, 584], [934, 484], [968, 408], [1008, 382], [1054, 404], [1080, 482], [1092, 582], [1100, 692], [1070, 704], [1046, 684], [1016, 706], [986, 684], [956, 704]]);
  strokePath(c, [[968, 470], [956, 590], [962, 696]], { color: '#26282B', width: 9, alpha: 0.8, seed: 241, bristles: 7 });
  strokePath(c, [[1030, 450], [1034, 590], [1028, 700]], { color: '#232527', width: 8, alpha: 0.8, seed: 242, bristles: 7 });
  strokePath(c, [[1072, 500], [1082, 610], [1078, 698]], { color: '#2B2D30', width: 8, alpha: 0.7, seed: 243, bristles: 7 });
  rim(c, [[1080, 482], [1092, 582], [1098, 690]], 4, 0.8, 244); // moon-side robe edge
  rim(c, [[1008, 382], [1054, 404], [1080, 482]], 3.5, 0.6, 245);
  // sash band hinted in lifted value
  sil(c, [[936, 556], [1082, 544], [1086, 580], [940, 594]], '#1B1D20');
  // lantern arm: forearm sleeve coming down the front, hand above the lantern handle
  sil(c, [[984, 482], [954, 538], [944, 568], [962, 584], [982, 556], [1000, 512]]);
  sil(c, [[944, 560], [966, 556], [970, 576], [950, 584]]);
  rim(c, [[984, 486], [960, 540], [950, 566]], 2.8, 0.55, 246);
  // pointing arm (right): sleeve tapering strongly to the wrist, tilted down toward distant Làng Đa
  const bob = Math.sin(t * 1.25) * 4;
  c.save(); c.translate(0, bob);
  sil(c, [[1048, 418], [1140, 426], [1206, 446], [1222, 464], [1214, 484], [1134, 488], [1054, 484]]);
  rim(c, [[1062, 428], [1146, 434]], 3.2, 0.7, 251);
  strokePath(c, [[1078, 466], [1148, 470], [1206, 474]], { color: '#26282B', width: 7, alpha: 0.6, seed: 252, bristles: 7 });
  // pointing hand silhouette: compact palm + one long index extended down-right toward the village
  sil(c, [[1212, 452], [1238, 456], [1250, 470], [1244, 488], [1222, 492], [1210, 472]]);
  sil(c, [[1240, 462], [1284, 476], [1300, 484], [1284, 490], [1242, 480]]); // index extended right-down
  rim(c, [[1218, 456], [1240, 459], [1250, 470]], 2.2, 0.6, 253);
  rim(c, [[1242, 464], [1282, 478], [1296, 485]], 2.2, 0.7, 254);
  c.restore();
  // ---- head in right profile: bald dome, jutting nose, long pointed beard over the chest ----
  const hy = Math.sin(t * 0.95 + 1.2) * 1.6;
  c.save(); c.translate(0, hy);
  sil(c, [[982, 352], [1006, 318], [1042, 322], [1064, 352], [1068, 366], [1090, 392], [1092, 402], [1072, 408], [1076, 424], [1068, 442], [1046, 446], [1028, 428], [1012, 402], [992, 388]]);
  // two short side locks under the bald crown, angled down-back (small, integrated with the head mass)
  for (let i = 0; i < 2; i++) {
    const y0 = 358 + i * 18;
    const wob = Math.sin(t * 1.9 + i * 1.5) * 3;
    sil(c, [[990, y0 - 7], [964 - i * 3, y0 - 1 + wob * 0.4], [946 - i * 5, y0 + 12 + wob], [966 - i * 3, y0 + 10 + wob * 0.5], [988, y0 + 7]]);
  }
  rim(c, [[1004, 322], [1040, 326], [1062, 350]], 3.2, 0.75, 265); // bald dome rim
  rim(c, [[1064, 358], [1086, 390], [1088, 400]], 3, 0.85, 266);     // brow->nose rim
  // long beard: pointed mass spilling down the chest, strand strokes, moon rim on its right edge
  sil(c, [[1032, 424], [1068, 440], [1074, 486], [1060, 542], [1048, 556], [1038, 496], [1030, 458]]);
  for (let i = 0; i < 5; i++) {
    const bx = 1040 + i * 6;
    strokePath(c, [[bx, 448], [bx + 1, 496], [bx - 3 + Math.sin(t * 1.5 + i) * 3, 536 - (i % 3) * 9]], { color: '#3A3D40', width: 3.2, alpha: 0.35, seed: 271 + i, bristles: 5 });
  }
  rim(c, [[1070, 452], [1072, 498], [1058, 548]], 3, 0.65, 272);
  c.restore();
  c.restore();
}

function drawLantern(c, t) {
  const lx = 949, ly = 600;
  const sway = Math.sin(t * 1.15) * 4;
  const flick = 0.82 + 0.18 * Math.sin(t * 7.3) * Math.sin(t * 2.9 + 1.3);
  c.save(); c.translate(sway, Math.sin(t * 1.4) * 3);
  // handle arc up to Cuội's hand
  c.strokeStyle = INK; c.lineWidth = 4; c.lineCap = 'round';
  c.beginPath(); c.moveTo(lx - 6, ly - 58); c.quadraticCurveTo(lx + 2, ly - 84, lx + 10, ly - 62); c.stroke();
  // teal glow halo (the shot's warm-teal bloom over the mist + robe)
  const glowR = 168 * flick;
  const gg = c.createRadialGradient(lx, ly, 6, lx, ly, glowR);
  gg.addColorStop(0, `rgba(74,230,196,${0.42 * flick})`);
  gg.addColorStop(0.35, `rgba(16,176,144,${0.26 * flick})`);
  gg.addColorStop(1, 'rgba(16,176,144,0)');
  c.fillStyle = gg; c.beginPath(); c.arc(lx, ly, glowR, 0, Math.PI * 2); c.fill();
  // paper lantern body: teal core burning bright at centre, darkening to the paper edge
  const bodyPts = [[lx, ly - 56], [lx + 30, ly - 42], [lx + 44, ly - 12], [lx + 40, ly + 22], [lx + 18, ly + 44], [lx - 18, ly + 44], [lx - 40, ly + 22], [lx - 44, ly - 12], [lx - 30, ly - 42]];
  c.save(); traceSmooth(c, bodyPts); c.clip();
  const bg = c.createRadialGradient(lx, ly, 4, lx, ly, 62);
  bg.addColorStop(0, '#C8F7EA'); bg.addColorStop(0.3, '#4AE6C4'); bg.addColorStop(0.62, TEAL); bg.addColorStop(1, TEAL_D);
  c.fillStyle = bg; c.fillRect(lx - 56, ly - 66, 112, 124);
  // vertical ribs over the glow
  c.strokeStyle = 'rgba(8,34,28,0.55)'; c.lineWidth = 2.4;
  for (const off of [-34, -18, 0, 18, 34]) {
    c.beginPath(); c.moveTo(lx + off * 0.55, ly - 54);
    c.quadraticCurveTo(lx + off * 1.25, ly, lx + off * 0.55, ly + 44); c.stroke();
  }
  c.restore();
  traceSmooth(c, bodyPts); c.strokeStyle = INK; c.lineWidth = 3.2; c.stroke();
  // ink caps + tassel
  sil(c, [[lx - 17, ly - 62], [lx + 17, ly - 62], [lx + 13, ly - 50], [lx - 13, ly - 50]]);
  sil(c, [[lx - 14, ly + 44], [lx + 14, ly + 44], [lx + 10, ly + 55], [lx - 10, ly + 55]]);
  line(c, [[lx, ly + 55], [lx + sway * 0.4, ly + 78]], INK, 3.4);
  sil(c, [[lx - 6, ly + 76], [lx + 8, ly + 76], [lx + 3, ly + 90], [lx - 3, ly + 90]]);
  c.restore();
}

function drawShadows(c, t) {
  ellipse(c, 824, 700, 130, 17, 'rgba(6,7,8,0.55)', 0.9);
  ellipse(c, 1012, 700, 165, 19, 'rgba(6,7,8,0.6)', 0.9);
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 5);
  const prog = easeInOutCubic(tt / 5); // slow pull-back 0->1
  const veil = clamp(1 - tt / 0.8, 0, 1);

  ctx.fillStyle = '#C9CCCE'; ctx.fillRect(0, 0, W, H);
  drawLayerImage(skyLayer, 0.32, prog);
  drawLayerImage(distantLayer, 0.58, prog);

  // mid mist plane drifting between the village and the ridge
  camTransform(0.78, prog);
  for (const m of mistsMid) {
    const x = m.x + Math.sin(tt * 0.16 * m.sp + m.ph) * 75 + prog * -30;
    ctx.save(); ctx.globalAlpha = m.a * 0.38;
    ctx.drawImage(m.dark ? mistDark : mistLight, x - m.w / 2, m.y - 60, m.w, m.w * 0.34);
    ctx.restore();
  }
  ctx.restore();

  drawLayerImage(ridgeLayer, 0.92, prog);

  // the pair on the crest; group scaled up around their feet so they command the frame (pull-back still applies)
  camTransform(1.0, prog);
  // faint bright mist behind the pair for value separation (kept high so the dark ridge stays dark)
  ctx.save(); ctx.globalAlpha = 0.24;
  ctx.drawImage(mistLight, 560, 270, 820, 380);
  ctx.restore();
  ctx.save(); ctx.translate(960, 694); ctx.scale(1.24, 1.24); ctx.translate(-960, -694);
  drawShadows(ctx, tt);
  drawLinh(ctx, tt);
  drawCuoi(ctx, tt);
  drawLantern(ctx, tt);
  ctx.restore();
  ctx.restore();

  // low mist licking the ridge crest around their feet
  camTransform(1.18, prog);
  for (const m of mistsLow) {
    const x = m.x + Math.sin(tt * 0.18 * m.sp + m.ph) * 85;
    ctx.save(); ctx.globalAlpha = m.a * 0.12 * (0.8 + 0.2 * Math.sin(tt * 0.6 + m.ph));
    ctx.drawImage(mistLight, x - m.w / 2, m.y - 50, m.w, m.w * 0.3);
    ctx.restore();
  }
  ctx.restore();

  drawLayerImage(foregroundLayer, 1.32, prog);

  // floating motes: pale-mist dust + teal sparks rising from the lantern
  ctx.save();
  for (const m of motes) {
    const x = m.x + Math.sin(tt * m.sp + m.ph) * 24;
    const y = m.y + Math.sin(tt * m.sp * 0.7 + m.ph * 2) * 16;
    ctx.globalAlpha = 0.22 + 0.3 * (0.5 + 0.5 * Math.sin(tt * 1.8 + m.ph));
    ctx.fillStyle = '#333638';
    ctx.beginPath(); ctx.arc(x, y, m.r, 0, Math.PI * 2); ctx.fill();
  }
  for (const m of lanternMotes) {
    const rise = ((tt * 14 * m.sp + m.ph * 30) % 90);
    const x = m.x + Math.sin(tt * m.sp + m.ph) * 20;
    const y = m.y - rise;
    ctx.globalAlpha = 0.55 * (1 - rise / 110) * (0.6 + 0.4 * Math.sin(tt * 3 + m.ph));
    ctx.fillStyle = TEAL_B;
    ctx.beginPath(); ctx.arc(x, y, m.r, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();

  // gentle opening: emerge from pale mist (quiet breath, never black)
  if (veil > 0.01) {
    ctx.fillStyle = `rgba(232,233,228,${veil * 0.38})`; ctx.fillRect(0, 0, W, H);
  }

  ctx.drawImage(vignetteSprite, 0, 0);

  // calligraphy card in the clean sky, upper-left: dark ink on pale, teal seal
  drawCalligraphyCard(ctx, 358, 178, ['Chú', 'Cuội'], {
    progress: ss(1.7, 2.9, tt),
    inkColor: '#141619', shadowColor: 'rgba(250,250,246,0.5)',
    sealColor: TEAL, sealText: 'TƯỞNG', fontSize: 88, align: 'center',
  });
};

window.renderAt(0);
window.SHOT_READY = true;
