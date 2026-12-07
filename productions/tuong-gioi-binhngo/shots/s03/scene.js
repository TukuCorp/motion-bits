// bn-s03 "Lớp Văn Bênh Mỵ Châu" — Bình Ngô thủy mặc, 1920x824, 5.0s, 24fps.
// High-key pale silver-mist classroom, pitch-black sumi-e silhouettes with thin white rim-light.
// Linh stands center-left defiant (bob profile facing right), shadowy laughing classmates seated
// at desks right, dark chalkboard with faint chalk 'Mỵ Châu' behind them, Hero Teal ribbon whips
// behind Linh. Heroic slow push-in toward Linh; brush card 'Linh' + teal seal in clean negative space (top-left).
// Deterministic: everything seeded at init (mulberry32); renderAt(t) is a pure function of t.
import {
  mulberry32, clamp, lerp, easeInOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush, drawSplatter, drawFlowingRibbon,
  drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, MX = 260, MY = 140;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const INK = '#0B0C0D';
const TEAL = '#10B090', TEAL_D = '#0D7A66', TEAL_B = '#38D9B5';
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
function rectPaper(c, x, y, w, h, rot, fill, alpha) {
  c.save(); c.translate(x, y); c.rotate(rot); c.globalAlpha = alpha; c.fillStyle = fill;
  c.fillRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = 'rgba(20,21,22,0.35)'; c.lineWidth = 1.6; c.strokeRect(-w / 2, -h / 2, w, h);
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
const mistLight = makePuffSprite(640, 220, 'rgba(244,245,242,0.20)', 31);
const mistDark = makePuffSprite(640, 220, 'rgba(16,17,19,0.20)', 37, true);
const paperTex = createPaperTexture(W, H, 103);

// ---------- precomputed deterministic detail ----------
const mistsLow = [], dustMotes = [], floorPapers = [];
{
  const rng = mulberry32(9031);
  for (let i = 0; i < 8; i++) mistsLow.push({ x: rng() * W, y: 640 + rng() * 130, w: 420 + rng() * 380, a: 0.4 + rng() * 0.3, sp: 6 + rng() * 10, ph: rng() * 7 });
  for (let i = 0; i < 56; i++) dustMotes.push({ x: 420 + rng() * 1150, y: 110 + rng() * 520, r: 0.8 + rng() * 2.1, ph: rng() * 7, sp: 0.5 + rng() * 1.3 });
  for (let i = 0; i < 4; i++) floorPapers.push({ x: 980 + rng() * 680, y: 648 + rng() * 110, w: 32 + rng() * 22, h: 20 + rng() * 16, rot: (rng() - 0.5) * 0.8, a: 0.35 + rng() * 0.2 });
}
// chalk scribble lines for the board (fixed at init)
const chalkLines = [];
{
  const rng = mulberry32(9041);
  for (let i = 0; i < 5; i++) {
    const y = 338 + i * 19 + rng() * 5;
    chalkLines.push({ y, x0: 1180 + rng() * 90, len: 230 + rng() * 260, wob: rng() * 6 });
  }
}
function makeLayer(drawFn) {
  const c = document.createElement('canvas'); c.width = W + MX * 2; c.height = H + MY * 2;
  const g = c.getContext('2d'); g.translate(MX, MY); drawFn(g); return c;
}

// ---------- BACK WALL: pale mist, tall windows, dark chalkboard ----------
const wallLayer = makeLayer((c) => {
  const g = c.createLinearGradient(0, -MY, 0, H);
  g.addColorStop(0, '#B8BCBE'); g.addColorStop(0.45, '#CDCFCE'); g.addColorStop(0.78, '#DEDFDB'); g.addColorStop(1, '#E6E7E4');
  c.fillStyle = g; c.fillRect(-MX, -MY, W + MX * 2, H + MY * 2);
  // ink-wash storm/ceiling shadow banking across the top (classroom dissolves into mist)
  drawInkWash(c, 520, 46, 640, 110, 'rgba(42,44,47,0.34)', 11, 10);
  drawInkWash(c, 1420, 40, 720, 110, 'rgba(42,44,47,0.32)', 12, 10);
  drawInkWash(c, 960, 96, 560, 80, 'rgba(60,62,65,0.22)', 13, 8);
  // ceiling beam: one long dark ink band with dry-brush streaks (thin, kept high)
  sil(c, [[-MX, 34], [W + MX, 34], [W + MX, 50], [-MX, 50]], 'rgba(22,23,25,0.55)');
  const brng = mulberry32(15);
  for (let i = 0; i < 8; i++) {
    const y = 88 + brng() * 44, x0 = 520 + brng() * W * 0.55; // keep the card's negative space (top-left) clean
    strokePath(c, [[x0, y], [x0 + 200 + brng() * 240, y + (brng() - 0.5) * 18]], { color: '#3A3C3F', width: 8 + brng() * 9, alpha: 0.14 + brng() * 0.1, seed: 100 + i, bristles: 8 });
  }
  // tall classroom windows behind Linh — brighter than the wall so her black silhouette pops
  const windowPane = (x, y, w, h) => {
    c.save();
    tracePoly(c, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]); c.clip();
    const wg = c.createLinearGradient(x, y, x, y + h);
    wg.addColorStop(0, '#F2F3EF'); wg.addColorStop(0.6, '#E2E4DE'); wg.addColorStop(1, '#CDCFCA');
    c.fillStyle = wg; c.fillRect(x, y, w, h);
    drawInkWash(c, x + w * 0.5, y + h * 0.38, w * 0.42, h * 0.3, 'rgba(246,247,243,0.26)', 21 + x, 6);
    drawInkWash(c, x + w * 0.3, y + 30, w * 0.3, 60, 'rgba(120,124,126,0.13)', 31 + x, 6);
    // distant rooftop ink shapes glimpsed through the glass, low and faint
    sil(c, [[x + 8, y + h - 26], [x + w * 0.3, y + h - 58], [x + w * 0.55, y + h - 34], [x + w * 0.8, y + h - 66], [x + w - 8, y + h - 30], [x + w - 8, y + h], [x + 8, y + h]], 'rgba(66,69,72,0.55)');
    c.restore();
    tracePoly(c, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]);
    c.strokeStyle = '#232527'; c.lineWidth = 10; c.stroke();
    // mullions
    line(c, [[x + w / 2, y], [x + w / 2, y + h]], '#232527', 7);
    line(c, [[x, y + h * 0.34], [x + w, y + h * 0.34]], '#232527', 7);
    line(c, [[x, y + h * 0.67], [x + w, y + h * 0.67]], '#232527', 6);
    // sill + pale rim on the top edge (window light)
    c.fillStyle = '#16181A'; c.fillRect(x - 10, y + h, w + 20, 14);
    rim(c, [[x + 4, y + 4], [x + w - 4, y + 4]], 3, 0.7, 41 + x);
  };
  windowPane(452, 96, 252, 392);
  windowPane(726, 96, 252, 392);
  // pale glow halo low behind where Linh will stand
  drawInkWash(c, 700, 470, 560, 190, 'rgba(250,250,246,0.42)', 16, 8);
  // ---- dark ink chalkboard, right (kept inside the push-in's visible right edge) ----
  const bx = 1096, by = 104, bw = 624, bh = 350;
  // frame
  c.fillStyle = '#141518'; c.fillRect(bx - 14, by - 14, bw + 28, bh + 28);
  c.save();
  tracePoly(c, [[bx, by], [bx + bw, by], [bx + bw, by + bh], [bx, by + bh]]); c.clip();
  const bg2 = c.createLinearGradient(bx, by, bx + bw, by + bh);
  bg2.addColorStop(0, '#242628'); bg2.addColorStop(0.5, '#191B1D'); bg2.addColorStop(1, '#212325');
  c.fillStyle = bg2; c.fillRect(bx, by, bw, bh);
  // smeared chalk-cloud erasure washes
  drawInkWash(c, bx + 180, by + 250, 260, 90, 'rgba(226,227,222,0.13)', 51, 8);
  drawInkWash(c, bx + 560, by + 90, 230, 80, 'rgba(226,227,222,0.10)', 52, 8);
  drawInkWash(c, bx + 380, by + 300, 320, 70, 'rgba(226,227,222,0.09)', 53, 7);
  // faint chalk ghost lines (erased writing under the smear)
  c.save(); c.globalAlpha = 0.16; c.strokeStyle = '#EDEEE8'; c.lineWidth = 3;
  for (let i = 0; i < 5; i++) {
    const y = by + 300 + i * 20;
    c.beginPath(); c.moveTo(bx + 40, y);
    c.quadraticCurveTo(bx + bw / 2, y - 6, bx + bw - 60 - i * 22, y + 3); c.stroke();
  }
  c.restore();
  // THE chalk writing: Mỵ Châu, faint but readable (NFC precomposed)
  c.save();
  c.font = 'italic 700 92px Georgia, "Times New Roman", serif';
  c.textAlign = 'center'; c.textBaseline = 'middle';
  c.shadowColor = 'rgba(240,241,236,0.55)'; c.shadowBlur = 9;
  c.fillStyle = 'rgba(242,243,238,0.82)';
  c.fillText('Mỵ Châu', bx + bw / 2 + 14, by + 138);
  c.shadowBlur = 3;
  c.fillStyle = 'rgba(242,243,238,0.5)';
  c.fillText('Mỵ Châu', bx + bw / 2 + 17, by + 141);
  c.restore();
  // chalk underline flourish + lesson scribble lines below
  c.save(); c.strokeStyle = 'rgba(240,241,236,0.65)'; c.lineWidth = 4; c.lineCap = 'round';
  c.beginPath(); c.moveTo(bx + bw / 2 - 190, by + 208);
  c.quadraticCurveTo(bx + bw / 2, by + 224, bx + bw / 2 + 205, by + 202); c.stroke();
  c.lineWidth = 3; c.globalAlpha = 0.55;
  for (const cl of chalkLines) {
    c.beginPath(); c.moveTo(cl.x0, cl.y);
    c.quadraticCurveTo(cl.x0 + cl.len / 2, cl.y + cl.wob - 4, cl.x0 + cl.len, cl.y + cl.wob); c.stroke();
  }
  c.restore();
  // chalk feather doodle, top-left corner of the board
  c.save(); c.translate(bx + 92, by + 66); c.rotate(-0.5);
  c.strokeStyle = 'rgba(240,241,236,0.6)'; c.lineWidth = 3; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-34, 22); c.quadraticCurveTo(0, -26, 34, -30); c.stroke();
  c.lineWidth = 2;
  for (let i = 0; i < 6; i++) {
    const t = i / 5, fx = -26 + t * 54, fy = 14 - t * 40;
    c.beginPath(); c.moveTo(fx, fy); c.lineTo(fx + 12, fy - 10); c.stroke();
    c.beginPath(); c.moveTo(fx, fy); c.lineTo(fx - 11, fy - 4); c.stroke();
  }
  c.restore();
  c.restore();
  // board frame pale top rim (light catching the frame)
  rim(c, [[bx - 12, by - 12], [bx + bw + 12, by - 12]], 3, 0.55, 61);
  // chalk tray with stubs
  c.fillStyle = '#101112'; c.fillRect(bx - 6, by + bh + 14, bw + 12, 12);
  c.fillStyle = 'rgba(240,241,236,0.85)';
  c.fillRect(bx + 120, by + bh + 8, 26, 6); c.fillRect(bx + 520, by + bh + 8, 20, 6);
  // floor papers hinted at the wall base, faint (drawn again dynamically crisper near desks)
  const frng = mulberry32(71);
  for (let i = 0; i < 60; i++) {
    const x = frng() * W, y = frng() * H * 0.55;
    c.fillStyle = `rgba(30,31,33,${0.06 + frng() * 0.16})`;
    c.beginPath(); c.arc(x, y, 0.6 + frng() * 1.4, 0, Math.PI * 2); c.fill();
  }
});

// ---------- FLOOR ----------
const floorLayer = makeLayer((c) => {
  const horizon = 498;
  const g = c.createLinearGradient(0, horizon, 0, H + MY * 0.5);
  g.addColorStop(0, '#A6A9AB'); g.addColorStop(0.4, '#7C7F82'); g.addColorStop(1, '#3A3C3E');
  c.fillStyle = g; c.fillRect(-MX, horizon, W + MX * 2, H + MY - horizon);
  c.save(); c.beginPath(); c.rect(-MX, horizon, W + MX * 2, H + MY - horizon); c.clip();
  // floorboard perspective fan toward a vanishing point right-of-centre
  const vx = 1260;
  for (let x = -400; x <= W + 400; x += 150) {
    line(c, [[vx + (x - vx) * 0.12, horizon], [x, H + 60]], 'rgba(16,17,18,0.4)', 3);
  }
  for (const [y, sag] of [[544, 8], [594, 13], [656, 20], [732, 28]]) {
    c.strokeStyle = 'rgba(16,17,18,0.45)'; c.lineWidth = 3.5;
    c.beginPath(); c.moveTo(-MX, y); c.quadraticCurveTo(W / 2, y + sag, W + MX, y); c.stroke();
  }
  // ink scuffs + speckle
  const rng = mulberry32(81);
  for (let i = 0; i < 130; i++) ellipse(c, rng() * W, horizon + 20 + rng() * 260, 1 + rng() * 3.4, 0.8 + rng() * 2, '#101112', 0.18 + rng() * 0.3);
  for (let i = 0; i < 22; i++) {
    let x = -60 + rng() * (W + 120), y = horizon + 40 + rng() * 220;
    c.strokeStyle = 'rgba(14,15,16,0.45)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x, y);
    for (let sIdx = 0; sIdx < 4; sIdx++) { x += (rng() - 0.5) * 58; y += rng() * 13; c.lineTo(x, y); }
    c.stroke();
  }
  c.restore();
  // bright mist eating the floor/wall junction behind the desks
  drawInkWash(c, 900, 512, 760, 70, 'rgba(238,239,235,0.4)', 83, 8);
  drawInkWash(c, 1550, 520, 560, 70, 'rgba(238,239,235,0.34)', 84, 8);
});

function drawLayerImage(layer, factor, prog, focusX = 820, focusY = 390) {
  const s = 1 + 0.16 * prog * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-focusX - 20 * prog * factor, -focusY - 6 * prog * factor);
  ctx.translate(-MX, -MY);
  ctx.drawImage(layer, 0, 0);
  ctx.restore();
}
function camTransform(factor, prog, focusX = 820, focusY = 390) {
  const s = 1 + 0.16 * prog * factor;
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(s, s);
  ctx.translate(-focusX - 20 * prog * factor, -focusY - 6 * prog * factor);
}

// ---------- seated laughing classmate (shadowy ink silhouette behind a desk) ----------
// Facing left toward Linh: profile head tilted back in laughter, shoulders shaking.
function drawClassmate(c, t, x, seatY, sc, phase, variant, laugh) {
  const bob = Math.sin(t * 7.2 + phase) * 5 * laugh + Math.sin(t * 1.3 + phase) * 1.2;
  const tilt = -0.21 * laugh + Math.sin(t * 7.2 + phase + 0.6) * 0.04 * laugh; // head thrown back laughing
  const shakeX = Math.sin(t * 9.1 + phase) * 1.6 * laugh;
  c.save(); c.translate(x + shakeX, seatY);
  // chair back behind the torso
  sil(c, [[-52 * sc, 10 * sc], [-56 * sc, -86 * sc], [-40 * sc, -104 * sc], [38 * sc, -104 * sc], [54 * sc, -86 * sc], [50 * sc, 10 * sc]], '#2E3033');
  // torso mass: angular shoulders, seated block dissolving behind the desk
  sil(c, [[-58 * sc, 30 * sc], [-52 * sc, -118 * sc], [-28 * sc, -152 * sc], [30 * sc, -156 * sc], [56 * sc, -120 * sc], [58 * sc, 30 * sc], [22 * sc, 44 * sc], [-24 * sc, 42 * sc]], INK);
  strokePath(c, [[-30 * sc, -130 * sc], [-36 * sc, -30 * sc], [-30 * sc, 26 * sc]], { color: '#26282B', width: 7 * sc, alpha: 0.7, seed: 300 + phase, bristles: 6 });
  // head group (tilted back, laughing), profile facing left
  c.save(); c.translate(2 * sc, -168 * sc + bob); c.rotate(tilt); c.translate(-2 * sc, 168 * sc);
  c.translate(0, bob * 0.4);
  // neck
  sil(c, [[-14 * sc, -150 * sc], [16 * sc, -152 * sc], [14 * sc, -176 * sc], [-12 * sc, -174 * sc]], INK);
  // head profile mass facing left (brow/nose/chin on the left edge)
  traceSmooth(c, [[-2 * sc, -248 * sc], [-30 * sc, -238 * sc], [-42 * sc, -218 * sc], [-40 * sc, -206 * sc], [-52 * sc, -196 * sc], [-48 * sc, -188 * sc], [-54 * sc, -182 * sc], [-44 * sc, -172 * sc], [-30 * sc, -160 * sc], [-8 * sc, -156 * sc], [16 * sc, -162 * sc], [30 * sc, -180 * sc], [32 * sc, -214 * sc], [24 * sc, -240 * sc], [8 * sc, -252 * sc]]);
  c.fillStyle = INK; c.fill();
  // hair variants
  if (variant === 0) { // ponytail flying up-back with laughter
    const fl = Math.sin(t * 6.4 + phase) * 10 * sc * laugh;
    sil(c, [[16 * sc, -246 * sc], [52 * sc, -252 * sc - fl * 0.4], [78 * sc, -228 * sc - fl], [44 * sc, -202 * sc], [18 * sc, -214 * sc]], INK);
    strokePath(c, [[30 * sc, -236 * sc], [62 * sc, -238 * sc - fl * 0.7]], { color: '#ECECE4', width: 3 * sc, alpha: 0.5, seed: 310 + phase, bristles: 5 });
  } else if (variant === 1) { // bun
    traceSmooth(c, [[14 * sc, -254 * sc], [34 * sc, -266 * sc], [48 * sc, -252 * sc], [44 * sc, -236 * sc], [22 * sc, -234 * sc]]); c.fillStyle = INK; c.fill();
    rim(c, [[20 * sc, -259 * sc], [36 * sc, -263 * sc], [46 * sc, -251 * sc]], 2.6 * sc, 0.6, 320 + phase);
  } else if (variant === 2) { // short tousled hair (low uneven top, no horns)
    sil(c, [[-34 * sc, -232 * sc], [-22 * sc, -248 * sc], [-10 * sc, -238 * sc], [2 * sc, -250 * sc], [14 * sc, -240 * sc], [26 * sc, -246 * sc], [34 * sc, -234 * sc], [18 * sc, -222 * sc], [-14 * sc, -220 * sc]], INK);
  } else { // long hair down the back
    sil(c, [[14 * sc, -250 * sc], [38 * sc, -236 * sc], [42 * sc, -180 * sc], [30 * sc, -148 * sc], [18 * sc, -168 * sc], [20 * sc, -214 * sc]], INK);
    rim(c, [[38 * sc, -230 * sc], [40 * sc, -186 * sc], [32 * sc, -156 * sc]], 2.6 * sc, 0.55, 330 + phase);
  }
  // pale rim tracing the left profile + crown (the only "face" light — no features)
  rim(c, [[-38 * sc, -224 * sc], [-41 * sc, -208 * sc], [-50 * sc, -197 * sc], [-46 * sc, -186 * sc], [-50 * sc, -180 * sc], [-42 * sc, -171 * sc], [-29 * sc, -161 * sc]], 3 * sc, 0.8, 340 + phase);
  rim(c, [[-24 * sc, -241 * sc], [2 * sc, -252 * sc], [24 * sc, -242 * sc]], 3 * sc, 0.65, 341 + phase);
  c.restore();
  // slapping arm: wide billowing sleeve from shoulder down-forward to a flat hand ON the desk top (seatY+34)
  c.save();
  const slap = Math.max(0, Math.sin(t * 7.2 + phase + 1.2)) * 7 * sc * laugh;
  sil(c, [[-46 * sc, -142 * sc], [-92 * sc, -88 * sc], [-108 * sc, -6 * sc], [-100 * sc, 22 * sc], [-66 * sc, 28 * sc], [-52 * sc, -40 * sc], [-30 * sc, -104 * sc]], INK);
  c.translate(-88 * sc, 30 * sc + slap * 0.25); c.rotate(Math.sin(t * 7.2 + phase + 1.2) * 0.05 * laugh);
  sil(c, [[-20 * sc, -7 * sc], [22 * sc, -9 * sc], [30 * sc, 2 * sc], [12 * sc, 10 * sc], [-22 * sc, 8 * sc]], INK); // flat palm on desk
  c.restore();
  rim(c, [[-50 * sc, -144 * sc], [-90 * sc, -92 * sc], [-104 * sc, -8 * sc]], 2.8 * sc, 0.55, 350 + phase);
  c.restore();
  // desk drawn over the lower torso: angular top slab + legs + paper
  c.save(); c.translate(x, seatY);
  c.globalAlpha = 0.55; ellipse(c, 0, 58 * sc, 108 * sc, 13 * sc, 'rgba(8,9,10,0.6)', 1); c.globalAlpha = 1;
  sil(c, [[-122 * sc, 32 * sc], [122 * sc, 32 * sc], [112 * sc, 64 * sc], [-112 * sc, 64 * sc]], '#17181A');
  sil(c, [[-104 * sc, 62 * sc], [-82 * sc, 62 * sc], [-80 * sc, 124 * sc], [-102 * sc, 124 * sc]], '#101112');
  sil(c, [[82 * sc, 62 * sc], [104 * sc, 62 * sc], [102 * sc, 124 * sc], [80 * sc, 124 * sc]], '#101112');
  sil(c, [[-84 * sc, 64 * sc], [84 * sc, 64 * sc], [92 * sc, 104 * sc], [-92 * sc, 104 * sc]], '#1B1C1E'); // desk modesty panel
  rim(c, [[-116 * sc, 35 * sc], [116 * sc, 35 * sc]], 3 * sc, 0.6, 360 + phase);
  // pale paper on the desk, fluttering slightly with the laughter
  const flut = Math.sin(t * 5.5 + phase * 2) * 0.05 * laugh;
  rectPaper(c, 18 * sc, 26 * sc, 56 * sc, 38 * sc, -0.08 + flut, 'rgba(238,239,234,0.95)', 0.95);
  c.restore();
}

// ---------- LINH: defiant standing silhouette, shoulder-length bob, profile facing right ----------
function drawLinh(c, t, defiance) {
  const sway = Math.sin(t * 0.9) * 2.2;
  const breathe = Math.sin(t * 1.4) * 1.4;
  c.save(); c.translate(sway, breathe * 0.4);
  // ground shadow stretching right toward the classmates
  ellipse(c, 690, 706, 150, 17, 'rgba(8,9,10,0.55)', 1);
  ellipse(c, 715, 704, 210, 12, 'rgba(8,9,10,0.3)', 1);

  // TEAL RIBBON behind her, whipping left and up in the wind (drawn before the body)
  drawFlowingRibbon(c, 652, 330, t, { length: 480, width: 46, dir: -1, speed: 5.4, amp: 46, seed: 13, color: TEAL, highlight: TEAL_B });
  drawFlowingRibbon(c, 644, 372, t + 0.7, { length: 360, width: 24, dir: -1, speed: 6.4, amp: 34, seed: 29, color: TEAL_D, highlight: TEAL });
  // teal droplets flicking off the ribbon tip
  drawSplatter(c, 200, 290 + Math.sin(t * 5.4) * 30, { radius: 55, count: 9, color: TEAL, alpha: 0.75, seed: 77, dirAngle: Math.PI, spread: 1.5 });

  // legs: front leg stepped forward (right), back leg planted — thick tapered ink masses, pointed shoes
  sil(c, [[656, 548], [702, 552], [726, 626], [736, 692], [700, 698], [684, 630], [668, 582]]); // front leg
  sil(c, [[616, 550], [652, 556], [642, 628], [620, 694], [586, 692], [600, 622], [608, 580]]); // back leg
  sil(c, [[698, 688], [756, 694], [764, 708], [702, 712]]); // front shoe pointing right
  sil(c, [[582, 688], [638, 692], [642, 706], [586, 708]]); // back shoe
  rim(c, [[706, 558], [728, 630], [735, 690]], 3.4, 0.8, 401); // front-leg shin rim

  // skirt: wide pleated angular mass to the knees, wind-torn jagged hem blowing left
  sil(c, [[632, 448], [716, 448], [742, 522], [746, 578], [720, 562], [706, 588], [688, 560], [664, 590], [650, 558], [626, 584], [610, 556], [590, 572], [602, 524]]);
  strokePath(c, [[660, 470], [654, 528], [650, 566]], { color: '#26282B', width: 7, alpha: 0.7, seed: 411, bristles: 6 }); // pleat lines
  strokePath(c, [[688, 468], [692, 526], [688, 564]], { color: '#232527', width: 7, alpha: 0.7, seed: 412, bristles: 6 });
  strokePath(c, [[716, 486], [722, 532], [720, 562]], { color: '#2B2D30', width: 7, alpha: 0.65, seed: 413, bristles: 6 });
  rim(c, [[712, 452], [736, 520], [737, 568]], 3.6, 0.75, 414);

  // torso: angular uniform mass, shoulders squared, chest toward the class (right)
  tracePoly(c, [[636, 462], [642, 356], [664, 322], [706, 314], [724, 348], [726, 462], [700, 478], [662, 478]]);
  c.fillStyle = INK; c.fill();
  strokePath(c, [[668, 340], [664, 420], [666, 468]], { color: '#26282B', width: 8, alpha: 0.75, seed: 421, bristles: 7 });
  strokePath(c, [[700, 336], [706, 420], [704, 466]], { color: '#232527', width: 8, alpha: 0.75, seed: 422, bristles: 7 });
  // pale sailor collar flap on the back (left side) — the one light garment note
  sil(c, [[640, 330], [664, 316], [672, 348], [652, 388], [638, 368]], '#3E4043');
  rim(c, [[642, 332], [662, 320], [670, 346]], 3, 0.8, 423);
  // tiny pale buttons down the front
  c.fillStyle = 'rgba(236,237,231,0.75)';
  for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(716, 368 + i * 32, 3, 0, Math.PI * 2); c.fill(); }
  rim(c, [[706, 314], [724, 348], [726, 462]], 3.8, 0.85, 424);

  // far arm hanging clenched at the back side (left), wide tapered sleeve + fist mass
  sil(c, [[650, 334], [612, 350], [588, 422], [582, 488], [596, 512], [624, 500], [628, 428], [642, 376]]);
  sil(c, [[582, 490], [616, 486], [628, 512], [612, 532], [584, 522]]); // clenched fist
  rim(c, [[616, 354], [594, 424], [588, 486]], 3, 0.55, 431);

  // near arm extended toward the classmates, pointing — wide billowing sleeve (never a tube), animated lift
  const armLift = -14 * defiance + Math.sin(t * 1.6) * 3 - 10; // base raised: hand accuses UP-right, not level
  c.save(); c.translate(706, 346); c.rotate(armLift * 0.008); c.translate(-706, -346);
  sil(c, [[696, 328], [754, 344], [822, 370], [842, 388], [834, 420], [752, 416], [706, 398], [692, 362]]);
  // torn cuff teeth at the wrist
  for (let i = 0; i < 4; i++) {
    const cy0 = 386 + i * 9;
    sil(c, [[834, cy0], [856, cy0 + 6], [836, cy0 + 13]]);
  }
  rim(c, [[704, 336], [762, 352], [828, 374]], 3.6, 0.85, 441);
  strokePath(c, [[720, 390], [786, 404], [828, 408]], { color: '#26282B', width: 8, alpha: 0.7, seed: 442, bristles: 7 });
  // pointing hand: palm mass + extended index, silhouette only
  sil(c, [[836, 380], [864, 382], [876, 398], [866, 422], [840, 424], [830, 402]]);
  sil(c, [[862, 387], [892, 389], [895, 399], [864, 401]]); // short thick index toward class
  sil(c, [[866, 400], [882, 406], [878, 416], [862, 410]]); // thumb bump below the index
  sil(c, [[846, 414], [864, 426], [862, 438], [842, 432]]); // curled fingers
  rim(c, [[840, 383], [864, 385], [874, 396]], 2.6, 0.7, 443);
  rim(c, [[864, 389], [890, 391]], 2.6, 0.8, 444);
  c.restore();

  // neck + head: chin lifted with defiance, ANGULAR bob profile facing right (no oval head)
  const chinLift = -0.045 * defiance + Math.sin(t * 1.1) * 0.012;
  c.save(); c.translate(688, 330); c.rotate(chinLift); c.translate(-688, -330);
  sil(c, [[674, 316], [706, 314], [710, 360], [682, 366], [672, 344]], INK); // neck
  // one angular ink silhouette (polygon, not smoothed): crown, brow, jutting nose, lips, chin/jaw
  // on the right profile edge; jagged shoulder-length bob tips along the back (left) edge
  sil(c, [
    [682, 180], [716, 194], [732, 222], [728, 240], [746, 262], [758, 278], [744, 290],
    [752, 304], [742, 324], [724, 342], [706, 354], [668, 368], [654, 346], [642, 372],
    [628, 348], [614, 370], [606, 338], [616, 320], [602, 326], [606, 264], [616, 216], [640, 192],
  ]);
  // front cheek strand hanging along the profile, tip at the jaw
  sil(c, [[712, 238], [728, 282], [724, 324], [710, 334], [708, 296], [706, 264]]);
  // hair interior strand strokes + wind-blown flyaways at the bob tips (left)
  for (let i = 0; i < 4; i++) {
    const fy = 302 + i * 15;
    const wob = Math.sin(t * 3.2 + i * 1.4) * 6;
    strokePath(c, [[620, fy], [590 - i * 4, fy + 5 + wob * 0.4], [564 - i * 3, fy + 13 + wob]],
      { color: INK, width: 5 - i * 0.4, alpha: 0.95, seed: 451 + i, bristles: 5 });
  }
  strokePath(c, [[642, 208], [630, 278], [634, 336]], { color: '#26282B', width: 7, alpha: 0.75, seed: 461, bristles: 6 });
  strokePath(c, [[666, 196], [654, 264], [658, 332]], { color: '#232527', width: 7, alpha: 0.75, seed: 462, bristles: 6 });
  // white rim-light: crown, profile (brow->nose->lips->chin), bob back edge
  rim(c, [[644, 194], [682, 180], [714, 194], [730, 220]], 3.6, 0.85, 471);
  rim(c, [[730, 240], [746, 262], [756, 277], [745, 289], [750, 303], [741, 322], [724, 340]], 3.4, 0.9, 472);
  rim(c, [[616, 218], [607, 264], [605, 320]], 3, 0.5, 473);
  // defiant eye: ONE short thin pale lid line (no brow dash, no cartoon eye)
  line(c, [[714, 252], [731, 254]], '#ECECE4', 3, 0.75);
  c.restore();

  // teal ribbon knot at the neck over the collar — small vivid anchor where the ribbon emerges
  ellipse(c, 650, 342, 13, 10, TEAL_D, 1, -0.3);
  ellipse(c, 647, 339, 7, 5, TEAL_B, 0.9, -0.3);
  c.restore();
}

// ---------- foreground cropped classmate (back-of-head, near camera, bottom-right) ----------
function drawForegroundHead(c, t, x, y, sc, phase, variant) {
  const bob = Math.sin(t * 6.8 + phase) * 4 * sc;
  c.save(); c.translate(x, y + bob);
  sil(c, [[-190 * sc, 240 * sc], [-170 * sc, -40 * sc], [-90 * sc, -120 * sc], [90 * sc, -124 * sc], [175 * sc, -44 * sc], [195 * sc, 240 * sc]], INK);
  // head mass from behind
  traceSmooth(c, [[-58 * sc, -120 * sc], [-64 * sc, -196 * sc], [-38 * sc, -244 * sc], [16 * sc, -258 * sc], [62 * sc, -238 * sc], [74 * sc, -180 * sc], [58 * sc, -122 * sc], [10 * sc, -104 * sc]]);
  c.fillStyle = INK; c.fill();
  if (variant === 0) { // ponytail whipping up
    const fl = Math.sin(t * 6 + phase) * 14 * sc;
    sil(c, [[40 * sc, -246 * sc], [96 * sc, -268 * sc - fl * 0.5], [130 * sc, -230 * sc - fl], [74 * sc, -196 * sc], [38 * sc, -214 * sc]], INK);
  } else { // short tousled hair (low uneven fringe, not spikes)
    sil(c, [[-52 * sc, -224 * sc], [-38 * sc, -248 * sc], [-22 * sc, -236 * sc], [-6 * sc, -252 * sc], [12 * sc, -238 * sc], [30 * sc, -248 * sc], [46 * sc, -228 * sc], [18 * sc, -216 * sc], [-24 * sc, -214 * sc]], INK);
  }
  rim(c, [[-44 * sc, -240 * sc], [10 * sc, -256 * sc], [58 * sc, -236 * sc]], 4 * sc, 0.8, 500 + phase);
  rim(c, [[64 * sc, -200 * sc], [70 * sc, -150 * sc], [58 * sc, -118 * sc]], 3.4 * sc, 0.6, 501 + phase);
  strokePath(c, [[-20 * sc, -150 * sc], [-28 * sc, -60 * sc], [-22 * sc, 60 * sc]], { color: '#26282B', width: 9 * sc, alpha: 0.6, seed: 510 + phase, bristles: 7 });
  c.restore();
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 5);
  const prog = easeInOutCubic(tt / 5);
  const defiance = ss(0.4, 2.4, tt);
  const laughEnv = (0.45 + 0.55 * ss(0.2, 1.1, tt)) * (0.72 + 0.28 * Math.sin(tt * 1.7));
  const laugh = clamp(laughEnv, 0.25, 1);
  const bleed = clamp(1 - tt / 0.55, 0, 1);
  const FOCUS_X = 820, FOCUS_Y = 390;

  ctx.fillStyle = '#C9CCCE'; ctx.fillRect(0, 0, W, H);
  drawLayerImage(wallLayer, 0.35, prog, FOCUS_X, FOCUS_Y);
  drawLayerImage(floorLayer, 0.62, prog, FOCUS_X, FOCUS_Y);

  // window light shafts slanting down-right across the room + chalk dust in them
  camTransform(0.55, prog, FOCUS_X, FOCUS_Y);
  ctx.save();
  const shaftG = ctx.createLinearGradient(520, 120, 980, 640);
  shaftG.addColorStop(0, 'rgba(250,250,246,0.20)'); shaftG.addColorStop(1, 'rgba(250,250,246,0)');
  ctx.fillStyle = shaftG;
  ctx.beginPath();
  ctx.moveTo(470, 110); ctx.lineTo(720, 110); ctx.lineTo(1080, 660); ctx.lineTo(760, 660); ctx.closePath(); ctx.fill();
  ctx.beginPath();
  ctx.moveTo(740, 110); ctx.lineTo(960, 110); ctx.lineTo(1280, 640); ctx.lineTo(1030, 640); ctx.closePath(); ctx.fill();
  ctx.restore();
  ctx.restore();

  // back row of classmates against the chalkboard (smaller, hazier)
  camTransform(0.78, prog, FOCUS_X, FOCUS_Y);
  ctx.save(); ctx.globalAlpha = 0.88;
  drawClassmate(ctx, tt, 1216, 482, 0.58, 0.7, 1, laugh);
  drawClassmate(ctx, tt, 1436, 474, 0.56, 2.3, 0, laugh);
  drawClassmate(ctx, tt, 1652, 482, 0.58, 4.1, 2, laugh);
  ctx.restore();
  ctx.restore();

  // front row of classmates (larger), desks right of Linh
  camTransform(0.92, prog, FOCUS_X, FOCUS_Y);
  drawClassmate(ctx, tt, 1146, 592, 0.90, 1.4, 3, laugh);
  drawClassmate(ctx, tt, 1368, 584, 0.93, 3.0, 2, laugh);
  drawClassmate(ctx, tt, 1590, 592, 0.90, 5.2, 0, laugh);
  ctx.restore();

  // bright mist bank glowing behind Linh (value separation for the black silhouette)
  camTransform(0.97, prog, FOCUS_X, FOCUS_Y);
  ctx.save(); ctx.globalAlpha = 0.7;
  ctx.drawImage(mistLight, 330, 250, 900, 460);
  ctx.restore();
  ctx.restore();

  // LINH — hero silhouette plane
  camTransform(1.0, prog, FOCUS_X, FOCUS_Y);
  drawLinh(ctx, tt, defiance);
  ctx.restore();

  // fallen papers on the floor between Linh and the desks
  camTransform(1.06, prog, FOCUS_X, FOCUS_Y);
  for (const p of floorPapers) rectPaper(ctx, p.x, p.y, p.w, p.h, p.rot, 'rgba(238,239,234,0.92)', p.a);
  // low drifting floor mist
  for (const m of mistsLow) {
    const x = m.x + Math.sin(tt * 0.2 * m.sp * 0.1 + m.ph) * 80;
    ctx.save(); ctx.globalAlpha = m.a * 0.5 * (0.75 + 0.25 * Math.sin(tt * 0.6 + m.ph));
    ctx.drawImage(mistLight, x - m.w / 2, m.y - 50, m.w, m.w * 0.3);
    ctx.restore();
  }
  ctx.restore();

  // foreground cropped heads framing the bottom corners (near camera)
  camTransform(1.28, prog, FOCUS_X, FOCUS_Y);
  drawForegroundHead(ctx, tt, 1846, 792, 1.05, 2.0, 0);
  // near desk edge sweeping in from bottom-right
  sil(ctx, [[1360, 880], [1520, 812], [1980, 838], [1980, 880]]);
  rim(ctx, [[1450, 836], [1700, 822], [1980, 840]], 4, 0.65, 601);
  ctx.restore();
  camTransform(1.22, prog, FOCUS_X, FOCUS_Y);
  drawForegroundHead(ctx, tt, 84, 806, 0.95, 4.4, 1);
  ctx.restore();

  // chalk-dust motes drifting in the window light (dark on pale, a few teal sparkles off the ribbon)
  ctx.save();
  for (const m of dustMotes) {
    const x = m.x + Math.sin(tt * m.sp + m.ph) * 24 + tt * 5;
    const y = m.y + Math.sin(tt * m.sp * 0.7 + m.ph * 2) * 16;
    ctx.globalAlpha = 0.3 + 0.35 * (0.5 + 0.5 * Math.sin(tt * 2 + m.ph));
    ctx.fillStyle = '#3A3C3F';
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

  drawInkVignette(ctx, W, H, 0.36);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.15;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();

  // brush calligraphy card in the clean negative space, top-left: dark ink 'Linh' + teal seal BESIDE the word
  // (custom offset: the engine seal would stamp over the 'h' of a one-word card)
  {
    const p = ss(1.9, 2.9, tt);
    if (p > 0.01) {
      const slideY = (1 - p) * 18;
      ctx.save(); ctx.globalAlpha = p;
      ctx.translate(236, 198 + slideY);
      ctx.font = 'italic 700 108px Georgia, "Times New Roman", serif';
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.shadowColor = 'rgba(250,250,246,0.5)'; ctx.shadowBlur = 14;
      ctx.fillStyle = '#151619';
      ctx.fillText('Linh', 0, 0);
      ctx.shadowBlur = 0;
      // teal seal stamp clear of the letterforms, right of the word
      const sp = ss(0.35, 1, p);
      if (sp > 0.01) {
        ctx.save(); ctx.globalAlpha = sp * 0.94;
        ctx.fillStyle = TEAL; ctx.fillRect(128, -26, 24, 52);
        ctx.strokeStyle = 'rgba(255,255,255,0.45)'; ctx.lineWidth = 1.2; ctx.strokeRect(130, -24, 20, 48);
        ctx.fillStyle = '#f4f4f2'; ctx.font = '700 9px Georgia, serif'; ctx.textAlign = 'center';
        'TƯỞNG'.split('').forEach((ch, ci) => ctx.fillText(ch, 140, -14 + ci * 9.5));
        ctx.restore();
      }
      ctx.restore();
    }
  }
};

window.renderAt(0);
window.SHOT_READY = true;
