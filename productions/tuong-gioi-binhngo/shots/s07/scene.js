// bn-s07 "Mai Rùa Nghe Tiểu Quy" — top-down ink map homage to Bình Ngô refs #02/#03.
// Aged parchment / tortoise-shell map (2400x1080 world) filling the frame: small mountain
// glyphs with ridge hatching along contours, thin ink rivers, jagged crimson danger veins
// (`#8B1212`) pulsing at MỎ KIM TIỀN, and a glowing teal (`#10B090`) route arrow drawing
// itself southeast to the ornate CÂY ĐA LỚN banyan. Slow pan + slight zoom follows the route.
// Palette: monochrome ink/parchment + crimson + teal only. Deterministic: all randomness
// seeded at init (mulberry32); renderAt(t) is a pure function of t. Vietnamese labels are
// NFC precomposed single strings, drawn upright (never letter-spaced char by char).
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic,
  drawDryBrush, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824;
const WW = 2400, WH = 1080;               // map world
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const TEAL = '#10B090', TEAL_B = '#5FE8C8';
const CRIM = '#8B1212', CRIM_B = '#C21E1E', CRIM_D = '#4A0808';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
// Segoe UI/Arial carry full Vietnamese stacked diacritics; Georgia splits Ề/Ớ/Ắ apart.
const FONT = '"Segoe UI", Arial, sans-serif';

// ---------- helpers ----------
function line(c, pts, color, width, alpha = 1) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke(); c.restore();
}
function sampleSmooth(ctrl, per = 14, closed = false) {
  const pts = closed ? [...ctrl, ctrl[0], ctrl[1]] : [ctrl[0], ...ctrl, ctrl[ctrl.length - 1]];
  const out = [];
  for (let i = 1; i < pts.length - 2; i++) {
    const p0 = pts[i - 1], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2];
    for (let j = 0; j < per; j++) {
      const u = j / per, u2 = u * u, u3 = u2 * u;
      out.push([
        0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3),
        0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3),
      ]);
    }
  }
  out.push(ctrl[ctrl.length - 1]);
  return out;
}
function cumLens(pts) {
  const cum = [0];
  for (let i = 1; i < pts.length; i++) cum.push(cum[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  return cum;
}
function pointAt(pts, cum, dist) {
  const d = clamp(dist, 0, cum[cum.length - 1]);
  let i = 1; while (i < cum.length - 1 && cum[i] < d) i++;
  const seg = cum[i] - cum[i - 1] || 1, u = (d - cum[i - 1]) / seg;
  return [lerp(pts[i - 1][0], pts[i][0], u), lerp(pts[i - 1][1], pts[i][1], u),
    Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0])];
}
function tracePath(c, pts, distLimit = Infinity, cum = null) {
  c.beginPath();
  if (distLimit === Infinity) {
    pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])));
  } else {
    c.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length; i++) {
      if (cum[i] <= distLimit) c.lineTo(pts[i][0], pts[i][1]);
      else { const t = pointAt(pts, cum, distLimit); c.lineTo(t[0], t[1]); break; }
    }
  }
}
function label(c, text, x, y, size, color, alpha = 1, weight = 700) {
  c.save();
  c.globalAlpha = alpha;
  c.font = `${weight} ${size}px ${FONT}`;   // upright: diacritics stay legible
  c.textAlign = 'center'; c.textBaseline = 'middle';
  c.shadowColor = 'rgba(246,246,240,0.7)'; c.shadowBlur = 8;
  c.fillStyle = color;
  c.fillText(text, x, y);
  c.restore();
}
function halo(c, x, y, rx, ry, alpha) {
  c.save(); c.globalAlpha = alpha;
  const g = c.createRadialGradient(x, y, 6, x, y, rx);
  g.addColorStop(0, 'rgba(238,237,228,0.9)'); g.addColorStop(0.65, 'rgba(238,237,228,0.55)'); g.addColorStop(1, 'rgba(238,237,228,0)');
  c.fillStyle = g;
  c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); c.fill();
  c.restore();
}

// ---------- precomputed geography (seeded) ----------
const MINE = [640, 352];
const TREE = [1905, 855];                 // trunk base

// mountain clusters: [cx, cy, scale, ridgeAngle] — scattered, varied, not in rows
const CLUSTERS = [
  [385, 205, 0.9, -0.12], [885, 188, 1.25, 0.08], [1295, 242, 1.0, -0.18], [1665, 182, 1.2, 0.15], [2030, 288, 0.95, -0.1],
  [915, 478, 0.8, 0.2], [1125, 398, 1.15, -0.14], [1515, 458, 0.9, 0.1], [1905, 435, 1.05, -0.2],
  [435, 792, 0.9, 0.12], [935, 818, 1.0, -0.16], [1345, 882, 1.15, 0.18], [2160, 695, 0.9, 0.22],
  [1185, 688, 0.7, 0.3], [565, 645, 0.62, -0.25], [1760, 640, 0.7, 0.06],
];
const clusterData = CLUSTERS.map(([cx, cy, s, ang], ci) => {
  const rng = mulberry32(7000 + ci * 131);
  const wave = rng() * 6.28, wave2 = rng() * 6.28;
  // flowing ridge contour: wavy spine with occasional peak bumps rising in the line itself
  const ridge = [];
  const nR = 9;
  for (let i = 0; i < nR; i++) {
    const u = i / (nR - 1);
    const bump = rng() > 0.62 ? -(10 + rng() * 20) * s : 0;
    ridge.push([(u - 0.5) * 340 * s,
      Math.sin(u * 5.0 + wave) * 19 * s + Math.cos(u * 8.3 + wave2) * 8 * s + bump]);
  }
  const ridge2 = [];
  for (let i = 0; i < 6; i++) {
    const u = i / 5;
    ridge2.push([(u - 0.5) * 250 * s + 22 * s,
      40 * s + Math.sin(u * 6.1 + wave2) * 13 * s + (rng() - 0.5) * 10 * s]);
  }
  const ridgeYAt = (x) => {
    for (let i = 1; i < ridge.length; i++) {
      if (x <= ridge[i][0]) {
        const u = (x - ridge[i - 1][0]) / Math.max(1, ridge[i][0] - ridge[i - 1][0]);
        return lerp(ridge[i - 1][1], ridge[i][1], clamp(u, 0, 1));
      }
    }
    return ridge[ridge.length - 1][1];
  };
  // texture hatch strokes hanging SE from the ridge (cun-style), irregular lengths
  const hatches = [];
  for (let k = 0; k < 30; k++) {
    const hx = (rng() - 0.5) * 325 * s;
    const hy = ridgeYAt(hx) + 3 + rng() * 8;
    const len = (13 + rng() * rng() * 34) * s;
    hatches.push({ x: hx, y: hy, dx: len * (0.35 + rng() * 0.3), dy: len, w: 1.8 + rng() * 1.1, a: 0.3 + rng() * 0.22 });
  }
  for (let k = 0; k < 10; k++) {
    const hx = (rng() - 0.5) * 235 * s + 22 * s;
    hatches.push({ x: hx, y: 40 * s + (rng() - 0.5) * 18 * s, dx: (10 + rng() * 18) * s * 0.4, dy: (10 + rng() * 20) * s, w: 1.7, a: 0.32 + rng() * 0.22 });
  }
  return { cx, cy, s, ang, ridge, ridge2, hatches };
});

const RIVER_CTRL = [
  [[1120, 120], [1090, 340], [1230, 520], [1185, 715], [1310, 925], [1360, 1060]],
  [[1720, 120], [1630, 370], [1760, 560], [1700, 785], [1810, 1015]],
  [[430, 150], [545, 370], [495, 545], [610, 760], [560, 995]],
  [[2110, 160], [2190, 420], [2130, 650], [2210, 905]],
];
const RIVERS = RIVER_CTRL.map((ctrl, ri) => ({ pts: sampleSmooth(ctrl, 16), seed: 3100 + ri * 17 }));

// crimson danger veins: short jagged crack-walks radiating from the mine
const VEINS = [];
{
  const rng = mulberry32(8888);
  const walk = (x, y, ang, steps, wid) => {
    const pts = [[x, y]]; let cx = x, cy = y, a = ang; let branch = null;
    for (let i = 0; i < steps; i++) {
      a += (rng() - 0.5) * 0.85;                          // sharper zigzag = crack, not spoke
      cx += Math.cos(a) * (22 + rng() * 30); cy += Math.sin(a) * (22 + rng() * 30);
      pts.push([cx, cy]);
      if (i === 2 && rng() > 0.4) branch = [cx, cy, a + (rng() > 0.5 ? 0.8 : -0.8)];
    }
    VEINS.push({ pts, w: wid, ph: rng() * 6.28, sp: 2.2 + rng() * 1.4 });
    if (branch && VEINS.length < 20) {
      const bp = [[branch[0], branch[1]]]; let bx = branch[0], by = branch[1], ba = branch[2];
      for (let i = 0; i < 3 + Math.floor(rng() * 3); i++) {
        ba += (rng() - 0.5) * 0.7;
        bx += Math.cos(ba) * (18 + rng() * 26); by += Math.sin(ba) * (18 + rng() * 26);
        bp.push([bx, by]);
      }
      VEINS.push({ pts: bp, w: wid * 0.6, ph: rng() * 6.28, sp: 2.6 + rng() * 1.4 });
    }
  };
  for (let i = 0; i < 9; i++) {
    const ang = (i / 9) * Math.PI * 2 + (rng() - 0.5) * 0.4;
    walk(MINE[0], MINE[1], ang, 4 + Math.floor(rng() * 3), 3 + rng() * 2.6);
  }
}

// teal route: Tiểu Quy (west) -> gentle SE diagonal with two bends -> banyan roots
const ROUTE_CTRL = [
  [385, 558], [540, 528], [700, 578], [880, 545], [1060, 618],
  [1230, 600], [1395, 672], [1545, 660], [1670, 732], [1790, 738], [1872, 820],
];
const ROUTE = sampleSmooth(ROUTE_CTRL, 22);
const ROUTE_CUM = cumLens(ROUTE);
const ROUTE_LEN = ROUTE_CUM[ROUTE_CUM.length - 1];

const MOTES = [];
{
  const rng = mulberry32(4242);
  for (let i = 0; i < 26; i++) MOTES.push({
    x: 120 + rng() * (WW - 240), y: 90 + rng() * (WH - 180),
    r: 1.4 + rng() * 2.6, sp: 0.3 + rng() * 0.7, ph: rng() * 20, crim: rng() > 0.88,
  });
}
const ASH = [];
{
  const rng = mulberry32(515);
  for (let i = 0; i < 120; i++) ASH.push([rng() * WW, rng() * WH, 0.5 + rng() * 1.8, 0.04 + rng() * 0.09]);
}

function makePuff(w, h, inner, seed, dark = false) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); const rng = mulberry32(seed);
  for (let i = 0; i < 26; i++) {
    const x = w * (0.25 + rng() * 0.5), y = h * (0.32 + rng() * 0.36), r = (0.16 + rng() * 0.26) * w;
    const gr = g.createRadialGradient(x, y, r * 0.06, x, y, r);
    gr.addColorStop(0, inner); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }
  for (let i = 0; i < 14; i++) {
    const y = h * (0.3 + rng() * 0.4), x0 = w * (0.18 + rng() * 0.3), len = w * (0.25 + rng() * 0.4);
    g.strokeStyle = dark ? 'rgba(10,11,12,0.10)' : 'rgba(248,248,244,0.12)';
    g.lineWidth = 2 + rng() * 5; g.beginPath(); g.moveTo(x0, y); g.lineTo(x0 + len, y + (rng() - 0.5) * 12); g.stroke();
  }
  g.save(); g.globalCompositeOperation = 'destination-in';
  g.translate(w / 2, h / 2); g.scale(1, h / w);
  const m = g.createRadialGradient(0, 0, 0, 0, 0, w / 2);
  m.addColorStop(0, 'rgba(0,0,0,1)'); m.addColorStop(0.62, 'rgba(0,0,0,0.85)'); m.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = m; g.fillRect(-w / 2, -w / 2, w, w); g.restore();
  return c;
}
const mistLight = makePuff(640, 220, 'rgba(244,245,242,0.20)', 31);
const mistDark = makePuff(640, 220, 'rgba(16,17,19,0.16)', 37, true);

// ---------- static map canvas ----------
// Landmass fills the frame edge-to-edge (like ref #03): coastline only bites in at corners/bays.
const LAND_CTRL = [
  [-70, 190], [210, 55], [560, 98], [905, 22], [1255, 82], [1625, 28], [1965, 92], [2285, 42], [2490, 230],
  [2425, 485], [2385, 765], [2210, 985], [1860, 1052], [1510, 988], [1245, 1090], [955, 1018], [625, 1068],
  [335, 978], [55, 1028], [-70, 765], [-45, 435],
];
const LAND = sampleSmooth(LAND_CTRL, 10, true);
function traceLand(c) {
  c.beginPath();
  LAND.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])));
  c.closePath();
}

function makeMap() {
  const c = document.createElement('canvas'); c.width = WW; c.height = WH;
  const g = c.getContext('2d');
  const rng = mulberry32(20261207);

  // pale silver-mist surround (only corners/bays show it)
  const sea = g.createLinearGradient(0, 0, WW, WH);
  sea.addColorStop(0, '#C9CCC9'); sea.addColorStop(0.5, '#BEC1BE'); sea.addColorStop(1, '#ACAFAC');
  g.fillStyle = sea; g.fillRect(0, 0, WW, WH);
  for (let i = 0; i < 18; i++) {
    const x = rng() * WW, y = rng() * WH, r = 120 + rng() * 320;
    const gr = g.createRadialGradient(x, y, r * 0.08, x, y, r);
    const tone = rng() > 0.5 ? '250,250,246' : '30,32,34';
    gr.addColorStop(0, `rgba(${tone},${0.05 + rng() * 0.07})`); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }

  // landmass: aged parchment
  traceLand(g);
  const par = g.createLinearGradient(0, 0, WW * 0.7, WH);
  par.addColorStop(0, '#E4E3D9'); par.addColorStop(0.5, '#D3D2C7'); par.addColorStop(1, '#BCBBB0');
  g.fillStyle = par; g.fill();

  g.save(); traceLand(g); g.clip();
  for (let i = 0; i < 34; i++) { // tonal ink-wash blobs
    const x = rng() * WW, y = rng() * WH, r = 90 + rng() * 340;
    const gr = g.createRadialGradient(x, y, r * 0.08, x, y, r);
    const tone = rng() > 0.45 ? '235,234,226' : '88,90,90';
    gr.addColorStop(0, `rgba(${tone},${0.05 + rng() * 0.09})`); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }
  for (let i = 0; i < 12; i++) { // aged stains
    const x = rng() * WW, y = rng() * WH, r = 60 + rng() * 190;
    const gr = g.createRadialGradient(x, y, r * 0.2, x, y, r);
    gr.addColorStop(0, `rgba(122,116,96,${0.05 + rng() * 0.07})`); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }
  // tortoise-shell plate cracks — sparse and faint (texture, not spiderweb)
  g.lineCap = 'round'; g.lineJoin = 'round';
  for (let i = 0; i < 15; i++) {
    let x = rng() * WW, y = rng() * WH, a = rng() * Math.PI * 2;
    g.strokeStyle = `rgba(28,30,32,${0.07 + rng() * 0.07})`; g.lineWidth = 1.4 + rng() * 1.4;
    g.beginPath(); g.moveTo(x, y);
    const steps = 4 + Math.floor(rng() * 5);
    for (let s = 0; s < steps; s++) {
      a += (rng() - 0.5) * 0.9;
      x += Math.cos(a) * (50 + rng() * 90); y += Math.sin(a) * (50 + rng() * 90);
      g.lineTo(x, y);
    }
    g.stroke();
  }
  for (let i = 0; i < 5; i++) {
    const cx = 250 + rng() * (WW - 500), cy = 170 + rng() * (WH - 340), r = 130 + rng() * 150;
    const n = 5 + Math.floor(rng() * 3); const pts = [];
    for (let k = 0; k < n; k++) {
      const a = (k / n) * Math.PI * 2 + rng() * 0.3;
      pts.push([cx + Math.cos(a) * r * (0.7 + rng() * 0.5), cy + Math.sin(a) * r * 0.62 * (0.7 + rng() * 0.5)]);
    }
    g.strokeStyle = 'rgba(28,30,32,0.09)'; g.lineWidth = 2;
    g.beginPath(); pts.forEach((p, j) => (j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.closePath(); g.stroke();
  }
  // a few faint elevation contour sweeps
  for (let i = 0; i < 5; i++) {
    const y0 = 200 + i * 190 + (rng() - 0.5) * 50;
    const pts = [];
    for (let x = -60; x <= WW + 60; x += 90) pts.push([x, y0 + Math.sin(x * 0.004 + i * 1.7) * 44 + (rng() - 0.5) * 20]);
    g.strokeStyle = 'rgba(40,42,44,0.07)'; g.lineWidth = 2;
    g.beginPath(); pts.forEach((p, j) => (j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.stroke();
  }
  // rivers: thin ink threads with small tributaries
  for (const r of RIVERS) {
    drawDryBrush(g, r.pts, { width: 6, color: '#3A3F41', alpha: 0.38, bristles: 7, seed: r.seed });
    drawDryBrush(g, r.pts, { width: 2.4, color: '#222527', alpha: 0.62, bristles: 4, seed: r.seed + 3 });
    const trng = mulberry32(r.seed + 9);
    for (let k = 0; k < 5; k++) {
      const base = r.pts[Math.floor(trng() * (r.pts.length - 20)) + 10];
      let bx = base[0], by = base[1], ba = trng() * Math.PI * 2;
      const tp = [[bx, by]];
      for (let s = 0; s < 4; s++) { ba += (trng() - 0.5) * 0.6; bx += Math.cos(ba) * 44; by += Math.sin(ba) * 44; tp.push([bx, by]); }
      drawDryBrush(g, tp, { width: 3.2, color: '#2C3032', alpha: 0.5, bristles: 4, seed: r.seed + 20 + k });
    }
  }
  // mountains: flowing ridge contours (peaks rise inside the line) + cun hatch strokes SE
  for (const cl of clusterData) {
    g.save(); g.translate(cl.cx, cl.cy); g.rotate(cl.ang);
    const s = cl.s;
    // faint wash mass under the main ridge
    const ridgeBot = cl.ridge.map((p) => [p[0] + 20 * s, p[1] + 34 * s]).reverse();
    g.fillStyle = 'rgba(38,40,43,0.07)';
    g.beginPath();
    cl.ridge.forEach((p, i) => (i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])));
    ridgeBot.forEach((p) => g.lineTo(p[0], p[1]));
    g.closePath(); g.fill();
    line(g, cl.ridge, '#1D1F21', 3.4, 0.78);
    line(g, cl.ridge2, '#242628', 2.4, 0.5);
    for (const h of cl.hatches) {
      line(g, [[h.x, h.y], [h.x + h.dx, h.y + h.dy]], '#242628', h.w, h.a);
    }
    g.restore();
  }
  // mine mound: low irregular hill with a timbered shaft mouth (veins drawn over it later)
  g.save();
  g.fillStyle = '#232426';
  g.beginPath();
  const mound = [[-142, 66], [-108, 20], [-64, -14], [-22, -36], [20, -46], [66, -24], [112, 14], [140, 62], [92, 70], [38, 62], [-24, 70], [-84, 62]];
  mound.forEach(([dx, dy], i) => (i ? g.lineTo(MINE[0] + dx, MINE[1] + dy) : g.moveTo(MINE[0] + dx, MINE[1] + dy)));
  g.closePath(); g.fill();
  g.strokeStyle = 'rgba(238,238,232,0.4)'; g.lineWidth = 2.4; g.lineCap = 'round';
  for (const [tx2, ty2] of [[-86, 34], [-44, 2], [30, -18], [74, 26]]) {
    g.beginPath(); g.moveTo(MINE[0] + tx2, MINE[1] + ty2); g.lineTo(MINE[0] + tx2 + 26, MINE[1] + ty2 + 12); g.stroke();
  }
  g.strokeStyle = 'rgba(238,238,232,0.55)'; g.lineWidth = 2.6;
  g.beginPath(); g.moveTo(MINE[0] - 30, MINE[1] - 28); g.lineTo(MINE[0] + 14, MINE[1] - 44); g.stroke();
  g.fillStyle = '#0B0C0D';
  g.beginPath(); g.arc(MINE[0] + 4, MINE[1] + 30, 19, Math.PI, 0); g.lineTo(MINE[0] + 23, MINE[1] + 54); g.lineTo(MINE[0] - 15, MINE[1] + 54); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(236,236,228,0.6)'; g.lineWidth = 2.4;
  g.beginPath(); g.moveTo(MINE[0] - 15, MINE[1] + 54); g.lineTo(MINE[0] - 15, MINE[1] + 30); g.stroke();
  g.beginPath(); g.moveTo(MINE[0] + 23, MINE[1] + 54); g.lineTo(MINE[0] + 23, MINE[1] + 30); g.stroke();
  const mrng = mulberry32(777);
  g.fillStyle = CRIM;
  for (let i = 0; i < 14; i++) {
    const x = MINE[0] - 85 + mrng() * 175, y = MINE[1] - 26 + mrng() * 72;
    g.globalAlpha = 0.45 + mrng() * 0.45;
    g.beginPath(); g.arc(x, y, 1.8 + mrng() * 3, 0, Math.PI * 2); g.fill();
  }
  g.restore();
  // village at Tiểu Quy: pale-walled huts, black tile roofs (route origin)
  const houses = [[322, 545, 40], [380, 582, 34], [432, 532, 38], [356, 616, 30]];
  for (const [hx, hy, s] of houses) {
    g.fillStyle = '#D9D8CD'; g.fillRect(hx - s * 0.38, hy, s * 0.76, s * 0.52);
    g.strokeStyle = '#17191B'; g.lineWidth = 2.6; g.strokeRect(hx - s * 0.38, hy, s * 0.76, s * 0.52);
    g.fillStyle = '#101112';
    g.beginPath(); g.moveTo(hx - s * 0.58, hy + 2); g.lineTo(hx, hy - s * 0.44); g.lineTo(hx + s * 0.58, hy + 2); g.closePath(); g.fill();
    g.fillStyle = '#17191B'; g.fillRect(hx - 3, hy + s * 0.22, 6, s * 0.3);
  }
  // tortoise emblem SW (Mai Rùa motif, static)
  g.save(); g.translate(365, 882); g.scale(0.82, 0.82);
  g.fillStyle = '#17191B';
  g.beginPath(); g.ellipse(0, 0, 92, 58, 0, 0, Math.PI * 2); g.fill();
  g.strokeStyle = 'rgba(238,238,232,0.6)'; g.lineWidth = 3;
  g.beginPath(); g.ellipse(0, 0, 92, 58, 0, 0, Math.PI * 2); g.stroke();
  g.beginPath(); g.ellipse(0, -4, 52, 32, 0, 0, Math.PI * 2); g.stroke();
  line(g, [[-52, -6], [52, -6]], 'rgba(238,238,232,0.55)', 2.6);
  line(g, [[-20, -34], [-6, 26]], 'rgba(238,238,232,0.5)', 2.6);
  line(g, [[24, -30], [14, 28]], 'rgba(238,238,232,0.5)', 2.6);
  g.fillStyle = '#17191B';
  g.beginPath(); g.ellipse(106, 6, 21, 13, 0.2, 0, Math.PI * 2); g.fill();
  g.beginPath(); g.ellipse(-58, 52, 18, 10, 0.6, 0, Math.PI * 2); g.fill();
  g.beginPath(); g.ellipse(58, 54, 18, 10, -0.6, 0, Math.PI * 2); g.fill();
  g.restore();
  // compass rose NE
  g.save(); g.translate(2160, 212);
  g.strokeStyle = 'rgba(20,22,24,0.75)'; g.lineWidth = 3;
  g.beginPath(); g.arc(0, 0, 52, 0, Math.PI * 2); g.stroke();
  g.lineWidth = 1.6; g.beginPath(); g.arc(0, 0, 42, 0, Math.PI * 2); g.stroke();
  g.fillStyle = '#17191B';
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2 - Math.PI / 2;
    const R = i % 2 === 0 ? 50 : 30;
    g.beginPath();
    g.moveTo(Math.cos(a) * R, Math.sin(a) * R);
    g.lineTo(Math.cos(a + 0.18) * 11, Math.sin(a + 0.18) * 11);
    g.lineTo(Math.cos(a - 0.18) * 11, Math.sin(a - 0.18) * 11);
    g.closePath(); g.fill();
  }
  g.beginPath(); g.arc(0, 0, 6, 0, Math.PI * 2); g.fill();
  g.restore();
  label(g, 'BẮC', 2160, 132, 30, '#232527', 0.85, 700);
  for (const [x, y, r, a] of ASH) {
    g.fillStyle = `rgba(22,24,26,${a})`;
    g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }
  g.restore(); // unclip

  // coastline ink edge + pale rim
  traceLand(g); g.strokeStyle = 'rgba(238,238,232,0.5)'; g.lineWidth = 8; g.stroke();
  traceLand(g); g.strokeStyle = 'rgba(18,20,22,0.85)'; g.lineWidth = 4.2; g.stroke();
  return c;
}
const mapCanvas = makeMap();

// ---------- ornate banyan sprite (CÂY ĐA LỚN) ----------
function makeTreeSprite() {
  const w = 580, h = 545;
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d');
  const rng = mulberry32(60606);
  const bx = 285, by = 518;               // trunk foot centre (sprite coords)
  const fork = [bx, by - 252];
  // buttress roots + ground roots
  for (let i = 0; i < 9; i++) {
    const dir = i % 2 ? 1 : -1;
    const len = 75 + rng() * 135;
    drawDryBrush(g, [[bx + dir * 16, by - 8], [bx + dir * len * 0.55, by - 3 - rng() * 8], [bx + dir * len, by + 3]],
      { width: 10 - (i % 3) * 2, color: '#0B0C0D', alpha: 0.9, bristles: 6, seed: 800 + i });
  }
  // gnarled trunk: bulging outline, narrow at the fork
  const leftEdge = [[bx - 58, by], [bx - 50, by - 70], [bx - 39, by - 135], [bx - 28, by - 195], [bx - 15, by - 252]];
  const rightEdge = [[bx + 15, by - 252], [bx + 27, by - 198], [bx + 38, by - 140], [bx + 47, by - 72], [bx + 60, by]];
  g.fillStyle = '#0B0C0D';
  g.beginPath();
  leftEdge.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y)));
  rightEdge.forEach(([x, y]) => g.lineTo(x, y));
  g.closePath(); g.fill();
  // buttress fins at the foot
  for (const sgn of [-1, 1]) {
    g.beginPath();
    g.moveTo(bx + sgn * 20, by - 66); g.lineTo(bx + sgn * 86, by); g.lineTo(bx + sgn * 30, by); g.closePath(); g.fill();
  }
  g.strokeStyle = 'rgba(240,240,234,0.55)'; g.lineWidth = 3;
  g.beginPath();
  rightEdge.slice(1).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.stroke();
  g.strokeStyle = 'rgba(240,240,234,0.35)'; g.lineWidth = 2.2;
  for (let i = 0; i < 5; i++) {
    const y = by - 62 - i * 38;
    g.beginPath(); g.moveTo(bx - 24 + rng() * 10, y); g.lineTo(bx + 16 - rng() * 8, y - 12); g.stroke();
  }
  // limbs: tapered wedges from the fork up into the canopy (visible in the gap below the crown)
  const limb = (tx, ty, w0) => {
    const dx = tx - fork[0], dy = ty - fork[1];
    const len = Math.hypot(dx, dy), ux = dx / len, uy = dy / len, nx = -uy, ny = ux;
    g.fillStyle = '#0E1011';
    g.beginPath();
    g.moveTo(fork[0] + nx * w0, fork[1] + ny * w0);
    g.lineTo(tx + nx * w0 * 0.22, ty + ny * w0 * 0.22);
    g.lineTo(tx - nx * w0 * 0.22, ty - ny * w0 * 0.22);
    g.lineTo(fork[0] - nx * w0, fork[1] - ny * w0);
    g.closePath(); g.fill();
    return [tx, ty];
  };
  const limbTips = [limb(bx - 168, by - 330, 17), limb(bx - 84, by - 392, 15), limb(bx + 6, by - 405, 16),
    limb(bx + 98, by - 388, 15), limb(bx + 176, by - 326, 17), limb(bx - 120, by - 360, 11), limb(bx + 132, by - 358, 11)];
  // canopy: many overlapping scalloped puffs in an irregular cloud (no perfect ellipses)
  const puff = (x, y, r, col, a = 1) => {
    g.save(); g.globalAlpha = a; g.fillStyle = col;
    g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill(); g.restore();
  };
  const shades = ['#121315', '#17191B', '#131518', '#1C1E20', '#101112'];
  const canopyCx = bx, canopyCy = by - 392, RX = 212, RY = 92;
  for (let i = 0; i < 64; i++) {
    const a = rng() * Math.PI * 2, rr = Math.sqrt(rng());
    const px = canopyCx + Math.cos(a) * RX * rr * (0.88 + rng() * 0.22);
    const py = canopyCy + Math.sin(a) * RY * rr * (0.88 + rng() * 0.25);
    // keep the underside centre higher so trunk fork + limbs show through
    if (py > canopyCy + 34 && Math.abs(px - canopyCx) < 95) continue;
    puff(px, py, 20 + rng() * 36, shades[Math.floor(rng() * shades.length)]);
  }
  for (const [tx, ty] of limbTips) puff(tx, ty, 24 + rng() * 16, '#141618');
  puff(bx - 128, canopyCy - 82, 42, '#121315'); puff(bx + 28, canopyCy - 94, 46, '#15171A'); puff(bx + 152, canopyCy - 72, 38, '#121315');
  for (let i = 0; i < 36; i++) { // inner texture
    const a = rng() * Math.PI * 2, rr = Math.sqrt(rng());
    puff(canopyCx + Math.cos(a) * RX * 0.8 * rr, canopyCy + Math.sin(a) * RY * 0.75 * rr,
      7 + rng() * 13, rng() > 0.5 ? 'rgba(8,9,10,0.5)' : 'rgba(42,45,48,0.45)');
  }
  // banyan prop roots: curved, tapered, uneven — inner pair ground, outer pair hanging short
  for (const [off, reach] of [[-178, 0.64], [-98, 1], [98, 1], [178, 0.68]]) {
    const topX = bx + off, topY = canopyCy + 28 + Math.abs(off) * 0.06;
    const footX = bx + off * 1.38;
    const footY = reach >= 1 ? by - 2 : topY + (by - topY) * reach;
    const midX = (topX + footX) / 2 + (off > 0 ? 12 : -12), midY = (topY + footY) / 2;
    line(g, [[topX, topY], [midX, midY]], '#0E1011', 8.5, 0.95);
    line(g, [[midX, midY], [footX, footY]], '#0E1011', 5.5, 0.95);
    if (reach >= 1) { // root toes gripping the ground
      line(g, [[footX, footY - 2], [footX + (off > 0 ? 20 : -20), footY + 4]], '#0E1011', 4, 0.9);
      line(g, [[footX, footY - 2], [footX - (off > 0 ? 14 : -14), footY + 5]], '#0E1011', 3.4, 0.85);
    }
  }
  // dry-brush rim-light segments along the crown top
  for (let i = 0; i < 16; i++) {
    const a = Math.PI * (1.02 + (i / 16) * 0.95);
    const px = canopyCx + Math.cos(a) * RX * (0.92 + rng() * 0.1);
    const py = canopyCy + Math.sin(a) * RY * (0.92 + rng() * 0.1);
    const tx2 = -Math.sin(a), ty2 = Math.cos(a);
    const L = 18 + rng() * 22;
    line(g, [[px - tx2 * L * 0.5, py - ty2 * L * 0.5], [px + tx2 * L * 0.5, py + ty2 * L * 0.5]],
      '#F2F2EC', 2.6, 0.26 + rng() * 0.2);
  }
  // hanging aerial roots: long, uneven, a few reach toward the ground
  for (let i = 0; i < 17; i++) {
    const sx = bx - 190 + rng() * 380;
    const edge = Math.abs(sx - bx) / 190;
    const sy = canopyCy + 46 + rng() * 30 - edge * 12;
    const len = 70 + rng() * 130 + (rng() > 0.75 ? 90 : 0);
    drawDryBrush(g, [[sx, sy], [sx + (rng() - 0.5) * 16, sy + len * 0.5], [sx + (rng() - 0.5) * 24, sy + len]],
      { width: 3.4, color: '#101112', alpha: 0.82, bristles: 3, taper: false, seed: 1200 + i });
  }
  // sparse teal leaf glints low in the crown
  g.fillStyle = TEAL;
  for (let i = 0; i < 14; i++) {
    const a = rng() * Math.PI * 2, rr = 0.35 + rng() * 0.6;
    g.globalAlpha = 0.5 + rng() * 0.4;
    g.beginPath(); g.ellipse(canopyCx + Math.cos(a) * RX * rr, canopyCy + Math.abs(Math.sin(a)) * RY * rr * 0.7,
      4 + rng() * 3.5, 2.4 + rng() * 2, rng() * 3, 0, Math.PI * 2); g.fill();
  }
  g.globalAlpha = 1;
  return c;
}
const treeSprite = makeTreeSprite();

// ---------- dynamic passes (world coords) ----------
function drawVeins(t, intensity) {
  const pulse = 0.5 + 0.5 * Math.sin(t * 2.7);
  const R = 160 + 22 * pulse;
  const gr = ctx.createRadialGradient(MINE[0], MINE[1] + 8, 10, MINE[0], MINE[1] + 8, R);
  gr.addColorStop(0, `rgba(139,18,18,${(0.18 + 0.13 * pulse) * intensity})`);
  gr.addColorStop(0.6, `rgba(139,18,18,${0.08 * intensity})`);
  gr.addColorStop(1, 'rgba(139,18,18,0)');
  ctx.fillStyle = gr;
  ctx.beginPath(); ctx.arc(MINE[0], MINE[1] + 8, R, 0, Math.PI * 2); ctx.fill();
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  for (const v of VEINS) {
    const p = 0.5 + 0.5 * Math.sin(t * v.sp + v.ph);
    const aCore = (0.5 + 0.4 * p) * intensity;
    ctx.strokeStyle = CRIM_B; ctx.globalAlpha = aCore * 0.18; ctx.lineWidth = v.w * 2.8;
    tracePath(ctx, v.pts); ctx.stroke();
    ctx.strokeStyle = CRIM; ctx.globalAlpha = aCore; ctx.lineWidth = v.w * (0.85 + 0.4 * p);
    tracePath(ctx, v.pts); ctx.stroke();
  }
  ctx.restore();
}

function drawRoute(t) {
  const progRaw = clamp((t - 0.55) / 3.35, 0, 1);
  const prog = easeInOutCubic(progRaw);
  const dist = ROUTE_LEN * prog;
  const [tipX, tipY, tipAng] = pointAt(ROUTE, ROUTE_CUM, dist);

  ctx.save(); // origin ring at Tiểu Quy
  ctx.strokeStyle = TEAL; ctx.globalAlpha = 0.55 + 0.3 * Math.sin(t * 3); ctx.lineWidth = 4;
  ctx.beginPath(); ctx.arc(ROUTE[0][0], ROUTE[0][1], 16 + 3 * Math.sin(t * 3), 0, Math.PI * 2); ctx.stroke();
  ctx.fillStyle = TEAL_B; ctx.beginPath(); ctx.arc(ROUTE[0][0], ROUTE[0][1], 5, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
  if (dist < 4) return;

  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.shadowColor = TEAL; ctx.shadowBlur = 30;
  tracePath(ctx, ROUTE, dist, ROUTE_CUM);
  ctx.strokeStyle = 'rgba(16,176,144,0.16)'; ctx.lineWidth = 27; ctx.stroke();
  tracePath(ctx, ROUTE, dist, ROUTE_CUM);
  ctx.strokeStyle = 'rgba(16,176,144,0.5)'; ctx.lineWidth = 13; ctx.stroke();
  ctx.shadowBlur = 16;
  tracePath(ctx, ROUTE, dist, ROUTE_CUM);
  ctx.strokeStyle = TEAL; ctx.lineWidth = 8; ctx.stroke();
  tracePath(ctx, ROUTE, dist, ROUTE_CUM);
  ctx.strokeStyle = TEAL_B; ctx.lineWidth = 3; ctx.stroke();
  ctx.restore();

  ctx.save(); ctx.strokeStyle = TEAL_B; ctx.lineWidth = 4.6; ctx.lineCap = 'round'; ctx.globalAlpha = 0.7;
  for (let d = 200; d < dist - 95; d += 230) {
    const [cx2, cy2, ca] = pointAt(ROUTE, ROUTE_CUM, d);
    const px2 = Math.cos(ca), py2 = Math.sin(ca), nx = -py2, ny = px2;
    ctx.beginPath();
    ctx.moveTo(cx2 - px2 * 14 + nx * 16, cy2 - py2 * 14 + ny * 16);
    ctx.lineTo(cx2 + px2 * 12, cy2 + py2 * 12);
    ctx.lineTo(cx2 - px2 * 14 - nx * 16, cy2 - py2 * 14 - ny * 16);
    ctx.stroke();
  }
  ctx.restore();

  const headGrow = ss(0.12, 0.9, progRaw) * (1 + 0.1 * Math.sin(t * 5) * progRaw);
  const L = 50 * headGrow, Wd = 26 * headGrow;
  const bx2 = tipX - Math.cos(tipAng) * L, by2 = tipY - Math.sin(tipAng) * L;
  const nx = -Math.sin(tipAng), ny = Math.cos(tipAng);
  ctx.save();
  ctx.shadowColor = TEAL; ctx.shadowBlur = 24;
  ctx.fillStyle = TEAL;
  ctx.beginPath();
  ctx.moveTo(tipX + Math.cos(tipAng) * 13, tipY + Math.sin(tipAng) * 13);
  ctx.lineTo(bx2 + nx * Wd, by2 + ny * Wd);
  ctx.lineTo(bx2 - Math.cos(tipAng) * 9, by2 - Math.sin(tipAng) * 9);
  ctx.lineTo(bx2 - nx * Wd, by2 - ny * Wd);
  ctx.closePath(); ctx.fill();
  ctx.shadowBlur = 0; ctx.globalAlpha = 0.85; ctx.fillStyle = TEAL_B;
  ctx.beginPath();
  ctx.moveTo(tipX + Math.cos(tipAng) * 13, tipY + Math.sin(tipAng) * 13);
  ctx.lineTo(bx2 + nx * Wd * 0.72, by2 + ny * Wd * 0.72);
  ctx.lineTo(bx2 - Math.cos(tipAng) * 7, by2 - Math.sin(tipAng) * 7);
  ctx.lineTo(bx2 - nx * Wd * 0.72, by2 - ny * Wd * 0.72);
  ctx.closePath(); ctx.fill();
  ctx.restore();
}

function drawTree(t, arrived) {
  const sway = Math.sin(t * 0.85) * 0.01;
  const pulse = arrived * (0.5 + 0.5 * Math.sin(t * 3.4));
  ctx.save();
  if (arrived > 0.02) {
    for (let i = 0; i < 2; i++) {
      const ph = ((t * 0.42 + i * 0.5) % 1 + 1) % 1;
      ctx.strokeStyle = TEAL;
      ctx.globalAlpha = arrived * (1 - ph) * 0.5;
      ctx.lineWidth = 5 - ph * 3;
      ctx.beginPath();
      ctx.ellipse(TREE[0], TREE[1] - 250, 258 + ph * 66, 238 + ph * 56, 0, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.strokeStyle = TEAL_B;
    ctx.globalAlpha = arrived * (0.45 + 0.4 * pulse);
    ctx.lineWidth = 4.2;
    ctx.beginPath(); ctx.ellipse(TREE[0], TREE[1] - 250, 264, 244, 0, 0, Math.PI * 2); ctx.stroke();
  }
  ctx.globalAlpha = 1;
  ctx.translate(TREE[0], TREE[1]);
  ctx.rotate(sway);
  const sc = 1 + 0.018 * arrived * Math.sin(t * 3.4);
  ctx.scale(sc, sc);
  ctx.drawImage(treeSprite, -285, -518);
  ctx.restore();
}

function drawLabels(t, arrived) {
  // MỎ KIM TIỀN — crimson print on a pale halo above the mound
  const ma = ss(0.1, 0.8, t);
  halo(ctx, MINE[0], 238, 210, 44, 0.55 * ma);
  label(ctx, 'MỎ KIM TIỀN', MINE[0], 238, 48, CRIM_D, (0.8 + 0.2 * Math.sin(t * 2.7)) * ma);
  ctx.save();
  ctx.strokeStyle = CRIM; ctx.globalAlpha = 0.7 * ma; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(MINE[0] - 172, 270); ctx.lineTo(MINE[0] + 172, 270); ctx.stroke();
  ctx.restore();

  // TIỂU QUY at the route origin
  halo(ctx, 398, 490, 105, 30, 0.5 * ss(0.15, 0.9, t));
  label(ctx, 'TIỂU QUY', 398, 490, 31, '#222527', 0.9 * ss(0.15, 0.9, t));

  // CÂY ĐA LỚN under the banyan; teal underline sweeps in on arrival
  const la = ss(0.25, 1.1, t);
  halo(ctx, TREE[0], 922, 225, 46, 0.55 * la);
  label(ctx, 'CÂY ĐA LỚN', TREE[0], 922, 56, '#141518', la);
  ctx.save();
  ctx.strokeStyle = TEAL; ctx.lineWidth = 6; ctx.lineCap = 'round';
  ctx.globalAlpha = 0.25 + 0.75 * arrived;
  const uw = 340 * clamp(arrived * 1.15, 0.06, 1);
  ctx.beginPath(); ctx.moveTo(TREE[0] - uw / 2, 956); ctx.lineTo(TREE[0] + uw / 2, 956); ctx.stroke();
  ctx.strokeStyle = TEAL_B; ctx.lineWidth = 2.2;
  ctx.beginPath(); ctx.moveTo(TREE[0] - uw / 2, 956); ctx.lineTo(TREE[0] + uw / 2, 956); ctx.stroke();
  ctx.restore();
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 5);
  const camP = easeInOutCubic(tt / 5);
  const scale = lerp(0.825, 0.94, camP);                     // slight zoom-in
  const cx = lerp(1185, 1300, camP);                         // slow pan SE, following the route
  const cy = lerp(538, 555, camP);

  const arrived = ss(3.55, 4.35, tt);
  const veinsIn = ss(0.35, 1.5, tt);
  const veinBoost = 1 + 0.5 * ss(1.2, 2.4, tt) * (1 - ss(3.4, 4.6, tt));

  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = '#B8BCBE'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  ctx.setTransform(scale, 0, 0, scale, W / 2 - cx * scale, H / 2 - cy * scale);
  ctx.drawImage(mapCanvas, 0, 0);
  drawVeins(tt, veinsIn * veinBoost);
  drawTree(tt, arrived);
  drawRoute(tt);
  drawLabels(tt, arrived);
  ctx.restore();

  // drifting mist banks at the frame edges + ink motes
  ctx.save();
  for (let i = 0; i < 3; i++) {
    const mx = 200 + i * 620 + Math.sin(tt * 0.25 + i * 2.1) * 90;
    ctx.globalAlpha = 0.3;
    ctx.drawImage(i === 1 ? mistDark : mistLight, mx - 320, (i % 2 ? 700 : 60) - 100, 640, 220);
  }
  for (const m of MOTES) {
    const wx = m.x + Math.sin(tt * m.sp + m.ph) * 22;
    const wy = m.y + Math.sin(tt * m.sp * 0.7 + m.ph * 2) * 15;
    const sx = wx * scale + (W / 2 - cx * scale), sy = wy * scale + (H / 2 - cy * scale);
    if (sx < -10 || sx > W + 10 || sy < -10 || sy > H + 10) continue;
    ctx.globalAlpha = 0.3 + 0.3 * (0.5 + 0.5 * Math.sin(tt * 2 + m.ph));
    ctx.fillStyle = m.crim ? CRIM_B : '#2E3033';
    ctx.beginPath(); ctx.arc(sx, sy, m.r * scale + 0.6, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();

  // opening fade from pale mist only (map must read clearly at t=0.08)
  const bleed = clamp(1 - tt / 0.7, 0, 1);
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(219,221,215,${bleed * 0.34})`; ctx.fillRect(0, 0, W, H);
  }

  drawInkVignette(ctx, W, H, 0.32);
};

window.renderAt(0);
window.SHOT_READY = true;
