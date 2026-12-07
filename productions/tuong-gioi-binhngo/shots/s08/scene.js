// bn-s08 "Mở Cũi Trên Xe Tiền" — Bình Ngô thủy mặc, 1920x824, 6.0s, 24fps.
// 0-2.0s: extreme close-up insert — Linh's hand turns an iron key in a heavy cage padlock,
//         teal ribbon streaking past; sharp push-in. 2.0s HARD CUT ->
// 2.0-6.0s: lateral tracking pan, misty bamboo forest. Bearded prisoner whips sweeping
//         black-iron chains into crimson-splashed guards / Vàng Đen bandits beside the
//         wooden money cart, under red torch splatter.
// Value key (Pilot s01 lesson): pale silver-mist sky #B8BCBE-#E6E7E4, pitch-black #0B0C0D
// sumi-e silhouettes with thin white rim-light. NO cartoon faces/eyes/tube arms.
// Accents ONLY: Teal #10B090 (ribbon) + Crimson #8B1212/#C21E1E (torch/action splatter).
// Deterministic: everything seeded at init (mulberry32); renderAt(t) is a pure function of t.
import {
  PALETTE, mulberry32, clamp, lerp, easeInOutCubic, easeOutCubic,
  createPaperTexture, drawInkWash, drawDryBrush, drawSplatter,
  drawFlowingRibbon, drawCalligraphyCard, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const CRIMSON = '#8B1212', CRIMSON_B = '#C21E1E', CRIMSON_D = '#4A0808';
const INK = '#0B0C0D';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const gauss = (x, c, w) => Math.exp(-Math.pow((x - c) / w, 2));

// ---------- generic path helpers (from Pilot s01) ----------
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
function line(c, pts, color, width, alpha = 1) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.stroke(); c.restore();
}
function ellipse(c, x, y, rx, ry, fill, alpha = 1, rot = 0) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill(); c.restore();
}
function roundRectPath(c, x, y, w, h, r) {
  c.beginPath();
  c.moveTo(x + r, y); c.lineTo(x + w - r, y); c.quadraticCurveTo(x + w, y, x + w, y + r);
  c.lineTo(x + w, y + h - r); c.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  c.lineTo(x + r, y + h); c.quadraticCurveTo(x, y + h, x, y + h - r);
  c.lineTo(x, y + r); c.quadraticCurveTo(x, y, x + r, y); c.closePath();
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
const mistLight = makePuffSprite(640, 220, 'rgba(244,245,242,0.20)', 181);
const mistDark = makePuffSprite(640, 220, 'rgba(16,17,19,0.20)', 187, true);
const smokeDark = makePuffSprite(300, 300, 'rgba(12,13,14,0.22)', 191, true);
const crimsonWash = makePuffSprite(420, 420, 'rgba(139,18,18,0.30)', 193, true);
const paperTex = createPaperTexture(W, H, 101);

// ---------- precomputed deterministic detail ----------
function bambooLayer(seed, count, x0, x1, wMin, wMax, leafTop) {
  const rng = mulberry32(seed);
  const out = [];
  for (let i = 0; i < count; i++) {
    const x = x0 + rng() * (x1 - x0);
    const wdt = wMin + rng() * (wMax - wMin);
    const lean = (rng() - 0.5) * 70;
    const topY = -40 - rng() * 130;
    const leaves = [];
    const nl = 3 + Math.floor(rng() * 4);
    for (let j = 0; j < nl; j++) leaves.push({ u: 0.06 + rng() * 0.3, ang: (rng() - 0.5) * 1.5, len: 60 + rng() * 130, dir: rng() > 0.5 ? 1 : -1 });
    out.push({ x, w: wdt, lean, topY, leaves, ph: rng() * 7, seg0: rng() * 60 });
  }
  void leafTop;
  return out;
}
const bambooFar = bambooLayer(201, 30, -500, 2600, 10, 20);
const bambooMid = bambooLayer(211, 20, -500, 2600, 20, 34);
const bambooNear = bambooLayer(221, 5, -500, 2600, 17, 29);
const mists = [], motes = [], groundtufts = [];
{
  const rng = mulberry32(231);
  for (let i = 0; i < 10; i++) mists.push({ x: rng() * 2400 - 200, y: 430 + rng() * 260, w: 430 + rng() * 430, a: 0.35 + rng() * 0.35, sp: 5 + rng() * 9, ph: rng() * 7, dark: rng() > 0.66 });
  for (let i = 0; i < 44; i++) motes.push({ x: rng() * W, y: 120 + rng() * 560, r: 0.8 + rng() * 2.0, ph: rng() * 7, sp: 0.5 + rng() * 1.4, crim: rng() > 0.82 });
  for (let i = 0; i < 60; i++) groundtufts.push({ x: -400 + rng() * 2800, y: 688 + rng() * 110, h: 14 + rng() * 30, lean: (rng() - 0.5) * 26, seed: 240 + i });
}
// crimson slash bursts per enemy hit (ragged rays from the impact point)
function makeSlashes(cx, cy, seed, n = 8) {
  const rng = mulberry32(seed);
  const out = [];
  for (let i = 0; i < n; i++) {
    const a0 = rng() * Math.PI * 2;
    let a = a0, x = cx + Math.cos(a) * 20, y = cy + Math.sin(a) * 20;
    const pts = [[x, y]];
    const steps = 3;
    for (let s = 0; s < steps; s++) {
      a += (rng() - 0.5) * 0.7;
      const len = 26 + rng() * 40;
      x += Math.cos(a) * len; y += Math.sin(a) * len * 0.85;
      pts.push([x, y]);
    }
    out.push({ pts, w: 6 + rng() * 8, color: i % 3 === 0 ? '#101112' : (i % 2 ? CRIMSON_B : CRIMSON), seed: seed * 10 + i });
  }
  return out;
}
// slash bursts in each fighter's LOCAL space (around the chest at (0,-290) in the 400-unit
// frame), drawn inside drawFighter's transform so they stay glued to the body as it falls.
const hitBursts = [
  makeSlashes(0, -290, 301), makeSlashes(0, -290, 311),
  makeSlashes(0, -290, 321), makeSlashes(0, -290, 331),
];

// ---------- shared pale sky ----------
function drawSky(c, t) {
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#B8BCBE'); g.addColorStop(0.45, '#CDCFCC');
  g.addColorStop(0.78, '#DEDFDA'); g.addColorStop(1, '#E6E7E4');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  drawInkWash(c, 420, 90, 640, 140, 'rgba(42,44,47,0.34)', 401, 9);
  drawInkWash(c, 1400, 70, 720, 150, 'rgba(42,44,47,0.32)', 402, 9);
  drawInkWash(c, 950, 170, 560, 100, 'rgba(52,54,57,0.22)', 403, 8);
  // bright mist glow low behind the action
  const drift = Math.sin(t * 0.4) * 20;
  drawInkWash(c, 1000 + drift, 540, 820, 210, 'rgba(247,248,244,0.32)', 404, 9);
}

// ---------- PART 1: insert — hand turning the iron key in the cage padlock ----------
function drawInsert(c, t) {
  const push = easeInOutCubic(clamp(t / 2, 0, 1));
  const scale = 1 + 0.16 * push;
  drawSky(c, t);
  c.save();
  c.translate(W / 2, H / 2); c.scale(scale, scale); c.translate(-W / 2, -H / 2);
  c.translate(-60 * push, -10 * push);

  // wooden cart planks behind the cage door (monochrome grey wood, close up)
  const plank = (y, hgt, tone) => {
    c.fillStyle = tone; c.fillRect(-300, y, 2600, hgt);
    c.fillStyle = 'rgba(10,11,12,0.55)'; c.fillRect(-300, y + hgt - 4, 2600, 4);
    const rng = mulberry32(500 + y);
    for (let i = 0; i < 26; i++) {
      const gy = y + rng() * hgt, gx = rng() * 2400 - 200;
      c.strokeStyle = `rgba(20,21,22,${0.10 + rng() * 0.16})`; c.lineWidth = 1.5 + rng() * 2;
      c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx + 120 + rng() * 260, gy + (rng() - 0.5) * 8); c.stroke();
    }
  };
  plank(120, 190, '#ACAEAB'); plank(310, 190, '#9FA19E'); plank(500, 210, '#AEB0AB'); plank(710, 200, '#949693');
  // pale mist glow behind the padlock so the black lock/hand pop off the planks
  drawInkWash(c, 960, 430, 540, 320, 'rgba(243,244,240,0.40)', 505, 8);
  // heavy diagonal iron cage bars crossing the whole insert
  c.save(); c.translate(960, 412); c.rotate(-0.16);
  for (const bx of [-920, -560, -220, 140, 500, 840]) {
    c.fillStyle = '#131416'; c.fillRect(bx - 20, -640, 40, 1280);
    c.fillStyle = 'rgba(236,237,231,0.5)'; c.fillRect(bx - 20, -640, 7, 1280);
    c.fillStyle = 'rgba(0,0,0,0.4)'; c.fillRect(bx + 10, -640, 10, 1280);
  }
  c.restore();

  const LX = 955, LY = 388;              // padlock body top-left centre area
  const unlock = ss(1.62, 1.86, t);      // shackle springs at the end of the turn
  // shackle: thick iron arc; right leg lifts/rotates out once unlocked
  c.save();
  c.lineCap = 'round';
  c.strokeStyle = '#17181A'; c.lineWidth = 52;
  c.beginPath(); c.arc(LX, LY + 120, 168, Math.PI, lerp(Math.PI * 2, Math.PI * 1.74, unlock)); c.stroke();
  c.strokeStyle = 'rgba(236,237,231,0.55)'; c.lineWidth = 9;
  c.beginPath(); c.arc(LX, LY + 120, 168, Math.PI * 1.12, Math.PI * 1.72); c.stroke();
  if (unlock > 0.01) {
    c.save(); c.translate(LX + 168, LY + 120); c.rotate(-0.55 * unlock); c.translate(-168, -120);
    c.strokeStyle = '#101112'; c.lineWidth = 50;
    c.beginPath(); c.moveTo(LX + 168, LY + 120); c.lineTo(LX + 168, LY + 190); c.stroke();
    c.restore();
  }
  c.restore();
  // padlock body: angular iron mass with pale rim top-left
  const bodyG = c.createLinearGradient(LX - 210, LY, LX + 210, LY + 330);
  bodyG.addColorStop(0, '#7A7E82'); bodyG.addColorStop(0.45, '#3A3D40'); bodyG.addColorStop(1, '#17181A');
  roundRectPath(c, LX - 215, LY + 105, 430, 325, 34);
  c.fillStyle = bodyG; c.fill();
  c.strokeStyle = '#0A0B0C'; c.lineWidth = 5; c.stroke();
  roundRectPath(c, LX - 215, LY + 105, 430, 325, 34);
  c.save(); c.clip();
  const rngB = mulberry32(601);
  for (let i = 0; i < 60; i++) {
    const gx = LX - 210 + rngB() * 420, gy = LY + 110 + rngB() * 320;
    c.strokeStyle = rngB() > 0.5 ? `rgba(230,231,226,${0.05 + rngB() * 0.10})` : `rgba(5,6,7,${0.15 + rngB() * 0.2})`;
    c.lineWidth = 1.5 + rngB() * 3;
    c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx + (rngB() - 0.5) * 90, gy + 20 + rngB() * 60); c.stroke();
  }
  c.restore();
  rim(c, [[LX - 205, LY + 130], [LX - 120, LY + 108], [LX + 60, LY + 106]], 4, 0.7, 611);
  // rivets + keyhole plate
  for (const [rx, ry] of [[LX - 160, LY + 165], [LX + 160, LY + 165], [LX - 160, LY + 375], [LX + 160, LY + 375]]) {
    ellipse(c, rx, ry, 15, 15, '#4B4E52'); ellipse(c, rx, ry, 7, 7, '#0B0C0D');
  }
  const keyTurn = ss(0.55, 1.75, t);
  const keyAngle = lerp(-0.42, 0.78, easeInOutCubic(keyTurn));
  const PX = LX + 6, PY = LY + 250;      // key pivot at the keyhole
  ellipse(c, PX, PY, 74, 74, '#2E3033'); ellipse(c, PX, PY, 60, 60, '#17181A');
  ellipse(c, PX, PY, 26, 26, '#050606');

  // ---- KEY + HAND as one rigid group rotating about the keyhole ----
  c.save();
  c.translate(PX, PY); c.rotate(keyAngle); c.translate(-PX, -PY);
  // key shaft from bow (upper right) to the keyhole, plus teeth near the pivot
  line(c, [[PX + 250, PY - 185], [PX + 20, PY - 8]], '#0B0C0D', 34);
  line(c, [[PX + 250, PY - 185], [PX + 20, PY - 8]], 'rgba(220,221,216,0.6)', 7);
  sil(c, [[PX + 34, PY + 6], [PX + 74, PY + 34], [PX + 40, PY + 52], [PX + 6, PY + 26]], '#0B0C0D');
  sil(c, [[PX + 66, PY + 26], [PX + 104, PY + 58], [PX + 66, PY + 74], [PX + 34, PY + 44]], '#0B0C0D');
  // key bow: iron ring the fingers grip
  c.save();
  c.translate(PX + 286, PY - 215); c.rotate(0.7);
  c.strokeStyle = '#0B0C0D'; c.lineWidth = 34;
  c.beginPath(); c.ellipse(0, 0, 94, 70, 0, 0, Math.PI * 2); c.stroke();
  c.strokeStyle = 'rgba(220,221,216,0.7)'; c.lineWidth = 8;
  c.beginPath(); c.ellipse(0, 0, 94, 70, 0, Math.PI * 1.05, Math.PI * 1.65); c.stroke();
  c.restore();
  // forearm streaming in from the right edge (sleeve mass, torn cuff near the wrist)
  sil(c, [[PX + 340, PY - 282], [PX + 980, PY - 382], [PX + 1000, PY - 272], [PX + 440, PY - 142], [PX + 366, PY - 192]]);
  rim(c, [[PX + 356, PY - 252], [PX + 640, PY - 322], [PX + 920, PY - 362]], 4.5, 0.7, 621);
  sil(c, [[PX + 322, PY - 248], [PX + 396, PY - 292], [PX + 432, PY - 204], [PX + 392, PY - 126], [PX + 326, PY - 168]]);
  // hand: palm mass over the bow + four curled fingers + thumb (angular silhouette, rim-lit knuckles)
  const HX = PX + 286, HY = PY - 215;
  sil(c, [[HX - 66, HY - 66], [HX + 34, HY - 92], [HX + 88, HY - 38], [HX + 74, HY + 40], [HX - 4, HY + 72], [HX - 68, HY + 36]]);
  // curled fingers wrapped over the bow: pale separation arcs down the fist front + knuckle bumps
  for (let i = 0; i < 4; i++) {
    const fx = HX - 44 + i * 30;
    ellipse(c, fx + 8, HY - 62 + Math.abs(i - 1.5) * 7, 15, 12, INK);
    rim(c, [[fx + 14, HY - 52], [fx + 22, HY - 8], [fx + 16, HY + 34]], 3.2, 0.85, 631 + i);
  }
  // thumb pressing the near side of the bow
  sil(c, [[HX + 52, HY + 30], [HX + 92, HY + 6], [HX + 104, HY + 44], [HX + 76, HY + 84], [HX + 42, HY + 66]]);
  rim(c, [[HX + 58, HY + 34], [HX + 88, HY + 14], [HX + 98, HY + 40]], 3, 0.7, 641);
  rim(c, [[HX - 56, HY - 50], [HX - 4, HY - 76], [HX + 44, HY - 72]], 3.5, 0.8, 642);
  c.restore(); // key+hand group

  // unlock click: small teal glint splash + ink burst at the keyhole
  if (unlock > 0.02) {
    drawSplatter(c, PX, PY - 40, { radius: 110 * unlock, count: Math.floor(22 * unlock), color: PALETTE.teal, alpha: 0.9 * unlock, seed: 651 });
    drawSplatter(c, PX, PY, { radius: 90 * unlock, count: Math.floor(16 * unlock), color: '#101112', alpha: 0.8 * unlock, seed: 652 });
    rim(c, [[LX - 60, LY + 108], [LX + 90, LY + 106]], 5, unlock * 0.9, 653);
  }
  c.restore(); // push-in transform

  // teal ribbon streaking past (screen space, trails behind its moving anchor)
  const ribX = lerp(330, 2250, ss(0.1, 1.95, t));
  drawFlowingRibbon(ctx, ribX, 205, t, { length: 560, width: 30, dir: -1, speed: 5.2, amp: 26, seed: 661 });
  drawFlowingRibbon(ctx, ribX - 320, 660, t, { length: 380, width: 18, dir: -1, speed: 6.0, amp: 18, seed: 662 });
  // speed streaks of pale/dark ink past the padlock
  const rngS = mulberry32(663);
  for (let i = 0; i < 12; i++) {
    const sy = 90 + rngS() * 640;
    const sx = ((rngS() * 2400 + t * 620 * (0.6 + rngS() * 0.7)) % 2400) - 240;
    line(c, [[sx, sy], [sx + 90 + rngS() * 130, sy + (rngS() - 0.5) * 14]], i % 2 ? 'rgba(20,21,22,0.35)' : 'rgba(240,241,237,0.5)', 2.5 + rngS() * 3);
  }
}

// ---------- PART 2: battle beside the money cart in the bamboo forest ----------
function drawBamboo(c, stalks, panOff, color, edgeColor, swayT) {
  for (const s of stalks) {
    const x = s.x - panOff + Math.sin(swayT * 0.9 + s.ph) * 4;
    if (x < -260 || x > W + 260) continue;
    const topX = x + s.lean;
    c.fillStyle = color;
    c.beginPath();
    c.moveTo(x - s.w / 2, H + 40); c.lineTo(topX - s.w * 0.32, s.topY);
    c.lineTo(topX + s.w * 0.32, s.topY); c.lineTo(x + s.w / 2, H + 40); c.closePath(); c.fill();
    // pale edge (mist light catching one side)
    c.fillStyle = edgeColor;
    c.beginPath();
    c.moveTo(x + s.w * 0.18, H + 40); c.lineTo(topX + s.w * 0.1, s.topY + 60);
    c.lineTo(topX + s.w * 0.34, s.topY + 60); c.lineTo(x + s.w * 0.5, H + 40); c.closePath(); c.fill();
    // segment nodes
    c.fillStyle = 'rgba(10,11,12,0.35)';
    for (let y = H - 60 - (s.seg0 % 70); y > s.topY + 90; y -= 92 + (s.seg0 % 30)) {
      const u = (y - s.topY) / (H + 40 - s.topY);
      const nx = lerp(topX, x, u);
      c.fillRect(nx - s.w * 0.36, y, s.w * 0.72, 5);
    }
    // leaf clusters near the top: angular blades streaming sideways
    for (const lf of s.leaves) {
      const ly = lerp(s.topY, H, lf.u * 0.4);
      const lx = lerp(topX, x, lf.u * 0.4);
      const llen = lf.len * (0.45 + s.w * 0.035);
      const ex = lx + lf.dir * llen, ey = ly + Math.sin(lf.ang) * llen * 0.5 + 22;
      sil(c, [[lx, ly], [ex, ey - 12], [ex + lf.dir * 16, ey + 2], [lx + lf.dir * 26, ly + 12]], color);
    }
  }
}

function drawTorch(c, x, y, t, seed, flip = 1, groundY = 742) {
  // pole planted in the ground + wrapped head, crimson flame as jagged tongues + splatter
  line(c, [[x + flip * 8, y + 36], [x - flip * 6, groundY + 24]], '#131416', 13);
  line(c, [[x + flip * 8, y + 36], [x - flip * 6, groundY + 24]], 'rgba(236,237,231,0.3)', 3);
  sil(c, [[x - 20, y + 34], [x + 34, y + 26], [x + 30, y + 66], [x - 16, y + 72]], '#1B1C1E');
  const fl = 0.82 + 0.18 * Math.sin(t * 9 + seed) + 0.1 * Math.sin(t * 23 + seed * 2);
  c.save(); c.globalAlpha = 0.30 * fl;
  c.drawImage(crimsonWash, x - 150, y - 150, 300, 300);
  c.restore();
  const fx = x + flip * 10, fy = y - 18;
  sil(c, [[fx - 17, fy + 44], [fx - 11, fy - 8 * fl], [fx - 2, fy - 52 * fl], [fx + 5, fy - 16 * fl], [fx + 11, fy - 72 * fl], [fx + 16, fy - 12 * fl], [fx + 19, fy + 40], [fx + 3, fy + 56]], CRIMSON);
  sil(c, [[fx - 26, fy + 42], [fx - 22, fy + 2], [fx - 14, fy - 26 * fl], [fx - 8, fy + 6], [fx - 10, fy + 42]], CRIMSON);
  sil(c, [[fx + 16, fy + 42], [fx + 22, fy + 8], [fx + 30, fy - 20 * fl], [fx + 33, fy + 20], [fx + 26, fy + 44]], CRIMSON_B);
  sil(c, [[fx - 8, fy + 40], [fx - 1, fy - 8 * fl], [fx + 5, fy - 34 * fl], [fx + 10, fy + 6], [fx + 6, fy + 40]], CRIMSON_B);
  drawSplatter(c, fx, fy - 30, { radius: 85 * fl, count: 22, color: CRIMSON_B, alpha: 0.75 * fl, seed });
  drawSplatter(c, fx, fy - 10, { radius: 55 * fl, count: 14, color: CRIMSON, alpha: 0.8 * fl, seed: seed + 1 });
  // sparks drifting up
  const rng = mulberry32(seed + 7);
  for (let i = 0; i < 7; i++) {
    const life = ((t * (0.5 + rng() * 0.5) + rng()) % 1);
    const sx = fx + (rng() - 0.5) * 30 + life * flip * 34, sy = fy - 50 - life * 150;
    ellipse(c, sx, sy, 3 - life * 1.6, 2.2 - life, CRIMSON_B, 0.85 * (1 - life));
  }
}

function drawCart(c, x, baseY, t, doorOpen) {
  c.save(); c.translate(x, baseY);
  // big spoked wheels
  const wheel = (wx, r) => {
    ellipse(c, wx, -r, r, r, '#17181A');
    ellipse(c, wx, -r, r * 0.78, r * 0.78, '#5A5C5F');
    ellipse(c, wx, -r, r * 0.62, r * 0.62, '#232527');
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2 + 0.2;
      line(c, [[wx, -r], [wx + Math.cos(a) * r * 0.6, -r + Math.sin(a) * r * 0.6]], '#101112', 9);
    }
    ellipse(c, wx, -r, r * 0.16, r * 0.16, '#8B8E91'); ellipse(c, wx, -r, r * 0.08, r * 0.08, '#101112');
    c.strokeStyle = 'rgba(236,237,231,0.4)'; c.lineWidth = 5;
    c.beginPath(); c.arc(wx, -r, r * 0.96, Math.PI * 1.05, Math.PI * 1.55); c.stroke();
  };
  wheel(-300, 128); wheel(310, 128);
  // shafts trailing left, broken
  line(c, [[-380, -190], [-620, -120]], '#131416', 16);
  line(c, [[-380, -150], [-600, -60]], '#131416', 14);
  // plank body (monochrome grey wood)
  const bodyG = c.createLinearGradient(0, -330, 0, -140);
  bodyG.addColorStop(0, '#55575A'); bodyG.addColorStop(0.5, '#3A3C3F'); bodyG.addColorStop(1, '#222426');
  sil(c, [[-430, -320], [430, -320], [400, -150], [-400, -150]], '#222426');
  roundRectPath(c, -432, -322, 864, 176, 10);
  c.fillStyle = bodyG; c.fill(); c.strokeStyle = '#0B0C0D'; c.lineWidth = 5; c.stroke();
  for (let i = 0; i < 4; i++) {
    const py = -292 + i * 42;
    c.fillStyle = 'rgba(8,9,10,0.6)'; c.fillRect(-426, py, 852, 5);
    c.fillStyle = 'rgba(236,237,231,0.16)'; c.fillRect(-426, py - 4, 852, 3);
  }
  const rngP = mulberry32(701);
  for (let i = 0; i < 40; i++) {
    const gx = -410 + rngP() * 820, gy = -315 + rngP() * 160;
    c.strokeStyle = `rgba(10,11,12,${0.12 + rngP() * 0.18})`; c.lineWidth = 1.6 + rngP() * 2;
    c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx + 40 + rngP() * 110, gy + (rngP() - 0.5) * 7); c.stroke();
  }
  // iron bands + rivets
  for (const bx of [-300, 0, 300]) {
    c.fillStyle = '#141518'; c.fillRect(bx - 12, -322, 24, 176);
    ellipse(c, bx, -300, 6, 6, '#9A9D9F'); ellipse(c, bx, -230, 6, 6, '#9A9D9F'); ellipse(c, bx, -165, 6, 6, '#9A9D9F');
  }
  // money sacks bulging over the body rim (pale grey on the dark planks)
  const sack = (sx, sy, r, seed) => {
    c.save(); c.translate(sx, sy);
    sil(c, [[-r * 0.85, r * 0.7], [-r * 0.95, -r * 0.2], [-r * 0.4, -r * 0.85], [0, -r * 1.12], [r * 0.42, -r * 0.85], [r * 0.95, -r * 0.15], [r * 0.85, r * 0.7], [r * 0.3, r * 0.95], [-r * 0.3, r * 0.95]], '#A9AAA4');
    const rng = mulberry32(seed);
    for (let i = 0; i < 9; i++) {
      const gx = (rng() - 0.5) * r * 1.4, gy = (rng() - 0.5) * r * 1.2;
      c.strokeStyle = `rgba(28,29,31,${0.28 + rng() * 0.25})`; c.lineWidth = 2.4;
      c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx + (rng() - 0.5) * 40, gy + 24 + rng() * 40); c.stroke();
    }
    sil(c, [[-r * 0.8, r * 0.55], [r * 0.8, r * 0.55], [r * 0.55, r * 0.92], [-r * 0.55, r * 0.92]], 'rgba(40,41,43,0.35)');
    sil(c, [[-r * 0.3, -r * 0.82], [r * 0.3, -r * 0.82], [r * 0.22, -r * 0.62], [-r * 0.22, -r * 0.62]], '#232527');
    sil(c, [[-r * 0.18, -r * 0.86], [0, -r * 1.18], [r * 0.2, -r * 0.86]], '#8F908A');
    c.restore();
  };
  sack(-270, -336, 74, 711); sack(-70, -352, 82, 712); sack(140, -340, 78, 713); sack(320, -328, 64, 714);
  // spilled pale coins at the body foot
  const rngC = mulberry32(715);
  for (let i = 0; i < 22; i++) {
    const cxp = -380 + rngC() * 780, cyp = -140 + rngC() * 26;
    ellipse(c, cxp, cyp, 9 + rngC() * 7, 5 + rngC() * 4, '#C9CAC4', 0.75, rngC() * 0.6);
  }
  // cage on top-rear of the cart: bars + swung-open door (the opened cage)
  const cx0 = -330, cy0 = -548, cw = 272, chh = 196;
  c.fillStyle = 'rgba(14,15,16,0.92)';
  for (let bx = cx0; bx <= cx0 + cw; bx += 45) c.fillRect(bx - 5, cy0, 11, chh);
  c.fillRect(cx0 - 12, cy0 - 12, cw + 24, 19); c.fillRect(cx0 - 12, cy0 + chh - 7, cw + 24, 17);
  c.fillStyle = 'rgba(236,237,231,0.4)'; c.fillRect(cx0 - 12, cy0 - 12, cw + 24, 5);
  // open door swung outward to the right, padlock dangling open
  c.save(); c.translate(cx0 + cw, cy0 + 12); c.rotate(0.8 + 0.1 * Math.sin(t * 2.1));
  c.fillStyle = '#101112';
  for (let bx = 0; bx <= 118; bx += 44) c.fillRect(bx - 5, 0, 11, chh - 16);
  c.fillRect(-9, -7, 136, 16); c.fillRect(-9, chh - 24, 136, 16);
  c.restore();
  // dangling open padlock on the cage edge
  c.save(); c.translate(cx0 + cw + 8, cy0 + 120 + Math.sin(t * 2.4) * 4); c.rotate(0.3 + Math.sin(t * 2.4) * 0.08);
  c.strokeStyle = '#101112'; c.lineWidth = 13;
  c.beginPath(); c.arc(24, 0, 26, Math.PI, Math.PI * 2); c.stroke();
  roundRectPath(c, -24, -4, 72, 60, 10); c.fillStyle = '#1B1C1E'; c.fill(); c.strokeStyle = '#0A0B0C'; c.lineWidth = 4; c.stroke();
  ellipse(c, 12, 22, 7, 10, '#C9CAC4');
  c.restore();
  c.restore();
}

// angular sumi-e fighter silhouette (guard/bandit). fall: 0 upright -> 1 knocked flat.
function drawFighter(c, x, baseY, hgt, flip, fall, seed, kind, burstSlashes = null) {
  c.save(); c.translate(x, baseY); c.rotate(flip * fall * 0.48); c.scale(flip * (hgt / 400), hgt / 400);
  c.translate(fall * flip * -18, fall * 14);
  const flail = fall * 60;
  // weapon arm + spear/sword
  if (kind === 'spear') {
    line(c, [[30, -250], [150, -330 - flail * 0.4]], INK, 22);
    line(c, [[150, -330 - flail * 0.4], [230, -430 - flail * 0.5]], '#2A2C2E', 7);
    sil(c, [[228, -428 - flail * 0.5], [252, -486 - flail * 0.55], [262, -420 - flail * 0.5], [240, -408 - flail * 0.5]], '#83868A');
  } else {
    line(c, [[30, -250], [130, -300 - flail * 0.35]], INK, 24);
    sil(c, [[126, -296 - flail * 0.35], [240, -380 - flail * 0.4], [258, -366 - flail * 0.4], [150, -268 - flail * 0.3]], '#83868A');
    sil(c, [[126, -296 - flail * 0.35], [240, -380 - flail * 0.4], [246, -372 - flail * 0.4], [142, -282 - flail * 0.32]], '#C9CCCD');
  }
  // legs braced / collapsing
  sil(c, [[-52, 0], [-34, -150], [-6, -205], [26, -150], [44, 0], [16, -8], [-16, -6]]);
  sil(c, [[8, -205], [58, -160], [88 - flail * 0.3, -40 - flail * 0.4], [96 - flail * 0.3, -6], [58, -18], [28, -120]]);
  // torso cloak mass, torn hem
  sil(c, [[-66, -205], [-72, -330], [-38, -392], [34, -398], [72, -340], [66, -205], [38, -222], [10, -198], [-22, -224], [-48, -200]]);
  strokePath(c, [[-38, -330], [-30, -250], [-36, -210]], { color: '#2A2C2E', width: 8, alpha: 0.7, seed: seed + 1, bristles: 6 });
  strokePath(c, [[36, -340], [44, -260], [38, -212]], { color: '#242628', width: 8, alpha: 0.7, seed: seed + 2, bristles: 6 });
  rim(c, [[-66, -320], [-72, -210]], 3.4, 0.55, seed + 3);
  // far arm flung out when hit
  line(c, [[-30, -300], [-95 - flail * 0.5, -250 + flail * 0.7]], INK, 21);
  // head: helmet (guard) or headwrap+band (bandit) — pure silhouette profile facing +x(flip)
  sil(c, [[-26, -392], [-18, -452], [16, -466], [40, -434], [44, -400], [20, -382], [-14, -382]]);
  if (kind === 'spear') {
    sil(c, [[-34, -440], [4, -482], [46, -462], [54, -434], [10, -444], [-28, -430]]);
    rim(c, [[-32, -438], [4, -470], [46, -452]], 3, 0.7, seed + 4);
  } else {
    sil(c, [[-34, -448], [2, -466], [44, -448], [40, -428], [0, -436], [-32, -430]]);
    sil(c, [[-30, -436], [-58, -398], [-52, -384], [-26, -408]]);
    rim(c, [[-30, -444], [6, -460], [40, -444]], 3, 0.65, seed + 4);
  }
  // profile nose/brow jut (facing the prisoner)
  sil(c, [[38, -430], [58, -412], [46, -404]]);
  rim(c, [[34, -438], [50, -420], [44, -406]], 2.6, 0.7, seed + 5);
  // crimson chest splash (local space: stays on the torso as the fighter falls)
  if (fall > 0.02 && burstSlashes) {
    c.save(); c.globalAlpha = 0.45 * fall;
    c.drawImage(crimsonWash, -95, -380, 190, 190);
    c.restore();
    drawSplatter(c, 0, -288, { radius: 105 * fall, count: Math.floor(36 * fall), color: CRIMSON, alpha: 0.92, seed: seed * 3 });
    drawSplatter(c, 0, -288, { radius: 64 * fall, count: Math.floor(20 * fall), color: CRIMSON_B, alpha: 0.9, seed: seed * 3 + 1 });
    const local = clamp(fall * 1.5, 0, 1);
    for (const s of burstSlashes) {
      const seg = s.pts.slice(0, Math.max(2, Math.floor(s.pts.length * local)));
      strokePath(c, seg, { color: s.color, width: s.w, alpha: 0.9 * local, seed: s.seed, bristles: 7 });
    }
  }
  c.restore();
}

// the bearded prisoner: heroic angular silhouette facing right, both arms whipping chains.
function prisonerHands(t) {
  // deterministic whip cycle: two sweeps per chain, phase-offset
  const w1 = Math.sin((t - 2.0) * 5.2);
  const w2 = Math.sin((t - 2.0) * 5.2 + 2.4);
  return {
    // right hand (lead chain): sweeps wide arc right/down then snaps up
    r: [152 + w1 * 46, -330 + Math.cos((t - 2.0) * 5.2) * 44],
    // left hand (trailing chain): counter-sweep lower
    l: [118 + w2 * 40, -262 + Math.cos((t - 2.0) * 5.2 + 2.4) * 36],
  };
}
function drawChain(c, sx, sy, tx, ty, sag, t, seed, width = 9) {
  // quadratic bezier chain with link ellipses, control point bowed by sag + whip wave
  const mx = (sx + tx) / 2, my = (sy + ty) / 2 - sag + Math.sin(t * 7 + seed) * 14;
  const n = 34;
  const pts = [];
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const x = (1 - u) * (1 - u) * sx + 2 * (1 - u) * u * mx + u * u * tx;
    const y = (1 - u) * (1 - u) * sy + 2 * (1 - u) * u * my + u * u * ty;
    pts.push([x, y]);
  }
  line(c, pts, '#0B0C0D', width + 3, 0.95);
  for (let i = 1; i < n; i++) {
    const [x, y] = pts[i], [nx2, ny2] = pts[i + 1];
    const a = Math.atan2(ny2 - y, nx2 - x);
    c.save(); c.translate(x, y); c.rotate(a);
    c.strokeStyle = '#D5D6D0'; c.lineWidth = 3.4;
    c.beginPath(); c.ellipse(0, 0, 12, 7, 0, 0, Math.PI * 2); c.stroke();
    c.restore();
  }
  // pale glint along the top of the sweep
  line(c, pts.slice(2, n - 2).map(([x, y]) => [x, y - width * 0.4]), 'rgba(236,237,231,0.4)', 2.5);
}

function drawPrisoner(c, x, baseY, t) {
  const hands = prisonerHands(t);
  const bob = Math.sin(t * 3.1) * 4;
  c.save(); c.translate(x, baseY + bob * 0.4);
  // tattered cloak streaming left
  const sway = Math.sin(t * 2.3) * 8;
  sil(c, [[-40, -360], [-170 + sway, -300], [-230 + sway, -190], [-150 + sway, -176], [-90, -230], [-70, -330]]);
  sil(c, [[-60, -280], [-190 + sway, -210], [-215 + sway, -140], [-120, -150], [-80, -210]]);
  // legs in a braced stance
  sil(c, [[-78, 0], [-58, -168], [-14, -232], [22, -168], [34, 0], [2, -10], [-34, -8]]);
  sil(c, [[16, -230], [96, -176], [132, -52], [128, -2], [82, -16], [52, -104], [20, -160]]);
  // torso: angular mass, torn zigzag hem over the sash
  sil(c, [[-72, -225], [-78, -368], [-36, -418], [44, -420], [84, -360], [70, -225], [44, -246], [12, -218], [-18, -248], [-48, -220]]);
  strokePath(c, [[-44, -390], [-38, -300], [-44, -235]], { color: '#2B2D30', width: 9, alpha: 0.8, seed: 801, bristles: 7 });
  strokePath(c, [[30, -395], [40, -300], [34, -238]], { color: '#232527', width: 9, alpha: 0.8, seed: 802, bristles: 7 });
  sil(c, [[-76, -300], [74, -292], [70, -258], [-72, -266]], '#17191B'); // sash band
  rim(c, [[44, -420], [84, -360], [70, -225]], 4, 0.85, 803);
  rim(c, [[-70, -360], [-78, -235]], 3, 0.45, 804);
  // LEFT arm + sleeve to trailing hand (drawn behind torso edge, chain attaches at hand)
  sil(c, [[-30, -392], [hands.l[0] - 52, hands.l[1] - 26], [hands.l[0] - 10, hands.l[1] + 30], [16, -330], [30, -360]]);
  rim(c, [[-22, -388], [hands.l[0] - 40, hands.l[1] - 22]], 3.5, 0.75, 806);
  // RIGHT lead arm: billowing sleeve so the whip hand reads
  sil(c, [[36, -398], [hands.r[0] - 40, hands.r[1] - 30], [hands.r[0] + 6, hands.r[1] + 34], [58, -336], [74, -366]]);
  rim(c, [[44, -394], [hands.r[0] - 28, hands.r[1] - 26]], 4, 0.85, 807);
  // broken cuff + chain stub on the left wrist
  ellipse(c, hands.l[0] - 6, hands.l[1] + 8, 17, 13, '#101112', 1, 0.6);
  ellipse(c, hands.l[0] - 6, hands.l[1] + 8, 8, 6, '#3A3C3F', 1, 0.6);
  // hands (fists gripping the chains)
  sil(c, [[hands.r[0] - 16, hands.r[1] - 16], [hands.r[0] + 20, hands.r[1] - 12], [hands.r[0] + 22, hands.r[1] + 18], [hands.r[0] - 10, hands.r[1] + 24]]);
  sil(c, [[hands.l[0] - 15, hands.l[1] - 15], [hands.l[0] + 19, hands.l[1] - 11], [hands.l[0] + 20, hands.l[1] + 16], [hands.l[0] - 10, hands.l[1] + 22]]);
  rim(c, [[hands.r[0] - 12, hands.r[1] - 14], [hands.r[0] + 14, hands.r[1] - 12]], 3, 0.75, 805);
  // ---- head: fierce rightward profile, windswept hair, long jagged beard ----
  const hy = Math.sin(t * 1.9) * 2;
  c.save(); c.translate(0, hy);
  for (let i = 0; i < 4; i++) {
    const oy = -460 + i * 17;
    strokePath(c, [[-4, oy], [-46 - i * 6 + Math.sin(t * 5 + i) * 5, oy + 16], [-88 - i * 4, oy + 48 + Math.sin(t * 4.2 + i * 1.3) * 6]],
      { color: INK, width: 11 - i * 1.2, alpha: 0.95, seed: 811 + i, bristles: 6 });
  }
  // profile mass: brow jut, nose point, tight mouth, jutting chin
  sil(c, [[-22, -470], [26, -472], [48, -442], [50, -424], [74, -398], [74, -390], [54, -384], [62, -368], [48, -350], [34, -338], [6, -336], [-16, -360], [-24, -410]]);
  rim(c, [[26, -462], [46, -438], [50, -426], [70, -400], [52, -386], [58, -370], [44, -352]], 3.2, 0.9, 821);
  // long beard: jagged mass spilling down the chest, rim on its right edge
  sil(c, [[14, -352], [52, -366], [58, -292], [48, -214], [36, -196], [26, -268], [16, -330]]);
  for (let i = 0; i < 5; i++) {
    const bx = 24 + i * 7;
    strokePath(c, [[bx, -340], [bx + 1, -276], [bx - 3 + Math.sin(t * 3.4 + i) * 3, -214 - (i % 2) * 14]],
      { color: '#232527', width: 3.4, alpha: 0.5, seed: 822 + i, bristles: 5 });
  }
  rim(c, [[54, -352], [56, -290], [46, -216]], 3, 0.6, 828);
  c.restore();
  c.restore();
  return hands;
}

function drawBattle(c, t) {
  const tb = t - 2.0;
  const pan = easeInOutCubic(clamp(tb / 4, 0, 1)) * 520;   // lateral tracking pan total
  drawSky(c, t);
  // sun/mist disc glow behind bamboo (pale, ink-cloud crossed — ref #13/#14)
  const mg = c.createRadialGradient(1500 - pan * 0.15, 210, 40, 1500 - pan * 0.15, 210, 300);
  mg.addColorStop(0, 'rgba(250,250,246,0.5)'); mg.addColorStop(1, 'rgba(250,250,246,0)');
  c.fillStyle = mg; c.fillRect(1100, -60, 800, 560);

  drawBamboo(c, bambooFar, pan * 0.32, '#9BA0A3', 'rgba(230,231,226,0.5)', t);
  drawBamboo(c, bambooMid, pan * 0.62, '#4A4D4F', 'rgba(210,212,208,0.45)', t);

  // forest floor
  const fg = c.createLinearGradient(0, 640, 0, H);
  fg.addColorStop(0, '#8B8E91'); fg.addColorStop(0.5, '#5C5E61'); fg.addColorStop(1, '#2E3033');
  c.fillStyle = fg; c.fillRect(0, 640, W, H - 640);
  c.fillStyle = 'rgba(12,13,14,0.5)'; c.fillRect(0, 640, W, 5);
  for (const gtuft of groundtufts) {
    const gx = gtuft.x - pan * 0.92;
    if (gx < -60 || gx > W + 60) continue;
    for (const bl of [-1, 0.3, 1]) {
      line(c, [[gx + bl * 5, gtuft.y + 30], [gx + bl * 8 + gtuft.lean * 0.4, gtuft.y + 30 - gtuft.h * (bl === 0.3 ? 1.15 : 0.85)]], 'rgba(14,15,16,0.65)', 3);
    }
  }
  // drifting mist bands (behind fighters)
  for (const m of mists) {
    const x = m.x - pan * 0.7 + Math.sin(t * 0.25 * m.sp * 0.1 + m.ph) * 60;
    if (x < -m.w || x > W + m.w) continue;
    c.save(); c.globalAlpha = m.a * 0.55;
    c.drawImage(m.dark ? mistDark : mistLight, x - m.w / 2, m.y - 50, m.w, m.w * 0.3);
    c.restore();
  }

  const groundY = 742;
  // world layout (all actors share pan factor 1.0; screenX = worldX - pan, pan 0->520):
  // cart 430 | prisoner 900 | torch 1110 | foes 1280/1580/1880/2180 | torch 2040
  const cartX = 430 - pan;
  const px = 900 - pan, py = groundY + 6;
  // shadows
  ellipse(c, cartX + 10, groundY + 16, 470, 30, 'rgba(8,9,10,0.5)');
  ellipse(c, px, groundY + 14, 190, 26, 'rgba(8,9,10,0.55)');
  // money cart (behind prisoner, exiting left as the pan travels)
  drawCart(c, cartX, groundY, t, 1);
  // ground torches flanking the fight (poles reach the floor)
  drawTorch(c, 1110 - pan, 292, t, 901, 1, groundY);
  drawTorch(c, 2040 - pan, 318, t, 951, -1, groundY);
  // enemies: staggered falls at hit moments 2.75 / 3.55 / 4.35 / 5.15
  const foes = [
    { x: 1280 - pan, hgt: 400, flip: -1, hit: 2.75, seed: 911, kind: 'spear', burst: 0 },
    { x: 1580 - pan, hgt: 382, flip: -1, hit: 3.55, seed: 921, kind: 'sword', burst: 1 },
    { x: 1880 - pan, hgt: 402, flip: -1, hit: 4.35, seed: 931, kind: 'sword', burst: 2 },
    { x: 2180 - pan, hgt: 378, flip: -1, hit: 5.15, seed: 941, kind: 'spear', burst: 3 },
  ];
  for (const f of foes) ellipse(c, f.x, groundY + 16, f.hgt * 0.42, 24, 'rgba(8,9,10,0.5)');
  const chestOf = (f) => {
    const fall = ss(f.hit, f.hit + 0.55, t);
    return { x: f.x - fall * 150, y: groundY - f.hgt * 0.72 * (1 - fall * 0.32), fall };
  };
  for (const f of foes) {
    const fall = ss(f.hit, f.hit + 0.55, t);
    drawFighter(c, f.x, groundY + 4, f.hgt, f.flip, fall, f.seed, f.kind, hitBursts[f.burst]);
  }
  // prisoner + his two sweeping chains (lead chain sweeps foe[0]<->foe[1], trailing to foe[2])
  const hands = drawPrisoner(c, px, py, t);
  const hrx = px + hands.r[0], hry = py + hands.r[1];
  const hlx = px + hands.l[0], hly = py + hands.l[1];
  const sweepU = 0.5 + 0.5 * Math.sin(tb * 5.2);
  const ch0 = chestOf(foes[0]), ch1 = chestOf(foes[1]), ch2 = chestOf(foes[2]);
  const tx1 = lerp(ch0.x, ch1.x, sweepU * 0.6);
  const ty1 = lerp(ch0.y, ch1.y, sweepU * 0.6) + Math.cos(tb * 5.2) * 26;
  drawChain(c, hrx, hry, tx1, ty1, 175, t, 971, 10);
  drawChain(c, hlx, hly, ch2.x + 30, ch2.y + 30, 135, t, 972, 8);
  // chain motion ghosts: faint parallel sweeps
  c.save(); c.globalAlpha = 0.16;
  drawChain(c, hrx, hry + 16, tx1 - 60, ty1 + 54, 150, t, 973, 6);
  c.restore();
  // ink/crimson impact sparks where the lead chain lands (pulsing at hit seconds)
  const impact = gauss(t, 2.75, 0.3) + gauss(t, 3.55, 0.3) + gauss(t, 5.15, 0.3);
  if (impact > 0.05) {
    drawSplatter(c, tx1, ty1, { radius: 120 * impact, count: Math.floor(36 * impact), color: CRIMSON_B, alpha: 0.9 * impact, seed: 974 });
    drawSplatter(c, tx1, ty1, { radius: 80 * impact, count: Math.floor(22 * impact), color: '#101112', alpha: 0.85 * impact, seed: 975 });
  }

  // near bamboo silhouettes crossing the foreground (parallax speed)
  drawBamboo(c, bambooNear, pan * 1.18, '#17181A', 'rgba(220,221,216,0.35)', t);
  // low mist in front of the feet
  for (const m of mists.slice(0, 5)) {
    const x = m.x - pan * 1.1 + Math.sin(t * 0.3 + m.ph) * 50;
    if (x < -m.w || x > W + m.w) continue;
    c.save(); c.globalAlpha = m.a * 0.6;
    c.drawImage(mistLight, x - m.w / 2, 640 + (m.y - 430) * 0.45, m.w, m.w * 0.26);
    c.restore();
  }
  // red torch splatter drifting across the top (embers + ink flecks)
  const rng = mulberry32(981);
  for (let i = 0; i < 16; i++) {
    const ex = ((rng() * 2200 + t * (60 + rng() * 90)) % 2300) - 150;
    const ey = 80 + rng() * 420 + Math.sin(t * 2 + rng() * 7) * 16;
    ellipse(c, ex, ey, 2 + rng() * 3, 1.6 + rng() * 2, i % 3 ? CRIMSON_B : '#101112', 0.5 + rng() * 0.4);
  }
  // calligraphy card settles top-left as the last foe falls
  drawCalligraphyCard(ctx, 1640, 148, ['Mở', 'Cũi'], {
    progress: ss(5.0, 5.7, t),
    inkColor: '#151619', shadowColor: 'rgba(250,250,246,0.5)',
    sealColor: CRIMSON_B, sealText: 'TƯỞNG', fontSize: 74, align: 'center',
  });
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = '#C9CCCE'; ctx.fillRect(0, 0, W, H);
  if (tt < 2.0) {
    drawInsert(ctx, tt);
  } else {
    drawBattle(ctx, tt);
  }
  // floating ink motes (dark on pale) + a few crimson embers
  ctx.save();
  for (const m of motes) {
    const x = m.x + Math.sin(tt * m.sp + m.ph) * 24;
    const y = m.y + Math.sin(tt * m.sp * 0.7 + m.ph * 2) * 16 - ((tt * 5 * m.sp + m.ph * 40) % 50) * 0.35;
    ctx.globalAlpha = 0.3 + 0.3 * (0.5 + 0.5 * Math.sin(tt * 2 + m.ph));
    ctx.fillStyle = m.crim ? CRIMSON_B : '#2E3033';
    ctx.beginPath(); ctx.arc(x, y, m.r, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
  // opening ink-bleed for the first 0.4s of the insert
  const bleed = clamp(1 - tt / 0.25, 0, 1);
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(9,10,11,${bleed * 0.6})`; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.globalAlpha = bleed * 0.7;
    ctx.drawImage(mistDark, 300, 220, 1300, 420);
    ctx.restore();
  }
  drawInkVignette(ctx, W, H, 0.34);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.14;
  ctx.drawImage(paperTex, 0, 0); ctx.restore();
};

window.renderAt(0);
window.SHOT_READY = true;
