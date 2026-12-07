// bn-s06 "Roi Vao Mo Kim Tien" — Binh Ngo thuy mac, 1920x824, 6.0s, 24fps.
// High-key pale silver-mist sky (#B8BCBE-#E6E7E4); pitch-black sumi-e silhouettes with thin
// white rim-light; huge pale full moon, dark ink portal (Cong Tam Gioi) tearing open in the sky,
// diagonal torrent of votive paper money + coins, Linh tumbling down trailing a hero teal (#10B090)
// ribbon toward jagged votive-paper mountains + crimson (#8B1212) watchtower torches below.
// A giant black-ink bird silhouette (pale moon-rimmed) crosses the moon (homage ref #16 eagle);
// the money torrent streaks diagonally (homage ref #11 projectile wipe).
// Deterministic: everything seeded at init (mulberry32); renderAt(t) is a pure function of t.
// No Math.random, no rAF. Vietnamese strings are NFC precomposed.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic, easeOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush, drawSplatter,
  drawCalligraphyCard, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, MX = 260, MY = 150;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const CRIMSON = '#8B1212', CRIMSON_B = '#C21E1E', CRIMSON_D = '#4A0808';
const TEAL = '#10B090', TEAL_D = '#0B6E5B', TEAL_B = '#4AE6C4';
const INK = '#0B0C0D';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const fract = (x) => x - Math.floor(x);

// ---------- generic path helpers (adapted from pilot s01) ----------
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
const mistLight = makePuffSprite(640, 220, 'rgba(244,245,242,0.20)', 131);
const mistDark = makePuffSprite(640, 220, 'rgba(16,17,19,0.20)', 137, true);
const smokeDark = makePuffSprite(360, 360, 'rgba(12,13,14,0.26)', 141, true);
const paperTex = createPaperTexture(W, H, 106);

// ---------- world anchors ----------
const MOON = { x: 640, y: 275, r: 305 };
const PORTAL = { x: 950, y: 295 };
const TORCHES = [
  { x: 232, y: 606, ph: 0.0 }, { x: 1108, y: 568, ph: 2.1 },
  { x: 1568, y: 630, ph: 4.0 }, { x: 1458, y: 706, ph: 1.3 },
];

// quadratic bezier torrent path: portal -> down-right toward the mine
const T0 = [950, 305], T1 = [1065, 350], T2 = [1445, 720];
function bez(u) {
  const a = (1 - u) * (1 - u), b = 2 * u * (1 - u), cc = u * u;
  return [a * T0[0] + b * T1[0] + cc * T2[0], a * T0[1] + b * T1[1] + cc * T2[1]];
}
function bezTan(u) {
  const dx = 2 * (1 - u) * (T1[0] - T0[0]) + 2 * u * (T2[0] - T1[0]);
  const dy = 2 * (1 - u) * (T1[1] - T0[1]) + 2 * u * (T2[1] - T1[1]);
  const l = Math.hypot(dx, dy) || 1;
  return [dx / l, dy / l];
}
// Linh's fall path (same diagonal, ends above the mine entrance)
const L0 = [950, 300], L1 = [1075, 292], L2 = [1325, 605];
function lbez(u) {
  const a = (1 - u) * (1 - u), b = 2 * u * (1 - u), cc = u * u;
  return [a * L0[0] + b * L1[0] + cc * L2[0], a * L0[1] + b * L1[1] + cc * L2[1]];
}
function lbezTan(u) {
  const dx = 2 * (1 - u) * (L1[0] - L0[0]) + 2 * u * (L2[0] - L1[0]);
  const dy = 2 * (1 - u) * (L1[1] - L0[1]) + 2 * u * (L2[1] - L1[1]);
  const l = Math.hypot(dx, dy) || 1;
  return [dx / l, dy / l];
}

// ---------- precomputed deterministic detail ----------
const notes = [], coins = [], streaks = [], portalJag = [], portalStreaks = [], mists = [];
{
  const rng = mulberry32(60606);
  for (let i = 0; i < 62; i++) notes.push({
    u0: rng(), lat: (rng() - 0.5) * 330, sp: 0.085 + rng() * 0.065,
    spin: (2 + rng() * 4) * (rng() > 0.5 ? 1 : -1), ph: rng() * 6.28,
    sc: 0.55 + rng() * 0.6, fore: rng() < 0.22, seal: rng() < 0.08, glyph: rng(),
  });
  for (let i = 0; i < 34; i++) coins.push({
    u0: rng(), lat: (rng() - 0.5) * 390, sp: 0.09 + rng() * 0.06,
    spin: (3 + rng() * 5) * (rng() > 0.5 ? 1 : -1), ph: rng() * 6.28,
    sc: 0.55 + rng() * 0.65, fore: rng() < 0.26,
  });
  for (let i = 0; i < 30; i++) streaks.push({
    u0: rng(), lat: (rng() - 0.5) * 300, sp: 0.13 + rng() * 0.07,
    len: 55 + rng() * 95, w: 2.5 + rng() * 4, a: 0.06 + rng() * 0.09,
  });
  for (let i = 0; i < 26; i++) portalJag.push(0.9 + rng() * 0.18);
  for (let i = 0; i < 12; i++) portalStreaks.push({ ang: rng() * Math.PI * 2, r: 150 + rng() * 120, len: 18 + rng() * 34, ph: rng() * 6.28 });
  for (let i = 0; i < 12; i++) mists.push({
    x: rng() * (W + 300) - 150, y: 420 + rng() * 340, w: 420 + rng() * 380,
    a: 0.35 + rng() * 0.3, sp: 5 + rng() * 9, ph: rng() * 7, dark: rng() > 0.7,
  });
}

// ---------- static layers ----------
function makeLayer(drawFn) {
  const c = document.createElement('canvas'); c.width = W + MX * 2; c.height = H + MY * 2;
  const g = c.getContext('2d'); g.translate(MX, MY); drawFn(g); return c;
}
function paperStack(c, x, y, w, h, rot, seed) {
  c.save(); c.translate(x, y); c.rotate(rot);
  c.fillStyle = 'rgba(226,224,214,0.34)'; c.fillRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = 'rgba(18,19,20,0.38)'; c.lineWidth = 1.4; c.strokeRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = 'rgba(18,19,20,0.35)';
  c.beginPath(); c.moveTo(-w * 0.3, 0); c.lineTo(w * 0.3, 0); c.stroke();
  c.restore();
}

const skyLayer = makeLayer((c) => {
  const g = c.createLinearGradient(0, -MY, 0, H);
  g.addColorStop(0, '#C6C9CB'); g.addColorStop(0.42, '#D9DBD7');
  g.addColorStop(0.75, '#E4E5DF'); g.addColorStop(1, '#EAEAE5');
  c.fillStyle = g; c.fillRect(-MX, -MY, W + MX * 2, H + MY * 2);
  // dark ink storm-cloud banks at the top edges
  drawInkWash(c, 320, 65, 640, 150, 'rgba(40,42,45,0.20)', 611, 10);
  drawInkWash(c, 1680, 55, 620, 140, 'rgba(40,42,45,0.18)', 612, 10);
  drawInkWash(c, 1180, 120, 520, 100, 'rgba(52,54,57,0.13)', 613, 9);
  // (no dry-brush wisps in the open sky — they read as scratch lines at speed)
  // bright mist haze mid-sky
  drawInkWash(c, 800, 430, 900, 220, 'rgba(246,247,243,0.30)', 615, 9);
  // enormous pale ink full moon, upper centre-left
  const { x: mx, y: my, r: mr } = MOON;
  const halo = c.createRadialGradient(mx, my, mr * 0.6, mx, my, mr * 1.85);
  halo.addColorStop(0, 'rgba(250,250,246,0.50)'); halo.addColorStop(1, 'rgba(250,250,246,0)');
  c.fillStyle = halo; c.fillRect(mx - mr * 2, my - mr * 2, mr * 4, mr * 4);
  c.save();
  c.beginPath(); c.arc(mx, my, mr, 0, Math.PI * 2); c.clip();
  const mg = c.createLinearGradient(mx - mr, my - mr, mx + mr, my + mr);
  mg.addColorStop(0, '#FBFAF5'); mg.addColorStop(0.7, '#ECE9DF'); mg.addColorStop(1, '#DBD7CB');
  c.fillStyle = mg; c.fillRect(mx - mr, my - mr, mr * 2, mr * 2);
  const mrng = mulberry32(616);
  for (let i = 0; i < 26; i++) {
    const x = mx + (mrng() - 0.5) * mr * 1.75, y = my + (mrng() - 0.5) * mr * 1.75, r = 14 + mrng() * 66;
    const bg = c.createRadialGradient(x, y, 2, x, y, r);
    bg.addColorStop(0, `rgba(148,150,146,${0.07 + mrng() * 0.13})`); bg.addColorStop(1, 'rgba(148,150,146,0)');
    c.fillStyle = bg; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fill();
  }
  // ink cloud band crossing the moon's lower third
  drawInkWash(c, mx - 40, my + 150, 420, 80, 'rgba(50,52,55,0.24)', 617, 9);
  strokePath(c, [[mx - 300, my + 138], [mx - 40, my + 162], [mx + 240, my + 140]], { color: '#4A4C4F', width: 16, alpha: 0.22, seed: 618, bristles: 8 });
  c.restore();
  c.save(); c.strokeStyle = 'rgba(96,98,100,0.32)'; c.lineWidth = 2.5;
  c.beginPath(); c.arc(mx, my, mr, Math.PI * 0.75, Math.PI * 1.75); c.stroke(); c.restore();
  // distant tiny birds, upper right
  const brng = mulberry32(619);
  for (let i = 0; i < 6; i++) {
    const x = 1320 + brng() * 520, y = 130 + brng() * 120, s = 9 + brng() * 10;
    c.strokeStyle = 'rgba(24,25,27,0.8)'; c.lineWidth = 2.4; c.lineCap = 'round';
    c.beginPath(); c.moveTo(x - s, y); c.quadraticCurveTo(x - s * 0.3, y - s * 0.55, x, y); c.quadraticCurveTo(x + s * 0.3, y - s * 0.55, x + s, y); c.stroke();
  }
  // ink specks
  const rng = mulberry32(621);
  for (let i = 0; i < 80; i++) {
    const x = rng() * W, y = rng() * H * 0.62;
    c.fillStyle = `rgba(30,31,33,${0.08 + rng() * 0.26})`;
    c.beginPath(); c.arc(x, y, 0.6 + rng() * 1.3, 0, Math.PI * 2); c.fill();
  }
});

function ridgePoints(seed, baseY, amp, peaks) {
  const rng = mulberry32(seed); const pts = [[-MX - 20, baseY + 40]];
  let x = -MX - 20;
  const xEnd = W + MX + 20;
  while (x < xEnd) {
    const step = 90 + rng() * 190;
    const hgt = (0.25 + rng() * 0.75) * amp;
    pts.push([x, baseY - hgt * (0.55 + rng() * 0.45)]);
    pts.push([x + step * (0.3 + rng() * 0.4), baseY - hgt]);
    pts.push([x + step * (0.7 + rng() * 0.25), baseY - hgt * (0.35 + rng() * 0.4)]);
    x += step;
  }
  pts.push([xEnd, baseY + 40]);
  return pts;
}

const farRidgeLayer = makeLayer((c) => {
  const pts = ridgePoints(711, 700, 230, 9);
  const closed = [...pts, [W + MX + 20, H + MY], [-MX - 20, H + MY]];
  const g = c.createLinearGradient(0, 460, 0, 760);
  g.addColorStop(0, '#83868A'); g.addColorStop(0.6, '#9CA09E'); g.addColorStop(1, '#B9BBB5');
  tracePoly(c, closed); c.fillStyle = g; c.fill();
  // votive-paper stacks studding the far ridge
  const rng = mulberry32(712);
  for (let i = 0; i < 45; i++) {
    const x = rng() * W, y = 540 + rng() * 160;
    paperStack(c, x, y, 20 + rng() * 22, 9 + rng() * 7, (rng() - 0.5) * 0.7, 700 + i);
  }
  // pale rim along the crest
  c.save(); c.strokeStyle = 'rgba(240,241,236,0.55)'; c.lineWidth = 3; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke(); c.restore();
  drawInkWash(c, 900, 690, 1000, 110, 'rgba(238,239,235,0.38)', 713, 8);
});

const nearMineLayer = makeLayer((c) => {
  // jagged near mountains of votive paper, dark pitch silhouettes
  const pts = ridgePoints(721, 760, 190, 7);
  const closed = [...pts, [W + MX + 20, H + MY], [-MX - 20, H + MY]];
  const g = c.createLinearGradient(0, 560, 0, H + MY);
  g.addColorStop(0, '#3A3C3F'); g.addColorStop(0.45, '#232527'); g.addColorStop(1, '#101112');
  tracePoly(c, closed); c.fillStyle = g; c.fill();
  c.save(); tracePoly(c, closed); c.clip();
  // dense pale paper-money sheets plastered over the slopes
  const rng = mulberry32(722);
  for (let i = 0; i < 85; i++) {
    const x = -60 + rng() * (W + 120), y = 600 + rng() * 210;
    paperStack(c, x, y, 22 + rng() * 28, 10 + rng() * 9, (rng() - 0.5) * 0.9, 720 + i);
  }
  // dark dry-brush weathering strokes
  for (let i = 0; i < 10; i++) {
    const x = rng() * W, y = 610 + rng() * 260;
    strokePath(c, [[x, y], [x + 50 + rng() * 90, y + 12 + rng() * 24]], { color: '#0E0F10', width: 5 + rng() * 4, alpha: 0.14, seed: 760 + i, bristles: 7 });
  }
  c.restore();
  // moonlit crest rim
  c.save(); c.strokeStyle = 'rgba(238,239,234,0.6)'; c.lineWidth = 3.5; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke(); c.restore();

  // watchtowers: angular dark masses, slanted roofs, timber braces (flames drawn live)
  const tower = (cx, topY, botY, hw) => {
    sil(c, [[cx - hw, botY], [cx - hw * 0.88, topY + 70], [cx + hw * 0.88, topY + 70], [cx + hw, botY]], '#1B1D1F');
    c.save(); c.globalAlpha = 0.5;
    for (let yy = topY + 90; yy < botY - 20; yy += 52) line(c, [[cx - hw * 0.9, yy], [cx + hw * 0.9, yy + 10]], '#3E4043', 3);
    line(c, [[cx - hw * 0.8, topY + 84], [cx + hw * 0.8, botY - 30]], '#343638', 4);
    line(c, [[cx + hw * 0.8, topY + 84], [cx - hw * 0.8, botY - 30]], '#343638', 4);
    c.restore();
    for (const wy of [topY + 96, topY + 168]) {
      c.fillStyle = 'rgba(232,233,228,0.85)'; c.fillRect(cx - 8, wy, 16, 34);
      c.fillStyle = 'rgba(20,21,22,0.9)'; c.fillRect(cx - 8, wy + 15, 16, 3);
    }
    // slanted tile roof with upturned eaves, pale rim on the moon side
    const ry = topY, ey = topY + 62, ew = hw * 1.55;
    sil(c, [[cx - ew, ey - 12], [cx - ew * 0.82, ey], [cx - hw * 0.55, ry + 26], [cx - hw * 0.24, ry], [cx + hw * 0.24, ry], [cx + hw * 0.55, ry + 26], [cx + ew * 0.82, ey], [cx + ew, ey - 12], [cx + ew * 0.88, ey + 14], [cx - ew * 0.88, ey + 14]], '#101112');
    rim(c, [[cx - ew * 0.9, ey - 6], [cx - hw * 0.4, ry + 14], [cx, ry + 4]], 3, 0.65, cx);
    // bracket band + torch bracket pole under the eave (flame added live at TORCHES)
    c.fillStyle = '#0D0E0F'; c.fillRect(cx - hw * 0.85, topY + 66, hw * 1.7, 10);
  };
  tower(300, 522, H + MY, 58);
  tower(1010, 482, H + MY, 64);
  tower(1640, 544, H + MY, 56);

  // mine entrance: black arch with timber frame, set into the near ridge bottom-right
  c.save();
  c.beginPath();
  c.moveTo(1228, H + 40); c.lineTo(1228, 760);
  c.quadraticCurveTo(1228, 660, 1338, 660); c.quadraticCurveTo(1448, 660, 1448, 760);
  c.lineTo(1448, H + 40); c.closePath();
  c.fillStyle = '#060708'; c.fill();
  c.restore();
  c.strokeStyle = 'rgba(238,239,234,0.55)'; c.lineWidth = 4;
  c.beginPath(); c.moveTo(1228, H + 40); c.lineTo(1228, 760);
  c.quadraticCurveTo(1228, 660, 1338, 660); c.quadraticCurveTo(1448, 660, 1448, 760);
  c.lineTo(1448, H + 40); c.stroke();
  line(c, [[1228, 760], [1448, 760]], '#2A2C2E', 7);
  line(c, [[1290, 700], [1386, 700]], '#2A2C2E', 6);
  // pale paper drifts spilling from the mine mouth
  const rng2 = mulberry32(723);
  for (let i = 0; i < 40; i++) paperStack(c, 1260 + rng2() * 160, 790 + rng2() * 60, 26 + rng2() * 26, 12, (rng2() - 0.5) * 0.8, 800 + i);
  // foreground paper drifts along the bottom edge
  for (let i = 0; i < 22; i++) {
    const x = -80 + rng2() * (W + 160), y = H - 18 + rng2() * 60;
    paperStack(c, x, y, 28 + rng2() * 30, 12 + rng2() * 9, (rng2() - 0.5) * 0.7, 850 + i);
  }
});

// ---------- camera ----------
function camFor(f, fx, fy, sc) {
  const cxp = lerp(W / 2, fx, f), cyp = lerp(H / 2, fy, f), s = 1 + (sc - 1) * f;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-cxp, -cyp);
}
function drawLayer(layer, f, fx, fy, sc) {
  camFor(f, fx, fy, sc);
  ctx.drawImage(layer, -MX, -MY);
  ctx.restore();
}

// ---------- portal: swirling dark ink vortex tearing open ----------
function drawPortal(t) {
  const pp = ss(0.05, 1.7, t);
  if (pp <= 0.02) return;
  const { x: px, y: py } = PORTAL;
  // dark ink halo bleeding into the pale sky
  ctx.save(); ctx.globalAlpha = 0.34 * pp;
  ctx.drawImage(smokeDark, px - 300, py - 260, 600, 520); ctx.restore();
  drawInkWash(ctx, px, py, 260 * pp, 170 * pp, `rgba(14,15,17,${0.26 * pp})`, 301, 9);
  ctx.save();
  ctx.translate(px, py); ctx.rotate(-0.42); ctx.scale(1, 0.64);
  const swirl = t * 0.55;
  // spiral ink arms sucking inward (tapered segment strokes)
  for (let k = 0; k < 3; k++) {
    const base = swirl + k * (Math.PI * 2 / 3);
    let prev = null;
    for (let i = 0; i <= 22; i++) {
      const u = i / 22;
      const ang = base + u * 4.4;
      const r = (265 - u * 215) * pp;
      const p = [Math.cos(ang) * r, Math.sin(ang) * r];
      if (prev) {
        const wdt = 20 * (1 - u * 0.55) * pp + 3;
        line(ctx, [prev, p], i % 3 ? '#141518' : INK, wdt, 0.5 * pp);
      }
      prev = p;
    }
    // bright dry-brush core line along each arm
    const pts = [];
    for (let i = 0; i <= 14; i++) {
      const u = i / 14, ang = base + u * 4.4, r = (265 - u * 215) * pp;
      pts.push([Math.cos(ang) * r, Math.sin(ang) * r]);
    }
    line(ctx, pts, '#2E3033', 6, 0.35 * pp);
  }
  // broken rotating ring arcs around the core (reads as swirl motion)
  for (const [rr, ww, sp] of [[178, 12, 1.0], [212, 8, -0.7], [242, 5, 0.5]]) {
    const a0 = swirl * sp + rr;
    const pts = [];
    for (let i = 0; i <= 12; i++) {
      const a = a0 + (i / 12) * 2.1;
      pts.push([Math.cos(a) * rr * pp, Math.sin(a) * rr * pp]);
    }
    line(ctx, pts, INK, ww * pp + 2, 0.42 * pp);
    const pts2 = pts.map((p) => [p[0] * 1.03, p[1] * 1.03]);
    line(ctx, pts2, '#3A3C3F', (ww * 0.4) * pp + 1, 0.35 * pp);
  }
  // jagged tear core: pitch black ellipse with torn ink teeth
  const core = [];
  for (let i = 0; i < 26; i++) {
    const a = (i / 26) * Math.PI * 2;
    const rj = portalJag[i % portalJag.length];
    core.push([Math.cos(a) * 155 * pp * rj, Math.sin(a) * 155 * pp * rj]);
  }
  sil(ctx, core, '#050607');
  const inner = core.map((p) => [p[0] * 0.62, p[1] * 0.62]);
  sil(ctx, inner, '#000000');
  // (rim teeth removed: they read as a spiky sun, not a swirling tear)
  ctx.restore();
  // moonlit pale rim along the lower tear edge (in world space)
  ctx.save(); ctx.globalAlpha = 0.55 * pp;
  ctx.strokeStyle = '#ECECE4'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.ellipse(px, py, 165 * pp, 108 * pp, -0.42, Math.PI * 0.15, Math.PI * 0.85); ctx.stroke();
  ctx.restore();
  // ink streaks spiralling in + splatter fringe
  ctx.save();
  for (const s of portalStreaks) {
    const a = s.ang + t * 0.35;
    const rr = s.r * (0.55 + 0.45 * pp);
    const x = px + Math.cos(a) * rr, y = py + Math.sin(a) * rr * 0.66;
    const ta = a + Math.PI / 2;
    line(ctx, [[x, y], [x + Math.cos(ta) * s.len * pp, y + Math.sin(ta) * s.len * pp * 0.66]], INK, 3.5, 0.5 * pp);
  }
  ctx.restore();
  drawSplatter(ctx, px, py, { radius: 250 * pp, count: Math.max(3, Math.floor(42 * pp)), color: INK, alpha: 0.75 * pp, seed: 99 });
}

// ---------- giant black-ink bird crossing the moon (ref #16 homage) ----------
function drawBird(t) {
  const u = clamp((t - 0.4) / 4.6, 0, 1);          // steady flight: moon centre ~2s, gone by ~5s
  if (u <= 0.01) return;
  const bx = lerp(-60, 2100, u);
  const by = 190 + Math.sin(t * 0.85) * 14;
  const flapAmt = Math.sin(t * 1.65) * 30;       // wingtip lift over the flap cycle
  ctx.save();
  ctx.translate(bx, by);
  ctx.scale(0.78, 0.78);
  ctx.globalAlpha = ss(0.4, 0.9, t) * (1 - ss(4.4, 5.1, t));
  const wing = (dir) => {
    // swept wing: arched leading edge to the tip, then long primary-feather fingers
    // stepping down the trailing edge (each finger = outer tip + inner notch)
    const raw = [
      [16, -8], [70, -34], [140, -62], [205, -80], [258, -82], [284, -60],
      [274, -24], [242, -36], [252, -2], [222, -12], [230, 20], [200, 8], [204, 38], [174, 24],
      [128, 36], [62, 38], [28, 16],
    ];
    const pts = raw.map(([x, y]) => {
      const liftU = clamp((Math.abs(x) - 50) / 230, 0, 1);
      return [dir * x, y - flapAmt * liftU];
    });
    sil(ctx, pts, INK);
    // feather texture strokes inside the wing
    for (let i = 0; i < 4; i++) {
      const fx0 = dir * (55 + i * 48), fy0 = -14 - i * 6 - flapAmt * 0.35;
      line(ctx, [[fx0, fy0], [fx0 + dir * 56, fy0 + 15]], '#2B2D30', 5, 0.55);
    }
    // pale moon rim-light along the leading edge ("golden rim" read as moon rim under the 2-accent rule)
    rim(ctx, [[dir * 36, -16 - flapAmt * 0.1], [dir * 150, -56 - flapAmt * 0.45], [dir * 252, -80 - flapAmt * 0.85]], 3.2, 0.85, 401 + dir);
  };
  wing(-1); wing(1);
  // fanned tail with finger notches (trailing, left)
  sil(ctx, [[-74, -2], [-152, -30], [-172, -10], [-154, 6], [-176, 26], [-150, 32], [-156, 54], [-108, 40], [-76, 22]], INK);
  rim(ctx, [[-140, -22], [-164, 22], [-140, 46]], 2.8, 0.55, 405);
  // body: thick angular mass so the bird reads at thumbnail size
  sil(ctx, [[96, -6], [58, -26], [-12, -30], [-72, -16], [-86, 8], [-32, 28], [46, 30], [86, 14]], INK);
  // head + hooked beak thrusting right
  sil(ctx, [[58, -24], [86, -30], [104, -18], [106, -2], [96, 12], [72, 12], [60, 0]], INK);
  sil(ctx, [[98, -14], [134, -6], [138, 4], [116, 6], [102, 8]], INK);      // upper beak
  sil(ctx, [[104, 10], [124, 16], [104, 20]], INK);                            // lower beak hook
  rim(ctx, [[64, -26], [92, -26], [102, -8]], 2.6, 0.8, 406);
  // talons tucked under body (small claw silhouettes)
  sil(ctx, [[-6, 28], [6, 44], [16, 32], [8, 24]], INK);
  sil(ctx, [[24, 26], [36, 40], [44, 28], [36, 20]], INK);
  ctx.restore();
}

// ---------- money-note / coin drawing ----------
function drawNote(c, x, y, size, rot, alpha, seal, glyph) {
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = alpha;
  const w = 48 * size, h = 30 * size;
  c.fillStyle = '#EDEAE0'; c.fillRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = 'rgba(16,17,18,0.9)'; c.lineWidth = 2.4 * size;
  c.strokeRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = 'rgba(16,17,18,0.45)'; c.lineWidth = 1.4 * size;
  c.strokeRect(-w * 0.36, -h * 0.32, w * 0.72, h * 0.64);
  // banknote motif: centre coin-circle + denomination bars (deterministic per note)
  c.strokeStyle = 'rgba(18,19,20,0.85)'; c.lineWidth = 2 * size; c.lineCap = 'round';
  c.beginPath(); c.arc(0, -h * 0.04, h * 0.2, 0, Math.PI * 2); c.stroke();
  c.fillStyle = 'rgba(18,19,20,0.85)';
  c.fillRect(-size * 2.2, -h * 0.04 - size * 2.2, size * 4.4, size * 4.4); // square coin hole
  c.strokeStyle = 'rgba(18,19,20,0.7)';
  c.beginPath();
  c.moveTo(-w * 0.2, h * 0.24); c.lineTo(w * 0.2, h * 0.24);
  c.moveTo(-w * 0.14, h * 0.36); c.lineTo(w * 0.14, h * 0.36);
  c.stroke();
  void glyph;
  if (seal) { c.fillStyle = CRIMSON_B; c.fillRect(w * 0.2, -h * 0.22, 9 * size, 9 * size); }
  c.restore();
}
function drawCoin(c, x, y, size, rot, alpha) {
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = alpha;
  const r = 11 * size;
  c.fillStyle = '#D5D3C8';
  c.beginPath(); c.arc(0, 0, r, 0, Math.PI * 2); c.fill();
  c.strokeStyle = 'rgba(16,17,18,0.9)'; c.lineWidth = 2.2 * size; c.stroke();
  c.strokeStyle = 'rgba(16,17,18,0.5)'; c.lineWidth = 1.4 * size;
  c.beginPath(); c.arc(0, 0, r * 0.68, 0, Math.PI * 2); c.stroke();
  c.fillStyle = '#141518'; c.fillRect(-r * 0.3, -r * 0.3, r * 0.6, r * 0.6); // square cash-coin hole
  c.restore();
}
function particlePos(p, t, isCoin) {
  const s = fract(p.u0 + t * p.sp);
  const [x, y] = bez(s); const [tx, ty] = bezTan(s);
  const spread = (isCoin ? 1.25 : 1.0) * (0.85 + s * 0.75);
  return { s, x: x - ty * p.lat * spread, y: y + tx * p.lat * spread, a: ss(0.02, 0.16, s) * (1 - ss(0.94, 1, s)) };
}
function drawTorrent(t, foreground) {
  // diagonal speed streaks (ref #11 projectile-wipe homage)
  if (!foreground) {
    for (const st of streaks) {
      const s = fract(st.u0 + t * st.sp);
      const [x, y] = bez(s); const [tx, ty] = bezTan(s);
      const spread = 0.85 + s * 0.75;
      const px = x - ty * st.lat * spread, py = y + tx * st.lat * spread;
      const fade = ss(0, 0.1, s) * (1 - ss(0.9, 1, s));
      line(ctx, [[px, py], [px + tx * st.len, py + ty * st.len]], '#26282A', st.w, st.a * fade);
    }
  }
  for (const n of notes) {
    if (n.fore !== foreground) continue;
    const p = particlePos(n, t, false);
    if (p.a <= 0.01) continue;
    // notes appear only once the portal has torn open enough to spill them
    const spill = ss(0.35, 1.5, t + (1 - p.s) * 0.4);
    drawNote(ctx, p.x, p.y, n.sc * (0.45 + p.s * 1.05), n.ph + t * n.spin, p.a * spill, n.seal, n.glyph);
  }
  for (const cn of coins) {
    if (cn.fore !== foreground) continue;
    const p = particlePos(cn, t, true);
    if (p.a <= 0.01) continue;
    const spill = ss(0.35, 1.5, t + (1 - p.s) * 0.4);
    drawCoin(ctx, p.x, p.y, cn.sc * (0.45 + p.s * 1.05), cn.ph + t * cn.spin, p.a * spill);
  }
}

// ---------- Linh: tiny tumbling sumi-e silhouette + trailing teal ribbon ----------
function trailRibbon(c, ax, ay, dx, dy, t, len, w0, seed) {
  const segs = 22; const top = [], bot = [];
  const px = -dy, py = dx;
  for (let i = 0; i <= segs; i++) {
    const u = i / segs;
    const wave = Math.sin(u * 7.5 - t * 7 + seed) * 30 * Math.pow(u, 0.8)
      + Math.cos(u * 13 - t * 9.5) * 11 * u;
    const x = ax + dx * u * len + px * wave;
    const y = ay + dy * u * len + py * wave - u * u * 26;
    const w = w0 * (1 - u * 0.72) * (0.85 + 0.15 * Math.sin(u * 9 - t * 7));
    top.push([x, y - w * 0.5]); bot.push([x, y + w * 0.5]);
  }
  c.save();
  c.fillStyle = TEAL_D; c.globalAlpha = 0.9;
  c.beginPath(); c.moveTo(top[0][0], top[0][1] + 3);
  top.forEach((p) => c.lineTo(p[0], p[1] + 3));
  for (let i = bot.length - 1; i >= 0; i--) c.lineTo(bot[i][0], bot[i][1] + 3);
  c.closePath(); c.fill();
  const g = c.createLinearGradient(ax, ay, ax + dx * len, ay + dy * len);
  g.addColorStop(0, TEAL_D); g.addColorStop(0.35, TEAL); g.addColorStop(0.8, TEAL_B); g.addColorStop(1, TEAL);
  c.fillStyle = g; c.globalAlpha = 0.96;
  c.beginPath(); c.moveTo(top[0][0], top[0][1]);
  top.forEach((p) => c.lineTo(p[0], p[1]));
  for (let i = bot.length - 1; i >= 0; i--) c.lineTo(bot[i][0], bot[i][1]);
  c.closePath(); c.fill();
  c.restore();
}
function drawLinh(t) {
  const u = Math.pow(ss(0.6, 5.9, t), 1.08);
  if (u <= 0.005 && t < 0.6) return;
  const [lx, ly] = lbez(u);
  const [vx, vy] = lbezTan(u);
  const emerge = ss(0.6, 1.5, t);
  // pale mist glow travelling with her, separating the black silhouette from money/dark ridge
  ctx.save(); ctx.globalAlpha = 0.6 * emerge;
  ctx.drawImage(mistLight, lx - 190, ly - 130, 380, 260); ctx.restore();
  // ribbons trail up-left against the fall, fluttering (drawn unrotated in world space)
  ctx.save(); ctx.globalAlpha = emerge;
  trailRibbon(ctx, lx - vx * 14, ly - vy * 14 - 10, -vx * 0.92 - 0.18, -vy * 0.92 - 0.30, t, 395, 29, 1.7);
  trailRibbon(ctx, lx - vx * 8 + 10, ly - vy * 8 + 6, -vx * 0.85 - 0.05, -vy * 0.85 - 0.44, t, 265, 18, 4.2);
  ctx.restore();
  // figure, tumbling
  const rot = 0.65 + t * 2.05;
  const sc = (1.35 + u * 0.45) * (0.4 + 0.6 * emerge);
  ctx.save();
  ctx.translate(lx, ly); ctx.rotate(rot); ctx.scale(sc, sc);
  ctx.globalAlpha = emerge;
  // trailing tattered cloak mass (wind streams local -x/up)
  sil(ctx, [[-6, -38], [-44, -30], [-70, -6], [-88, 26], [-72, 30], [-58, 12], [-52, 38], [-34, 56], [-12, 44], [-4, 20]]);
  strokePath(ctx, [[-16, -20], [-40, 6], [-46, 34]], { color: '#26282B', width: 6, alpha: 0.8, seed: 501, bristles: 6 });
  // scissored legs in tapered trouser silhouettes (no tube arms, angular cloth)
  sil(ctx, [[-4, 26], [14, 44], [30, 76], [20, 82], [4, 58], [-8, 40]]);
  sil(ctx, [[-10, 28], [-22, 52], [-30, 84], [-18, 86], [-4, 60], [2, 38]]);
  // torso + sash wedge
  sil(ctx, [[-14, -34], [12, -38], [16, -6], [6, 30], [-12, 30], [-18, -4]]);
  sil(ctx, [[-16, -2], [16, -6], [15, 6], [-16, 10]], '#1E2022');
  // reaching arm: billowing sleeve -> tapered forearm -> claw hand (silhouette)
  sil(ctx, [[10, -32], [34, -44], [58, -52], [64, -42], [52, -30], [28, -20], [12, -18]]);
  sil(ctx, [[54, -48], [74, -56], [78, -50], [62, -40]]);
  sil(ctx, [[72, -56], [84, -62], [86, -56], [76, -48]]);
  sil(ctx, [[74, -48], [86, -48], [84, -42], [74, -42]]);
  rim(ctx, [[16, -34], [42, -46], [60, -52]], 2.6, 0.8, 502);
  // trailing arm back along the cloak
  sil(ctx, [[-12, -28], [-36, -14], [-52, 8], [-44, 14], [-24, 2], [-8, -12]]);
  // head: windswept bob hair + shadowed profile (nose/chin rim), no cartoon features
  sil(ctx, [[-16, -48], [-24, -30], [-18, -24], [-4, -38]]);
  const hair = [[-20, -44], [-44, -58], [-62, -60], [-48, -46], [-58, -38], [-40, -34], [-30, -26], [-14, -28], [-10, -44]];
  sil(ctx, hair);
  for (let i = 0; i < 3; i++) {
    strokePath(ctx, [[-22 - i * 8, -46 - i * 3], [-44 - i * 8, -52 + Math.sin(t * 3 + i * 2) * 3], [-58 - i * 6, -44 - i * 4]], { color: INK, width: 4, alpha: 0.9, seed: 510 + i, bristles: 5 });
  }
  // face profile mass thrusting forward-down (local +x), face in shadow
  sil(ctx, [[-12, -52], [4, -58], [14, -50], [16, -42], [24, -36], [22, -32], [16, -30], [18, -24], [12, -16], [0, -14], [-8, -22], [-14, -38]]);
  rim(ctx, [[6, -56], [14, -48], [15, -41], [22, -34], [14, -28], [16, -20]], 2.4, 0.85, 503);
  rim(ctx, [[2, -58], [10, -60]], 2.2, 0.6, 504);
  ctx.restore();
}

// ---------- crimson watchtower torches ----------
function drawTorches(t) {
  for (const tc of TORCHES) {
    // bracket pole
    line(ctx, [[tc.x, tc.y + 16], [tc.x, tc.y - 12]], '#0D0E0F', 5);
    sil(ctx, [[tc.x - 9, tc.y - 10], [tc.x + 9, tc.y - 10], [tc.x + 6, tc.y - 20], [tc.x - 6, tc.y - 20]], '#141518');
    const flick = 0.82 + 0.22 * Math.sin(t * 11 + tc.ph * 7) + 0.12 * Math.sin(t * 23 + tc.ph * 3);
    const sway = Math.sin(t * 6 + tc.ph * 5) * 3;
    // crimson glow bloom
    const gr = ctx.createRadialGradient(tc.x + sway, tc.y - 34, 2, tc.x + sway, tc.y - 34, 84 * flick);
    gr.addColorStop(0, `rgba(194,30,30,${0.42 * flick})`); gr.addColorStop(1, 'rgba(194,30,30,0)');
    ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(tc.x + sway, tc.y - 34, 84 * flick, 0, Math.PI * 2); ctx.fill();
    // teardrop flame: dark crimson body, bright core
    const fh = 46 * flick;
    sil(ctx, [[tc.x - 13, tc.y - 18], [tc.x + sway * 0.4 - 6, tc.y - 18 - fh], [tc.x + sway, tc.y - 22 - fh * 1.25], [tc.x + sway * 0.4 + 8, tc.y - 18 - fh * 0.8], [tc.x + 13, tc.y - 18]], CRIMSON_D);
    sil(ctx, [[tc.x - 8, tc.y - 18], [tc.x + sway * 0.3, tc.y - 20 - fh * 0.72], [tc.x + sway * 0.6 + 4, tc.y - 18 - fh * 0.45], [tc.x + 8, tc.y - 18]], CRIMSON_B);
    // rising ember
    const ey = tc.y - 30 - ((t * 26 + tc.ph * 31) % 54);
    ellipse(ctx, tc.x + sway + Math.sin(t * 3 + tc.ph) * 6, ey, 2.2, 2.2, CRIMSON_B, 0.8 * (1 - (tc.y - 30 - ey) / 60));
  }
}

// ---------- calligraphy card (local: Times italic shapes the stacked diacritic in "Tiền" cleanly) ----------
function drawKimCard(c, t) {
  const p = ss(4.1, 5.1, t);
  if (p <= 0.01) return;
  c.save();
  c.globalAlpha = easeOutCubic(p);
  c.translate(1660, 128 + (1 - easeOutCubic(p)) * 16);
  c.font = 'italic 700 66px "Times New Roman", Georgia, serif';
  c.textAlign = 'left'; c.textBaseline = 'middle';
  c.shadowColor = 'rgba(250,250,246,0.5)'; c.shadowBlur = 12;
  c.fillStyle = '#151619';
  c.fillText('Kim', 0, 0);
  c.fillText('Tiền', 0, 62);
  c.shadowBlur = 0;
  // crimson seal stamp left of the calligraphy
  c.fillStyle = CRIMSON_B;
  c.fillRect(-48, 8, 22, 48);
  c.strokeStyle = 'rgba(255,255,255,0.45)'; c.lineWidth = 1.2;
  c.strokeRect(-46, 10, 18, 44);
  c.fillStyle = '#f4f4f2';
  c.font = '700 9px "Times New Roman", serif';
  c.textAlign = 'center';
  'TƯỞNG'.slice(0, 4).split('').forEach((ch, i) => c.fillText(ch, -37, 22 + i * 10));
  c.restore();
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  const prog = easeInOutCubic(tt / 6);
  // diagonal sweeping pan following the torrent down toward the mine
  const fx = lerp(770, 1175, prog), fy = lerp(335, 575, prog), sc = lerp(1.0, 1.13, prog);
  const bleed = clamp(1 - tt / 0.35, 0, 1);

  ctx.fillStyle = '#C9CCCE'; ctx.fillRect(0, 0, W, H);
  drawLayer(skyLayer, 0.22, fx, fy, sc);
  drawLayer(farRidgeLayer, 0.5, fx, fy, sc);
  // portal behind the bird/money, in front of the moon (parallax .68)
  camFor(0.68, fx, fy, sc);
  ctx.save(); ctx.globalAlpha = 0.6;
  ctx.drawImage(mistLight, 250, 120, 1500, 560); ctx.restore();
  drawPortal(tt);
  ctx.restore();
  // giant bird crossing the moon (parallax .8, in front of portal edge)
  camFor(0.8, fx, fy, sc);
  drawBird(tt);
  ctx.restore();
  drawLayer(nearMineLayer, 0.9, fx, fy, sc);
  // torches ride with the near layer
  camFor(0.9, fx, fy, sc);
  drawTorches(tt);
  ctx.restore();
  // money torrent (back layer) + Linh + foreground money (full parallax 1.0)
  camFor(1.0, fx, fy, sc);
  drawTorrent(tt, false);
  drawTorrent(tt, true);
  drawLinh(tt);
  ctx.restore();
  // drifting mist bands (foreground parallax)
  camFor(1.12, fx, fy, sc);
  for (const m of mists) {
    const x = m.x + Math.sin(tt * 0.18 * m.sp * 0.1 + m.ph) * 70;
    ctx.save(); ctx.globalAlpha = m.a * 0.45;
    ctx.drawImage(m.dark ? mistDark : mistLight, x - m.w / 2, m.y - 55, m.w, m.w * 0.32);
    ctx.restore();
  }
  ctx.restore();

  // opening ink-bleed from black wash (first 0.5s)
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(9,10,11,${bleed * 0.38})`; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.globalAlpha = bleed * 0.32;
    ctx.drawImage(mistDark, 300, 200, 1300, 430); ctx.restore();
  }
  drawInkVignette(ctx, W, H, 0.22);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.15;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();

  // brush calligraphy card, dark ink on the pale sky, crimson seal (NFC precomposed)
  drawKimCard(ctx, tt);
};

window.renderAt(0);
window.SHOT_READY = true;
