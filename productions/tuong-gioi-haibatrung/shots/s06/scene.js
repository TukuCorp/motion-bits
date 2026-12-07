// hbt-s06 "Bàn Tay Nắm Mai Rùa (Rack-Focus Pivot)" — Hai Bà Trưng flat-vector motion comic.
// 1920x1080, 24 fps, 7.5 s. Deterministic: window.renderAt(t) is a pure function of t
// (no Math.random anywhere). Homage to ref #10->#11 (t=106s rack-focus grip): huge blurred
// crimson foreground (Linh's sleeve + hand gripping the gold-bronze tortoise shell, diagonal
// golden beam to lower-right) racking 14px -> 6px, while the razor-sharp sage-green Thanh
// Giang Turtle Attendant steps in at right (0 -> 4px softening) and bows deeply, hands clasped.
import {
  PALETTE as P, clamp, lerp, easeInOutCubic,
  drawMeanderBand, drawCornerBadge,
} from '../../shared/comic-engine.js';
// NOTE on DOF implementation: the brief's literal drawBlurredLayer (live ctx.filter on the
// page canvas) makes headless-Chromium screenshot compositing cost 3-12 s/frame in SwiftShader
// (measured; 29 s spike) and trips the renderer's 30 s screenshot timeout. The rack focus below
// therefore renders each DOF plane to an offscreen bitmap at a blur-dependent scale and upscales
// it with smoothing — visually the same soft-focus falloff (14px -> 6px fg, 0px -> 4px bg),
// rasterized as a cheap bitmap draw instead of a live filter layer.

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const bgLayer = document.createElement('canvas');
const fgLayer = document.createElement('canvas');
function drawScaledLayer(layer, s, drawFn) {
  layer.width = Math.max(2, Math.round(W * s));
  layer.height = Math.max(2, Math.round(H * s));
  const c = layer.getContext('2d');
  c.setTransform(s, 0, 0, s, 0, 0);
  c.clearRect(-600, -400, W + 1200, H + 800);
  drawFn(c);
  ctx.save();
  ctx.imageSmoothingEnabled = true;
  try { ctx.imageSmoothingQuality = 'high'; } catch (e) { /* older canvas */ }
  ctx.drawImage(layer, 0, 0, W, H);
  ctx.restore();
}
const OLIVE = P.oliveContour;
const SKINSTROKE = '#6b4a2a';
const SERIF = '"Times New Roman","Georgia","Times",serif'; // Times carries Ề/Ắ/Ồ glyphs (s01 fix)
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

// ---------------- generic path helpers (pattern from s01) ----------------
function traceSmooth(c, pts, close = true) {
  const n = pts.length; c.beginPath();
  if (!close) {
    c.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < n - 1; i++) {
      c.quadraticCurveTo(pts[i][0], pts[i][1], (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2);
    }
    c.lineTo(pts[n - 1][0], pts[n - 1][1]); return;
  }
  for (let i = 0; i < n; i++) {
    const p = pts[i], q = pts[(i + 1) % n];
    if (i === 0) c.moveTo((p[0] + pts[n - 1][0]) / 2, (p[1] + pts[n - 1][1]) / 2);
    if (close || i < n - 2) c.quadraticCurveTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2);
  }
  if (!close) c.lineTo(pts[n - 1][0], pts[n - 1][1]); else c.closePath();
}
function tracePoly(c, pts) {
  c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.closePath();
}
function fillShape(c, pts, fill, { stroke = OLIVE, lw = 3.5, smooth = false, alpha = 1 } = {}) {
  c.save(); c.globalAlpha = alpha;
  if (smooth) traceSmooth(c, pts); else tracePoly(c, pts);
  c.fillStyle = fill; c.fill();
  if (stroke && lw > 0) { c.strokeStyle = stroke; c.lineWidth = lw; c.lineJoin = 'round'; c.stroke(); }
  c.restore();
}
function strokePts(c, pts, color, width, { alpha = 1, smooth = true, close = false, cap = 'round' } = {}) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = width;
  c.lineCap = cap; c.lineJoin = 'round';
  if (smooth) traceSmooth(c, pts, close); else { c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); if (close) c.closePath(); }
  c.stroke(); c.restore();
}
function ell(c, x, y, rx, ry, fill, alpha = 1, rot = 0, stroke = null, lw = 2.5) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill();
  if (stroke) { c.strokeStyle = stroke; c.lineWidth = lw; c.stroke(); }
  c.restore();
}
function rimStroke(c, pts, width = 6, alpha = 0.9, smooth = false) {
  strokePts(c, pts, P.whiteRim, width, { alpha, smooth });
}
function hazeBand(c, x, y, w, hgt, alpha) {
  c.save(); c.translate(x, y); c.scale(1, hgt / w);
  const g = c.createRadialGradient(0, 0, w * 0.1, 0, 0, w);
  g.addColorStop(0, `rgba(251,238,196,${alpha})`); g.addColorStop(1, 'rgba(251,238,196,0)');
  c.fillStyle = g; c.fillRect(-w, -w, w * 2, w * 2); c.restore();
}
function label(c, txt, x, y, { size = 36, color = P.parchment, shadow = 'rgba(20,12,6,0.55)', align = 'center', alpha = 1, weight = 700 } = {}) {
  // NFC-normalize every label and NEVER apply canvas letterSpacing: Chrome splits
  // Vietnamese vowel+tone clusters under letter-spacing (s01 rev1).
  txt = String(txt).normalize('NFC');
  c.save(); c.globalAlpha = alpha; c.font = `${weight} ${size}px ${SERIF}`;
  c.textAlign = align; c.textBaseline = 'middle';
  try { c.letterSpacing = '0px'; } catch (e) { /* older canvas */ }
  c.fillStyle = shadow; c.fillText(txt, x + 2, y + 2.5);
  c.fillStyle = color; c.fillText(txt, x, y);
  c.restore();
}
function drawEyeDown(c, ex, ey, ew, eh, gazeDx) {
  // downcast almond eye (respectful bow): lash line low, iris tucked down, heavy lid
  c.save();
  const almond = [[ex - ew, ey], [ex - ew * 0.3, ey - eh], [ex + ew * 0.55, ey - eh * 0.7], [ex + ew, ey], [ex + ew * 0.35, ey + eh * 0.85], [ex - ew * 0.42, ey + eh * 0.85]];
  traceSmooth(c, almond);
  c.fillStyle = '#fff9ea'; c.fill(); c.strokeStyle = 'rgba(30,20,10,0.8)'; c.lineWidth = 2; c.stroke();
  c.save(); traceSmooth(c, almond); c.clip();
  ell(c, ex + gazeDx, ey + eh * 0.55, ew * 0.36, eh * 1.1, '#33200f', 1);
  ell(c, ex + gazeDx - ew * 0.12, ey + eh * 0.15, 3, 3, '#ffffff', 0.9);
  c.restore();
  // lowered upper lid: skin-tone cap + firm lash line
  c.beginPath();
  c.moveTo(ex - ew - 2, ey - eh * 0.2);
  c.quadraticCurveTo(ex, ey + eh * 0.75, ex + ew + 3, ey - eh * 0.5);
  c.strokeStyle = '#17110a'; c.lineWidth = 4.5; c.lineCap = 'round'; c.stroke();
  c.beginPath(); c.moveTo(ex - ew * 0.8, ey - eh * 1.5);
  c.quadraticCurveTo(ex, ey - eh * 1.05, ex + ew * 0.85, ey - eh * 1.25);
  c.strokeStyle = 'rgba(146,84,44,0.55)'; c.lineWidth = 2.2; c.stroke();
  c.restore();
}
function browSoft(c, x1, y1, x2, y2, x3, y3, w = 7, col = '#241a12') {
  fillShape(c, [[x1, y1], [x2, y2 - w * 0.62], [x3, y3], [x2, y2 + w * 0.52]], col, { stroke: null, smooth: true });
}

// ---------------- BACKGROUND: hazy parchment doorway (right half, sharp -> 4px) ----------------
function drawDoorway(c, t) {
  // blown-out parchment light field (oversized: this layer is blurred + panned)
  const g = c.createLinearGradient(0, -120, 0, H + 120);
  g.addColorStop(0, '#fdf3cf'); g.addColorStop(0.45, '#fbf5d9'); g.addColorStop(0.8, '#f3dfa4'); g.addColorStop(1, '#e8c987');
  c.fillStyle = g; c.fillRect(-320, -160, W + 640, H + 320);
  const glow = c.createRadialGradient(1330, 430, 80, 1330, 430, 980);
  glow.addColorStop(0, 'rgba(255,252,230,0.95)'); glow.addColorStop(0.5, 'rgba(251,240,190,0.45)'); glow.addColorStop(1, 'rgba(251,240,190,0)');
  c.fillStyle = glow; c.fillRect(240, -320, 2200, 1600);
  // warm timber lintel across the top with Đông Sơn meander + hanging tassel cords
  fillShape(c, [[-320, -160], [2240, -160], [2240, 118], [1960, 150], [980, 150], [700, 118], [-320, 132]], '#7a5228', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[-320, 96], [2240, 96], [2240, 132], [980, 168], [700, 132], [-320, 128]], '#8a5a28', { stroke: null });
  c.save(); tracePoly(c, [[700, 92], [1980, 92], [1980, 140], [700, 140]]); c.clip();
  drawMeanderBand(c, 720, 34, 1240, 36, '#5d3a14', 4); c.restore();
  // doorway pillars: left (partly behind the fg shell) and right timber posts
  fillShape(c, [[880, 110], [1010, 110], [1006, 1080], [876, 1080]], '#6e4519', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[880, 110], [920, 110], [916, 1080], [876, 1080]], '#8a5a28', { stroke: null });
  fillShape(c, [[1760, 110], [1920, 110], [2240, 110], [2240, 1080], [1756, 1080]], '#6e4519', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[1760, 110], [1802, 110], [1798, 1080], [1756, 1080]], '#8a5a28', { stroke: null });
  rimStroke(c, [[1010, 140], [1006, 700]], 6, 0.75, false);
  rimStroke(c, [[1760, 150], [1758, 640]], 7, 0.9, false);
  // (opening left clean blown-out parchment between the pillars — ref #011 haze)
  // light shafts fanning from the doorway
  for (const [x0, x1, a] of [[1120, 760, 0.16], [1330, 1080, 0.22], [1560, 1420, 0.15]]) {
    c.save(); c.globalAlpha = a; c.fillStyle = '#fff6d8';
    c.beginPath(); c.moveTo(x0, 160); c.lineTo(x0 + 130, 160); c.lineTo(x1 + 260, 1080); c.lineTo(x1, 1080); c.closePath(); c.fill(); c.restore();
  }
  // floor: warm boards in perspective + crimson carpet strip running to the doorway
  const fg = c.createLinearGradient(0, 830, 0, 1200);
  fg.addColorStop(0, '#c99a5b'); fg.addColorStop(1, '#8a5a28');
  c.fillStyle = fg; c.fillRect(-320, 836, W + 640, H - 700);
  c.save(); c.globalAlpha = 0.5; c.strokeStyle = '#6e4519'; c.lineWidth = 3;
  for (let i = -6; i <= 14; i++) {
    c.beginPath(); c.moveTo(1330 + i * 34, 840); c.lineTo(1330 + i * 150, 1200); c.stroke();
  }
  for (const fy of [880, 930, 990, 1060]) { c.beginPath(); c.moveTo(-320, fy); c.lineTo(2240, fy - 14); c.stroke(); }
  c.restore();
  fillShape(c, [[1180, 850], [1500, 850], [1880, 1200], [980, 1200]], '#841a1c', { stroke: OLIVE, lw: 3.5, alpha: 0.88 });
  fillShape(c, [[1180, 850], [1340, 850], [1500, 1200], [980, 1200]], '#641616', { stroke: null, alpha: 0.7 });
  strokePts(c, [[1210, 858], [1040, 1190]], P.goldBright, 5, { smooth: false, alpha: 0.8 });
  strokePts(c, [[1470, 858], [1820, 1190]], P.goldBright, 5, { smooth: false, alpha: 0.8 });
  // deterministic dust motes drifting in the doorway light
  for (let i = 0; i < 26; i++) {
    const mx = 1030 + ((i * 173) % 760) + Math.sin(t * 0.45 + i * 1.7) * 14;
    const my = 200 + ((i * 97) % 640) + Math.cos(t * 0.35 + i * 2.3) * 10;
    ell(c, mx, my, 2.5 + (i % 3), 2.5 + (i % 3), 'rgba(255,250,220,1)', 0.35 + 0.3 * (0.5 + 0.5 * Math.sin(t * 1.1 + i * 2.9)));
  }
  hazeBand(c, 1330, 760, 900, 110, 0.20);
}

// ---------------- ATTENDANT: sage-green Thanh Giang Turtle Attendant (bg right) ----------------
// Feet on floorY; enterP 0->1 steps her in from the right; bowP 0->1 is the deep oath bow.
function drawAttendant(c, t, enterP, bowP) {
  const ease = easeInOutCubic(enterP);
  const stepping = enterP > 0.02 && enterP < 0.98;
  const ax = lerp(2120, 1435, ease);
  const floorY = 992;
  const stepPh = enterP * 22;
  const bob = stepping ? -Math.abs(Math.sin(stepPh)) * 9 : Math.sin(t * 1.25) * 2.2;
  const sway = stepping ? Math.sin(stepPh) * 5 : Math.sin(t * 0.8) * 2;
  // floor shadow (moves with her, stays on the boards)
  ell(c, ax + 10, floorY + 14, 200 - bowP * 18, 26, 'rgba(58,32,14,0.35)', 1);
  c.save(); c.translate(ax, floorY + bob); c.translate(sway * 0.3, 0);
  // stepping feet under the hem (alternate stride while entering)
  const f1 = stepping ? Math.sin(stepPh) * 46 : 52;
  const f2 = stepping ? Math.sin(stepPh + Math.PI) * 46 : -58;
  const lift1 = stepping ? Math.max(0, Math.cos(stepPh)) * 16 : 0;
  const lift2 = stepping ? Math.max(0, Math.cos(stepPh + Math.PI)) * 16 : 0;
  fillShape(c, [[f1 - 46, -6 - lift1], [f1 - 4, -8 - lift1], [f1 + 4, 6 - lift1], [f1 - 40, 8 - lift1]], '#3a2413', { stroke: OLIVE, lw: 2.5 });
  fillShape(c, [[f2 - 46, -6 - lift2], [f2 - 4, -8 - lift2], [f2 + 4, 6 - lift2], [f2 - 40, 8 - lift2]], '#3a2413', { stroke: OLIVE, lw: 2.5 });
  // lower robe: flared sage skirt to the hem, two cel tones + fold lines
  fillShape(c, [[-128, -352], [128, -352], [178, -118], [196, -14], [120, 2], [-120, 2], [-196, -14], [-178, -118]], P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[30, -352], [128, -352], [178, -118], [196, -14], [120, 2], [52, 0], [40, -180]], P.sageDark, { stroke: null, smooth: true });
  fillShape(c, [[-128, -352], [-52, -352], [-58, -160], [-72, 0], [-120, 2], [-196, -14], [-178, -118]], '#527a52', { stroke: null, smooth: true });
  strokePts(c, [[-52, -330], [-66, -140], [-60, -12]], 'rgba(37,39,26,0.55)', 4);
  strokePts(c, [[58, -330], [72, -140], [66, -12]], 'rgba(37,39,26,0.5)', 4);
  strokePts(c, [[-170, -16], [0, -4], [172, -16]], 'rgba(255,249,234,0.55)', 4.5);
  c.save(); tracePoly(c, [[-184, -52], [184, -52], [192, -18], [-192, -18]]); c.clip();
  drawMeanderBand(c, -180, -50, 360, 30, '#2a452e', 3.5); c.restore();
  // waist belt (stays at the pivot while the upper body bows)
  fillShape(c, [[-136, -386], [136, -386], [130, -340], [-130, -340]], P.gold, { lw: 3.5 });
  c.save(); tracePoly(c, [[-136, -386], [136, -386], [130, -340], [-130, -340]]); c.clip();
  drawMeanderBand(c, -128, -382, 256, 34, '#6e4519', 4); c.restore();
  ell(c, 0, -363, 15, 12, P.goldBright, 1, 0, OLIVE, 2.5);
  ell(c, 0, -363, 7, 5.5, P.sageDark, 1);

  // ---- upper body group: pivots at the waist for the deep bow ----
  c.save(); c.translate(0, -352);
  c.rotate(-0.22 * bowP);                       // lean toward Linh (left) as she bows
  c.scale(1 + bowP * 0.05, 1 - bowP * 0.34);    // frontal bow: shoulders drop hard, torso compresses
  c.translate(0, bowP * 48);
  // neck FIRST (barely visible: raised torso + collar band cover all but a sliver)
  fillShape(c, [[-32, -294], [32, -294], [34, -270], [-34, -270]], P.skinMid, { stroke: SKINSTROKE, lw: 2.5 });
  fillShape(c, [[-32, -294], [32, -294], [33, -282], [-33, -282]], P.skinShadow, { stroke: null });
  // torso robe (shoulders high, right under the chin — short natural neck)
  fillShape(c, [[-150, 30], [-138, -196], [-92, -282], [92, -282], [138, -196], [150, 30], [60, 44], [-60, 44]], P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[36, -282], [92, -282], [138, -196], [150, 30], [60, 44], [44, -120]], P.sageDark, { stroke: null, smooth: true });
  fillShape(c, [[-150, 30], [-138, -196], [-92, -282], [-30, -282], [-42, -100], [-52, 42]], '#527a52', { stroke: null, smooth: true });
  rimStroke(c, [[138, -196], [150, -40]], 7, 0.95, true);
  // small cream inner robe V + crossing lapel lines + dark collar band over the neck junction
  fillShape(c, [[-32, -278], [32, -278], [12, -150], [0, -140], [-12, -150]], '#dfe3b0', { lw: 3 });
  strokePts(c, [[-34, -274], [-2, -146]], P.sageDark, 7);
  strokePts(c, [[34, -274], [2, -146]], P.sageDark, 7);
  fillShape(c, [[-44, -288], [44, -288], [47, -256], [-47, -256]], P.sageDark, { lw: 3 });
  strokePts(c, [[-44, -270], [44, -270]], P.goldBright, 3.5, { smooth: false });
  // sleeves: bent upper arms, then FOREARMS angled in to the clasped hands (oath clasp)
  fillShape(c, [[-140, -196], [-196, -120], [-186, -36], [-118, -52], [-104, -140], [-112, -206]], P.sageGreen, { lw: 4, smooth: true });
  fillShape(c, [[140, -196], [196, -120], [186, -36], [118, -52], [104, -140], [112, -206]], P.sageLight, { lw: 4, smooth: true });
  fillShape(c, [[-132, -78], [-104, -30], [-34, -84], [-48, -122], [-104, -108]], '#527a52', { lw: 3.5, smooth: true });
  fillShape(c, [[132, -78], [104, -30], [34, -84], [48, -122], [104, -108]], P.sageGreen, { lw: 3.5, smooth: true });
  fillShape(c, [[-58, -88], [-38, -104], [-24, -84], [-44, -66]], P.gold, { lw: 2.5 });
  fillShape(c, [[58, -88], [38, -104], [24, -84], [44, -66]], P.gold, { lw: 2.5 });
  rimStroke(c, [[196, -120], [186, -36]], 6, 0.85, true);
  // clasped hands at chest centre (over the inner V, under the bowed chin)
  c.save(); c.translate(0, -118);
  ell(c, -22, 6, 34, 44, P.skinLight, 1, 0.28, SKINSTROKE, 3);
  ell(c, 22, 6, 34, 44, P.skinLight, 1, -0.28, SKINSTROKE, 3);
  ell(c, 0, -14, 30, 30, '#f4c793', 1, 0, SKINSTROKE, 3);
  strokePts(c, [[-26, -26], [-8, 16]], 'rgba(120,70,36,0.6)', 2.6);
  strokePts(c, [[26, -26], [8, 16]], 'rgba(120,70,36,0.6)', 2.6);
  strokePts(c, [[-12, -34], [-4, 8]], 'rgba(120,70,36,0.5)', 2.4);
  strokePts(c, [[12, -34], [4, 8]], 'rgba(120,70,36,0.5)', 2.4);
  ell(c, -16, 22, 9, 12, P.skinMid, 0.55, 0.4);
  ell(c, 16, 22, 9, 12, P.skinMid, 0.55, -0.4);
  c.restore();
  // shell brooch on the right breast (Turtle Attendant mark)
  c.save(); c.translate(74, -168);
  ell(c, 0, 0, 26, 22, P.gold, 1, 0.2, OLIVE, 2.5);
  strokePts(c, [[-12, -8], [0, -2], [12, -8]], '#6e4519', 2.4);
  strokePts(c, [[0, -2], [0, 12]], '#6e4519', 2.4);
  ell(c, 0, 0, 4.5, 4, '#7d1a16', 1);
  c.restore();

  // ---- head (tucks down as the bow deepens) ----
  c.save(); c.translate(0, -254 - bowP * 30); c.rotate(0.14 * bowP);
  c.translate(0, -40); c.scale(1, 1 - 0.17 * bowP); c.translate(0, 40); // pitch-foreshorten toward the chin
  // jaw-to-neck bridge under the chin (skin wedge into the collar — kills the detached-neck read)
  fillShape(c, [[-24, -48], [26, -48], [28, -14], [-26, -14]], P.skinMid, { stroke: SKINSTROKE, lw: 2.5 });
  const hx = [[-72, -118], [-62, -196], [-26, -230], [34, -232], [66, -202], [74, -132], [62, -78], [34, -48], [-2, -40], [-38, -50], [-64, -82]];
  fillShape(c, hx, P.skinLight, { stroke: SKINSTROKE, lw: 3, smooth: true });
  c.save(); traceSmooth(c, hx); c.clip();
  fillShape(c, [[36, -230], [66, -202], [74, -132], [62, -78], [30, -46], [42, -130], [40, -196]], 'rgba(184,106,66,0.45)', { stroke: null, smooth: true });
  ell(c, 26, -56, 26, 13, 'rgba(184,106,66,0.28)', 1, -0.2);
  c.restore();
  const lookUp = bowP * 7; // eyes lift slightly at the very end of the hold
  browSoft(c, -58, -158 - bowP * 4, -30, -168 - bowP * 4, -4, -160 - bowP * 4, 7, '#3a2a1a');
  browSoft(c, 8, -160 - bowP * 4, 34, -168 - bowP * 4, 60, -158 - bowP * 4, 7, '#3a2a1a');
  drawEyeDown(c, -30, -136 - bowP * 2 + lookUp * 0.3, 21, 9, -3);
  drawEyeDown(c, 32, -136 - bowP * 2 + lookUp * 0.3, 21, 9, -2);
  strokePts(c, [[1, -134], [-3, -104]], 'rgba(160,96,52,0.7)', 3);
  fillShape(c, [[-8, -98], [3, -94], [11, -99], [2, -105]], 'rgba(184,106,66,0.5)', { stroke: null, smooth: true });
  strokePts(c, [[-14, -96], [1, -92], [15, -97]], '#8a4f2c', 3);
  fillShape(c, [[-12, -82], [16, -82], [10, -75], [-6, -75]], 'rgba(201,123,82,0.8)', { stroke: null, smooth: true });
  strokePts(c, [[-18, -84], [2, -80], [22, -84]], '#7d3327', 3.5);
  // hair: dark sweep with grey streaks, topknot bun with gold pin (elder attendant)
  fillShape(c, [[-76, -128], [-70, -204], [-36, -238], [26, -248], [62, -232], [78, -188], [76, -124], [54, -168], [46, -204], [0, -216], [-40, -208], [-62, -176], [-66, -136]], '#2b241c', { stroke: '#17120c', lw: 3, smooth: true });
  fillShape(c, [[-58, -196], [-30, -222], [-6, -226], [-28, -206], [-50, -184]], 'rgba(214,205,182,0.75)', { stroke: null, smooth: true });
  fillShape(c, [[20, -228], [44, -218], [36, -198], [18, -204]], 'rgba(214,205,182,0.65)', { stroke: null, smooth: true });
  ell(c, 14, -256, 34, 24, '#2b241c', 1, 0.18, '#17120c', 2.5);
  ell(c, 8, -262, 16, 10, 'rgba(214,205,182,0.8)', 1, -0.3);
  strokePts(c, [[-14, -252], [42, -264]], P.goldBright, 5, { smooth: false });
  ell(c, 44, -264, 6, 6, P.crimsonBright, 1, 0, OLIVE, 2);
  // side locks framing the jaw
  fillShape(c, [[-74, -140], [-58, -116], [-60, -58], [-66, -36], [-74, -72]], '#2b241c', { stroke: '#17120c', lw: 2.5 });
  fillShape(c, [[66, -148], [78, -120], [76, -62], [68, -40], [62, -78]], '#2b241c', { stroke: '#17120c', lw: 2.5 });
  rimStroke(c, [[62, -232], [78, -188], [76, -124]], 6, 0.9, true);
  c.restore(); // head
  c.restore(); // upper body
  c.restore(); // attendant
}

// ---------------- FOREGROUND: Linh's crimson sleeve + hand gripping the shell (blurred) ----------------
const SHELL = { x: 360, y: 630, rx: 352, ry: 262, rot: -0.10 };
function drawShellFG(c, t) {
  const { x: cx, y: cy, rx, ry, rot } = SHELL;
  const glow = 0.78 + 0.22 * Math.sin(t * 2.2);
  const rg = c.createRadialGradient(cx, cy, 30, cx, cy, 560 * glow);
  rg.addColorStop(0, 'rgba(255,238,170,0.55)'); rg.addColorStop(0.55, 'rgba(240,190,90,0.20)'); rg.addColorStop(1, 'rgba(240,190,90,0)');
  c.fillStyle = rg; c.fillRect(cx - 600, cy - 600, 1200, 1200);
  c.save(); c.translate(cx, cy); c.rotate(rot);
  c.beginPath(); c.ellipse(0, 0, rx + 22, ry + 20, 0, 0, Math.PI * 2);
  c.fillStyle = '#6e4519'; c.fill(); // thick bronze rim mass behind the plates
  c.beginPath(); c.ellipse(0, 0, rx, ry, 0, 0, Math.PI * 2); c.clip();
  c.fillStyle = '#a86f36'; c.fillRect(-rx - 30, -ry - 30, (rx + 30) * 2, (ry + 30) * 2);
  // TORTOISE CARAPACE (not a ball): marginal rim ring + spinal column + costal rows
  c.beginPath(); c.ellipse(0, 0, rx - 34, ry - 30, 0, 0, Math.PI * 2);
  c.strokeStyle = '#8a5a28'; c.lineWidth = 52; c.stroke();
  c.beginPath(); c.ellipse(0, 0, rx - 8, ry - 6, 0, 0, Math.PI * 2);
  c.strokeStyle = '#6e4519'; c.lineWidth = 26; c.stroke();
  for (let i = 0; i < 22; i++) { // marginal segment seams
    const a = (i / 22) * Math.PI * 2;
    strokePts(c, [[Math.cos(a) * (rx - 58), Math.sin(a) * (ry - 54)], [Math.cos(a) * (rx - 10), Math.sin(a) * (ry - 8)]], 'rgba(72,50,16,0.85)', 5, { smooth: false });
  }
  // inner field
  c.beginPath(); c.ellipse(0, 0, rx - 62, ry - 56, 0, 0, Math.PI * 2);
  c.fillStyle = '#b97b47'; c.fill();
  // costal rows (left lighter, right darker — cel split down the spine)
  const costL = [
    [[-232, -128], [-70, -196], [-84, -104], [-206, -40]],
    [[-206, -40], [-84, -104], [-88, -8], [-200, 84]],
    [[-200, 84], [-88, -8], [-80, 88], [-172, 168]],
  ];
  const costR = [
    [[232, -128], [70, -196], [84, -104], [206, -40]],
    [[206, -40], [84, -104], [88, -8], [200, 84]],
    [[200, 84], [88, -8], [80, 88], [172, 168]],
  ];
  for (const p of costL) fillShape(c, p, '#c08a44', { stroke: OLIVE, lw: 4.5 });
  for (const p of costR) fillShape(c, p, '#9c6a30', { stroke: OLIVE, lw: 4.5 });
  // spinal column: stacked vertebral scutes down the centre
  fillShape(c, [[-58, -214], [58, -214], [76, -132], [-76, -132]], '#c99a52', { stroke: OLIVE, lw: 4.5 });
  fillShape(c, [[-76, -132], [76, -132], [82, -38], [-82, -38]], '#b97b47', { stroke: OLIVE, lw: 4.5 });
  fillShape(c, [[-82, -38], [82, -38], [76, 56], [-76, 56]], '#c08a44', { stroke: OLIVE, lw: 4.5 });
  fillShape(c, [[-76, 56], [76, 56], [56, 140], [-56, 140]], '#a8763a', { stroke: OLIVE, lw: 4.5 });
  fillShape(c, [[-58, 140], [56, 140], [34, 196], [-34, 196]], '#9c6a30', { stroke: OLIVE, lw: 4.5 });
  // growth arcs inside the costals
  c.save(); c.strokeStyle = 'rgba(201,123,82,0.5)'; c.lineWidth = 4;
  for (const [gx, gy, gr] of [[-150, -70, 42], [-146, 44, 40], [150, -70, 42], [146, 44, 40]]) {
    c.beginPath(); c.arc(gx, gy, gr, 0.5, Math.PI * 1.6); c.stroke();
  }
  c.restore();
  ell(c, -170, -150, 130, 62, 'rgba(255,240,190,0.20)', 1, -0.4);
  ell(c, 190, 120, 110, 70, 'rgba(201,123,82,0.18)', 1, -0.5);
  // glowing crack-seam of light along the spinal column
  c.save(); c.globalAlpha = 0.45 + 0.35 * glow; c.strokeStyle = '#ffe9a8'; c.lineWidth = 6; c.lineCap = 'round';
  c.beginPath(); c.moveTo(-6, -200); c.lineTo(4, -110); c.stroke();
  c.beginPath(); c.lineTo(-4, -20); c.stroke();
  c.beginPath(); c.lineTo(6, 70); c.stroke();
  c.restore();
  // carved spiral glyphs
  c.save(); c.strokeStyle = 'rgba(110,69,25,0.85)'; c.lineWidth = 5;
  c.beginPath(); c.arc(6, 52, 34, 0, Math.PI * 1.7); c.stroke();
  c.beginPath(); c.arc(6, 52, 16, Math.PI * 0.5, Math.PI * 2.2); c.stroke(); c.restore();
  c.save(); c.strokeStyle = 'rgba(230,184,92,0.8)'; c.lineWidth = 4;
  c.beginPath(); c.arc(-196, 168, 24, 0.4, Math.PI * 1.8); c.stroke();
  c.beginPath(); c.arc(228, -150, 22, Math.PI * 0.8, Math.PI * 2.3); c.stroke(); c.restore();
  c.restore();
  // rim: olive contour + cream rim-light arc on the top-right edge
  c.save(); c.translate(cx, cy); c.rotate(rot);
  c.beginPath(); c.ellipse(0, 0, rx + 18, ry + 16, 0, 0, Math.PI * 2);
  c.strokeStyle = OLIVE; c.lineWidth = 9; c.stroke();
  c.save(); c.globalAlpha = 0.55 + 0.35 * glow; c.strokeStyle = '#ffe9a8'; c.lineWidth = 8;
  c.beginPath(); c.ellipse(0, 0, rx + 8, ry + 6, 0, Math.PI * 1.05, Math.PI * 1.62); c.stroke(); c.restore();
  for (let i = 0; i < 13; i++) {
    const a = Math.PI * (0.08 + i * 0.085);
    strokePts(c, [[Math.cos(a) * (rx - 4), Math.sin(a) * (ry - 4)], [Math.cos(a) * (rx + 20), Math.sin(a) * (ry + 18)]], '#6e4519', 6, { smooth: false });
  }
  c.restore();
}
function drawForeground(c, t) {
  const grip = 0.5 + 0.5 * Math.sin(t * 1.6); // subtle firming pulse of the grip (deterministic)
  // HUGE crimson sleeve mass filling the left edge (oversized for the blur)
  fillShape(c, [[-420, -260], [300, -260], [430, 20], [540, 300], [620, 540], [590, 760], [430, 980], [240, 1260], [-420, 1340]], P.crimson, { lw: 6, smooth: true });
  fillShape(c, [[-420, 1340], [240, 1260], [430, 980], [470, 820], [180, 900], [-420, 1080]], P.crimsonDark, { stroke: null, smooth: true });
  fillShape(c, [[300, -260], [430, 20], [540, 300], [470, 330], [330, 60], [240, -260]], P.crimsonBright, { stroke: null, smooth: true, alpha: 0.85 });
  // sleeve fold shadows (broad cel bands — they survive the Gaussian blur as form)
  strokePts(c, [[60, -120], [210, 260], [300, 620], [360, 980]], 'rgba(79,29,21,0.65)', 26, { smooth: true });
  strokePts(c, [[330, -160], [430, 220], [500, 560]], 'rgba(181,40,40,0.55)', 20, { smooth: true });
  rimStroke(c, [[430, 20], [540, 300], [620, 540]], 11, 0.8, true);
  // tapered forearm sleeve reaching diagonally to the wrist ABOVE the shell's top-right rim
  fillShape(c, [[400, -40], [540, 220], [700, 390], [768, 452], [668, 548], [520, 392], [420, 200], [330, -40]], P.crimson, { lw: 5, smooth: true });
  fillShape(c, [[540, 220], [700, 390], [668, 548], [560, 400]], '#641616', { stroke: null, smooth: true });
  rimStroke(c, [[540, 220], [700, 390], [768, 452]], 9, 0.85, true);
  strokePts(c, [[420, 200], [520, 392], [668, 548]], OLIVE, 5, { smooth: true, alpha: 0.8 });
  // skin wrist + palm emerging BEHIND the shell's right side (crescent visible right of the rim)
  fillShape(c, [[692, 392], [776, 448], [812, 566], [742, 618], [656, 522]], P.skinLight, { lw: 5, smooth: true });
  ell(c, SHELL.x + 392, SHELL.y - 12, 82, 152, P.skinLight, 1, -0.22, SKINSTROKE, 5);
  ell(c, SHELL.x + 404, SHELL.y + 30, 46, 96, P.skinMid, 0.55, -0.22);
  // gold cuff band across the forearm, drawn OVER the wrist (visible above the rim)
  c.save(); c.translate(648, 392); c.rotate(0.64);
  fillShape(c, [[-32, -98], [32, -98], [32, 98], [-32, 98]], P.gold, { lw: 5 });
  fillShape(c, [[-32, -98], [-8, -98], [-8, 98], [-32, 98]], '#c98f45', { stroke: null });
  c.save(); tracePoly(c, [[-32, -98], [32, -98], [32, 98], [-32, 98]]); c.clip();
  drawMeanderBand(c, -30, -84, 60, 38, '#6e4519', 4);
  drawMeanderBand(c, -30, 46, 60, 38, '#6e4519', 4);
  c.restore(); c.restore();
  // the relic itself
  drawShellFG(c, t);
  // diagonal golden light-beam / relic edge cutting toward lower-right (ref's blade diagonal)
  const beamGlow = 0.75 + 0.25 * Math.sin(t * 2.2);
  c.save();
  const bg2 = c.createLinearGradient(SHELL.x + 240, SHELL.y - 80, 1380, 1240);
  bg2.addColorStop(0, `rgba(255,233,168,${0.7 * beamGlow})`);
  bg2.addColorStop(0.55, `rgba(230,184,92,${0.45 * beamGlow})`);
  bg2.addColorStop(1, 'rgba(230,184,92,0)');
  c.fillStyle = bg2;
  c.beginPath();
  c.moveTo(SHELL.x + 252, SHELL.y - 160); c.lineTo(SHELL.x + 340, SHELL.y - 36);
  c.lineTo(1420, 1260); c.lineTo(1040, 1260); c.closePath(); c.fill();
  c.strokeStyle = `rgba(255,246,200,${0.55 * beamGlow})`; c.lineWidth = 6; c.lineCap = 'round';
  c.beginPath(); c.moveTo(SHELL.x + 300, SHELL.y - 96); c.lineTo(1240, 1240); c.stroke();
  c.restore();
  // fingers curling OVER the right rim onto the shell face: thick outlined capsules
  // rooted in the palm crescent (base outside the rim -> tip on the face), knuckles at the rim
  const squeeze = 1 - 0.04 * ss(1.5, 5.0, t) - 0.012 * grip;
  const fingerCapsule = (baseX, baseY, tipX, tipY, wdt) => {
    strokePts(c, [[baseX, baseY], [tipX, tipY]], '#7a4a26', wdt + 11, { smooth: false });
    strokePts(c, [[baseX, baseY], [tipX, tipY]], P.skinLight, wdt, { smooth: false });
    const dx = tipX - baseX, dy = tipY - baseY, len = Math.hypot(dx, dy) || 1;
    const px = -dy / len * (wdt * 0.18), py = dx / len * (wdt * 0.18);
    strokePts(c, [[baseX + px, baseY + py], [tipX + px * 0.6, tipY + py * 0.6]], 'rgba(225,148,99,0.7)', wdt * 0.4, { smooth: false });
    ell(c, tipX - dx / len * 16, tipY - dy / len * 16, 13, 9, 'rgba(143,74,36,0.55)', 1, Math.atan2(dy, dx)); // nail bed
  };
  for (let i = 0; i < 4; i++) {
    const a = -0.62 + i * 0.44;
    const rxp = SHELL.x + Math.cos(a) * (SHELL.rx - 4) * squeeze;
    const ryp = SHELL.y + Math.sin(a) * (SHELL.ry - 4) * squeeze;
    fingerCapsule(rxp + Math.cos(a) * 44, ryp + Math.sin(a) * 44, rxp - Math.cos(a) * 104, ryp - Math.sin(a) * 104, 44);
  }
  // thumb pressing the shell face (lower right, from the palm up-left onto the plates)
  fingerCapsule(SHELL.x + 322, SHELL.y + 196, SHELL.x + 168, SHELL.y + 128, 52);
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 7.5);
  ctx.fillStyle = '#17120d'; ctx.fillRect(0, 0, W, H);

  // RACK FOCUS (ref #10->#11): foreground 14px -> 6px, background 0px -> 4px
  const fgBlur = lerp(14, 6, ss(0.9, 5.2, tt));
  const bgBlur = lerp(0, 4, ss(1.4, 6.2, tt));
  // slow rightward camera pan revealing the attendant (bg parallaxes more than the fg hand)
  const pan = ss(0, 7.5, tt);
  const enterP = ss(0.55, 3.35, tt);
  const bowP = ss(3.55, 5.35, tt) * (1 - 0.13 * ss(6.55, 7.5, tt)); // deep bow, held with the faintest lift

  // background plane: doorway + attendant (razor-sharp at s=1, softening as focus pulls to the shell)
  const bgS = 1 - 0.84 * (bgBlur / 4);
  drawScaledLayer(bgLayer, bgS, (c) => {
    const push = 1.0 + 0.035 * ss(0, 7.5, tt);
    c.translate(W / 2, H / 2); c.scale(push, push); c.translate(-W / 2, -H / 2);
    c.translate(-175 * pan, 0);
    drawDoorway(c, tt);
    drawAttendant(c, tt, enterP, bowP);
  });

  // shared warm haze between planes (keeps the split-frame readable)
  hazeBand(ctx, 1150, 430, 1050, 150, 0.10 + 0.05 * ss(1.0, 5.0, tt));

  // foreground plane: sleeve + gripping hand + shell + golden beam (huge, soft-focus)
  const fgS = clamp(0.62 / Math.max(fgBlur, 1), 0.04, 0.12);
  drawScaledLayer(fgLayer, fgS, (c) => {
    c.translate(-28 * pan, 0);
    drawForeground(c, tt);
  });

  // doorway spill light washing over the lower-right foreground edge
  const spill = ctx.createLinearGradient(700, 1080, 1920, 300);
  spill.addColorStop(0, 'rgba(251,238,196,0)'); spill.addColorStop(1, `rgba(251,238,196,${0.10 + 0.06 * ss(2.0, 6.0, tt)})`);
  ctx.fillStyle = spill; ctx.fillRect(0, 0, W, H);

  // caption fades in as the bow is held (NFC, Times — no letter-spacing)
  const capA = ss(5.15, 6.15, tt);
  if (capA > 0.02) {
    label(ctx, 'Người gác Mai Rùa cúi đầu thề nguyện', 960, 1026, {
      size: 33, color: '#fbf5d9', shadow: 'rgba(40,16,8,0.75)', align: 'center', alpha: capA * 0.96, weight: 700,
    });
  }

  // gentle vignette to seat the drama frame
  const vg = ctx.createRadialGradient(960, 540, 640, 960, 540, 1380);
  vg.addColorStop(0, 'rgba(20,10,4,0)'); vg.addColorStop(1, 'rgba(20,10,4,0.26)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);

  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
