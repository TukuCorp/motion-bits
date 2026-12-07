// hbt-s05 "Trao Mai Rùa & Giọt Nước Mắt" — Hai Bà Trưng flat-vector motion comic.
// 1920x1080, 24 fps, 4.5 s. Deterministic window.renderAt(t): pure function of t,
// no Math.random anywhere (all detail is formula-driven loops).
// Homage to ref #08 (sage sleeves present an object over crimson) -> #09 (tear ECU face):
//   0.00-2.25 ECU1 sage-green sleeves presenting the carved gold-bronze tortoise shell
//   2.25       clean hard cut
//   2.25-4.50 ECU2 Linh honey-lit face, eyes shut, finger wiping a single tear
import {
  PALETTE as P, clamp, lerp, easeOutCubic,
  drawCornerBadge, drawBlurredLayer,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const SKIN_D = '#8a4f2c';

// ---------------- generic helpers ----------------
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
    c.quadraticCurveTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2);
  }
  c.closePath();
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
function capsule(c, x, y, len, wid, rot, fill, stroke = SKIN_D, lw = 2.6) {
  c.save(); c.translate(x, y); c.rotate(rot);
  ell(c, 0, 0, len / 2, wid / 2, fill, 1, 0, stroke, lw);
  c.restore();
}
function arcStroke(c, x1, y1, cx, cy, x2, y2, w, col, alpha = 1) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = col; c.lineWidth = w;
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(x1, y1); c.quadraticCurveTo(cx, cy, x2, y2); c.stroke();
  c.restore();
}

// ================= ECU 1: TRAO MAI RÙA (0-2.25) =================
function drawShell(c, t, cx, cy) {
  const glow = 0.72 + 0.28 * Math.sin(t * 2.6);
  const rg = c.createRadialGradient(cx, cy, 30, cx, cy, 580 * glow);
  rg.addColorStop(0, 'rgba(255,238,170,0.70)'); rg.addColorStop(0.5, 'rgba(230,184,92,0.28)'); rg.addColorStop(1, 'rgba(230,184,92,0)');
  c.fillStyle = rg; c.fillRect(cx - 620, cy - 440, 1240, 880);
  c.save(); c.translate(cx, cy); c.rotate(-0.09);
  // side band (shell thickness) peeking below the dome
  ell(c, 0, 38, 458, 242, P.goldShadow, 1, 0, OLIVE, 6);
  c.save(); c.beginPath(); c.ellipse(0, 38, 458, 242, 0, 0, Math.PI * 2); c.clip();
  c.fillStyle = '#7d4e24'; c.fillRect(-480, 150, 960, 160);
  c.strokeStyle = 'rgba(60,38,14,0.55)'; c.lineWidth = 5; c.lineCap = 'square'; // subtle stamped dashes
  for (let x = -380; x <= 380; x += 76) {
    c.beginPath(); c.moveTo(x, 212); c.lineTo(x + 34, 212); c.stroke();
  }
  c.restore();
  // dome top
  ell(c, 0, 0, 458, 242, '#a8763a', 1, 0, OLIVE, 6);
  c.save(); c.beginPath(); c.ellipse(0, 0, 458, 242, 0, 0, Math.PI * 2); c.clip();
  // scute plates
  fillShape(c, [[-458, -70], [-230, -170], [-30, -190], [-20, -30], [-200, 10]], '#c08a44', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[-30, -190], [190, -168], [340, -110], [220, -6], [-20, -30]], '#96702f', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[340, -110], [458, -40], [380, 70], [220, -6]], '#b97b47', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[-458, -70], [-200, 10], [-180, 130], [-360, 160]], '#9c6a30', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[-200, 10], [-20, -30], [50, 110], [-180, 130]], '#c8914a', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[-20, -30], [220, -6], [200, 118], [50, 110]], '#a8763a', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[220, -6], [380, 70], [290, 180], [200, 118]], '#8a5a28', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[-180, 130], [50, 110], [90, 200], [-160, 214]], '#b97b47', { stroke: OLIVE, lw: 4 });
  fillShape(c, [[50, 110], [200, 118], [290, 180], [150, 212], [90, 200]], '#96702f', { stroke: OLIVE, lw: 4 });
  // central angular scute over the seam star, so plates read as plates not pie slices
  fillShape(c, [[-138, -38], [-58, -80], [62, -72], [140, -18], [108, 62], [0, 90], [-108, 58]], '#b07f3c', { stroke: OLIVE, lw: 4.5 });
  fillShape(c, [[-138, -38], [-58, -80], [0, -16], [-120, 6]], 'rgba(230,184,92,0.45)', { stroke: null });
  // rim motif: large angular meander steps walking the inner rim, following the ellipse tangent
  for (let i = 0; i < 16; i++) {
    const a = (i / 16) * Math.PI * 2;
    const px = Math.cos(a) * 412, py = Math.sin(a) * 202;
    c.save(); c.translate(px, py); c.rotate(a + Math.PI / 2);
    c.strokeStyle = 'rgba(110,69,25,0.6)';
    c.lineWidth = 6; c.lineCap = 'square';
    c.beginPath(); c.moveTo(-20, 14); c.lineTo(-20, -12); c.lineTo(6, -12); c.lineTo(6, 4); c.lineTo(19, 4); c.stroke();
    c.restore();
  }
  // glowing spiral emblem at the centre plate
  c.save(); c.strokeStyle = '#ffe9a8'; c.lineWidth = 6; c.lineCap = 'round';
  c.globalAlpha = 0.5 + 0.5 * glow;
  c.beginPath(); c.arc(0, 2, 44, 0.3, Math.PI * 1.75); c.stroke();
  c.beginPath(); c.arc(0, 2, 21, Math.PI * 0.4, Math.PI * 2.2); c.stroke();
  c.restore();
  // carved oracle-crack rune clusters (branching ticks + dot), NOT letterforms
  c.save(); c.strokeStyle = '#fff3c4'; c.lineWidth = 4.5; c.lineCap = 'round';
  c.globalAlpha = 0.30 + 0.55 * glow;
  const rune = (x, y, rot) => {
    c.save(); c.translate(x, y); c.rotate(rot);
    // small glowing spiral emblem carved into the plate (reads as motif, not a glyph)
    c.beginPath(); c.arc(0, 0, 15, 0.4, Math.PI * 1.7); c.stroke();
    c.beginPath(); c.arc(0, 0, 7, Math.PI * 0.5, Math.PI * 2.1); c.stroke();
    ell(c, 0, 0, 3, 3, '#fff9ea', 1);
    c.restore();
  };
  rune(-278, -74, 0.2); rune(282, -60, -0.3); rune(-152, 128, 0.5); rune(168, 118, -0.15);
  c.restore();
  c.restore(); // unclip dome
  // rim-light arcs only (no filled sheen blob)
  c.save(); c.strokeStyle = 'rgba(255,249,234,0.9)'; c.lineWidth = 6;
  c.beginPath(); c.ellipse(0, 0, 448, 232, 0, Math.PI * 1.1, Math.PI * 1.5); c.stroke();
  c.restore();
  c.restore(); // unrotate
}

function drawECU1(c, t) {
  const pan = lerp(-16, 20, clamp(t / 2.25, 0, 1));
  const lift = -12 * (1 - easeOutCubic(clamp(t / 0.7, 0, 1))) + Math.sin(t * 1.7) * 2.5;
  c.save(); c.translate(pan, 0);
  // background (soft blurred plane): warm parchment above
  drawBlurredLayer(c, 5, (cc) => {
    const g = cc.createLinearGradient(0, 0, 1400, 1080);
    g.addColorStop(0, '#f9e3b0'); g.addColorStop(0.45, '#f2c184'); g.addColorStop(1, '#dd9a62');
    cc.fillStyle = g; cc.fillRect(-80, -40, 2080, 1160);
    fillShape(cc, [[-60, 300], [900, 120], [1180, 300], [120, 560]], 'rgba(255,240,195,0.35)', { stroke: null });
    fillShape(cc, [[-60, 560], [760, 330], [980, 470], [160, 760]], 'rgba(255,228,170,0.22)', { stroke: null });
  });
  // crimson floor: straight diagonal carpet edge with a sheen strip along it
  const fg = c.createLinearGradient(0, 560, 400, 1080);
  fg.addColorStop(0, '#9c1e20'); fg.addColorStop(1, '#571214');
  tracePoly(c, [[-60, 1120], [-60, 720], [560, 618], [1130, 540], [1250, 620], [1140, 1120]]);
  c.fillStyle = P.crimson; c.fill();
  c.save(); tracePoly(c, [[-60, 1120], [-60, 720], [560, 618], [1130, 540], [1250, 620], [1140, 1120]]); c.clip();
  c.fillStyle = fg; c.fillRect(-80, 520, 1420, 600);
  c.fillStyle = 'rgba(79,29,21,0.55)'; c.fillRect(-80, 700, 1420, 420);
  fillShape(c, [[-60, 720], [560, 618], [1130, 540], [1145, 585], [560, 662], [-60, 762]], 'rgba(181,40,40,0.35)', { stroke: null });
  c.restore();
  strokePts(c, [[-40, 712], [560, 610], [1130, 532], [1240, 612]], 'rgba(37,39,26,0.6)', 4, { smooth: false });

  // presenter torso (right, cropped by frame edge like ref #08)
  fillShape(c, [[1260, -40], [1980, -40], [1980, 1120], [1290, 1120], [1205, 700], [1215, 320]], P.sageGreen, { stroke: OLIVE, lw: 5, smooth: true });
  fillShape(c, [[1580, -40], [1980, -40], [1980, 1120], [1640, 1120], [1600, 500]], P.sageDark, { stroke: null, smooth: true });
  fillShape(c, [[1260, -40], [1440, -40], [1420, 420], [1280, 560], [1215, 320]], P.sageLight, { stroke: null, alpha: 0.7, smooth: true });
  fillShape(c, [[1490, 620], [1560, 640], [1540, 1120], [1470, 1120]], 'rgba(31,58,35,0.55)', { stroke: null });
  fillShape(c, [[1700, 200], [1760, 240], [1730, 760], [1680, 720]], 'rgba(31,58,35,0.45)', { stroke: null });
  fillShape(c, [[1360, 650], [1420, 680], [1400, 1080], [1345, 1060]], 'rgba(255,249,234,0.22)', { stroke: null });
  // (inner garment omitted: a smooth blob there read as an egg against the sage)

  c.save(); c.translate(0, lift);
  // upper presenting arm: wide sage sleeve reaching left, its end tucked BEHIND the shell
  const sleevePts = [[1330, 20], [980, 96], [640, 150], [552, 210], [560, 330], [830, 360], [1180, 360], [1330, 300]];
  fillShape(c, sleevePts, P.sageLight, { stroke: OLIVE, lw: 5, smooth: true });
  fillShape(c, [[1330, 300], [1180, 360], [830, 360], [700, 340], [900, 250], [1330, 180]], P.sageGreen, { stroke: null, smooth: true });
  strokePts(c, [[1120, 150], [1030, 300]], 'rgba(42,69,46,0.6)', 6, { smooth: false });
  strokePts(c, [[880, 190], [820, 330]], 'rgba(42,69,46,0.45)', 5, { smooth: false });
  // cream rim-light clipped INSIDE the sleeve silhouette along its top edge
  c.save(); traceSmooth(c, sleevePts); c.clip();
  strokePts(c, [[640, 150], [980, 96], [1330, 20]], P.whiteRim, 16, { alpha: 0.9, smooth: true });
  c.restore();
  // THE SHELL (both arms disappear behind it: presented from behind/below)
  drawShell(c, t, 905, 478);
  // cupped palm strip following the front rim from below, fingers merging into it
  fillShape(c, [[618, 688], [720, 744], [900, 768], [1078, 732], [1100, 682], [900, 714], [700, 702]], P.skinMid, { stroke: SKIN_D, lw: 3, smooth: true });
  // wide fingers straddling the front rim edge (tops over the dome, bases in the palm)
  const gripFinger = (x, y, rot, col) => {
    capsule(c, x, y + 5, 116, 54, rot, P.skinMid);
    capsule(c, x, y, 112, 52, rot, col);
  };
  gripFinger(672, 678, Math.PI / 2 - 0.32, P.skinLight);
  gripFinger(752, 700, Math.PI / 2 - 0.16, P.skinLight);
  gripFinger(832, 710, Math.PI / 2 + 0.0, P.skinLight);
  gripFinger(912, 700, Math.PI / 2 + 0.16, P.skinLight);
  gripFinger(992, 678, Math.PI / 2 + 0.32, P.skinLight);
  // knuckle crease ticks
  strokePts(c, [[660, 666], [686, 682]], 'rgba(138,79,44,0.5)', 3.5, { smooth: false });
  strokePts(c, [[820, 698], [848, 710]], 'rgba(138,79,44,0.5)', 3.5, { smooth: false });
  c.restore(); // lift

  drawBlurredLayer(c, 7, (cc) => { // soft foreground sage blur, bottom-right DOF plane
    fillShape(cc, [[1720, 1120], [1780, 870], [1980, 810], [1980, 1120]], P.sageDark, { stroke: null, alpha: 0.9 });
  });
  c.restore();
}

// ================= ECU 2: LINH'S TEAR (2.25-4.5) =================
// Authored in a ~960-wide head space, then scaled up (1.52 x 1.22 about (960,480))
// so the face becomes a true tight ECU filling the frame like ref #09.
function drawHand(c, lt) {
  const wipe = ss(0.35, 1.1, lt);
  const settle = ss(1.1, 2.0, lt);
  const dx = -wipe * 26 + settle * 12;
  const dy = wipe * 12 + settle * 24;
  c.save(); c.translate(dx, dy);
  // forearm diagonal from bottom-right corner
  fillShape(c, [[1400, 700], [1600, 820], [1980, 1090], [1980, 810], [1620, 600], [1480, 580]], P.skinMid, { stroke: SKIN_D, lw: 4, smooth: true });
  fillShape(c, [[1480, 580], [1620, 600], [1980, 810], [1980, 740], [1600, 550]], P.skinLight, { stroke: null, smooth: true, alpha: 0.8 });
  // INDEX finger first (diagonal up-left), its knuckle end buried under the hand back
  capsule(c, 1227, 522, 185, 46, 0.27, P.skinLight);
  // back of hand: smooth cel mass with a flatter top edge over the right cheek
  fillShape(c, [[1246, 586], [1278, 520], [1360, 494], [1448, 500], [1506, 556], [1522, 650], [1490, 730], [1400, 776], [1310, 758], [1252, 700], [1232, 640]], P.skinLight, { stroke: SKIN_D, lw: 4, smooth: true });
  // curled fingers: silhouette bumps in the hand's own tone merging into its left edge
  ell(c, 1258, 612, 42, 28, P.skinLight, 1, 0.5);
  ell(c, 1278, 672, 40, 26, P.skinLight, 1, 0.46);
  ell(c, 1308, 728, 38, 25, P.skinLight, 1, 0.42);
  ell(c, 1152, 502, 11, 8, 'rgba(255,249,234,0.75)', 1, 0.27); // nail at the fingertip
  c.restore();
}

function drawECU2(c, t) {
  const lt = t - 2.25;
  const push = 1.0 + 0.022 * clamp(lt / 2.25, 0, 1);
  c.save();
  c.translate(W / 2, H / 2); c.scale(push, push); c.translate(-W / 2, -H / 2);
  const bg = c.createLinearGradient(0, 0, 0, H);
  bg.addColorStop(0, '#fff6dc'); bg.addColorStop(0.5, '#f8dcab'); bg.addColorStop(1, '#efbe84');
  c.fillStyle = bg; c.fillRect(-140, -100, W + 280, H + 200);
  drawBlurredLayer(c, 9, (cc) => {
    ell(cc, 280, 240, 420, 190, 'rgba(255,244,205,0.55)', 1, -0.2);
    ell(cc, 1700, 840, 460, 230, 'rgba(232,170,105,0.45)', 1, 0.15);
    ell(cc, 1580, 170, 380, 170, 'rgba(255,238,190,0.4)', 1, 0.3);
  });
  c.save();
  c.translate(960, 480); c.scale(1.52, 1.22); c.translate(-960, -480);
  const breathe = Math.sin(lt * 1.4) * 2.2;
  c.save(); c.translate(0, breathe);
  // neck (chin shadow band only at its top) + collar sliver at the frame bottom
  fillShape(c, [[850, 840], [1070, 840], [1090, 1010], [830, 1010]], P.skinMid, { stroke: SKIN_D, lw: 3.5, smooth: true });
  fillShape(c, [[780, 1010], [845, 912], [960, 962], [1075, 912], [1140, 1010]], P.crimson, { stroke: OLIVE, lw: 4, smooth: true });
  strokePts(c, [[872, 930], [960, 972], [1048, 930]], P.gold, 5, { smooth: false });
  // back hair mass (dark bob ending at the jaw, no lobes below the ears)
  const backHair = [[572, 300], [600, 110], [740, 10], [960, -30], [1190, 10], [1320, 120], [1348, 330], [1330, 660], [1246, 726], [1180, 700], [1150, 420], [770, 420], [740, 700], [674, 726], [590, 660]];
  fillShape(c, backHair, '#15161c', { stroke: '#0b0b0c', lw: 4, smooth: true });
  // ears (before the face; peeking outside its silhouette, tucked under the bob)
  ell(c, 632, 578, 34, 54, P.skinLight, 1, -0.1, SKIN_D, 3.5);
  ell(c, 630, 574, 12, 22, 'rgba(184,106,66,0.32)', 1, -0.1);
  ell(c, 1302, 574, 36, 58, P.skinMid, 1, 0.08, SKIN_D, 3);
  // FACE: sleek tapered jaw, honey tones
  const face = [[648, 330], [680, 210], [800, 140], [960, 128], [1120, 140], [1242, 215], [1272, 340], [1262, 560], [1200, 730], [1088, 852], [960, 890], [832, 852], [720, 730], [658, 560]];
  fillShape(c, face, P.skinLight, { stroke: SKIN_D, lw: 4, smooth: true });
  c.save(); traceSmooth(c, face); c.clip();
  // cel shadow kept to a narrow OUTER right cheek/jaw strip, soft alpha
  fillShape(c, [[1202, 200], [1242, 215], [1272, 340], [1262, 560], [1200, 730], [1088, 852], [1152, 660], [1206, 420]], 'rgba(225,148,99,0.35)', { stroke: null, smooth: true });
  c.restore();
  // No separate front locks: the back-hair mass frames the face directly (clean bob).
  // crimson headband over the crown: its top edge sits ABOVE the face's top edge (no skin strip)
  fillShape(c, [[644, 228], [712, 150], [850, 108], [1070, 108], [1208, 150], [1276, 228], [1236, 250], [1166, 192], [960, 178], [754, 192], [684, 250]], P.crimson, { stroke: OLIVE, lw: 4, smooth: true });
  fillShape(c, [[644, 228], [712, 150], [850, 108], [960, 102], [954, 182], [754, 192], [684, 250]], 'rgba(181,40,40,0.5)', { stroke: null, smooth: true });
  // bright cream rim-light clipped INSIDE the bob silhouette along its outer edges
  c.save(); traceSmooth(c, backHair); c.clip();
  strokePts(c, [[1320, 120], [1348, 330], [1330, 660]], P.whiteRim, 20, { alpha: 0.95, smooth: true });
  strokePts(c, [[600, 110], [572, 300], [590, 660]], P.whiteRim, 12, { alpha: 0.55, smooth: true });
  c.restore();
  // sorrowful brows: UP-arched strokes slanted inner-up (grief) — arcs, not lens shapes
  arcStroke(c, 722, 452, 812, 402, 902, 430, 13, '#1c1713');
  arcStroke(c, 1198, 452, 1108, 402, 1018, 430, 13, '#1c1713');
  // gently SHUT eyes: DOWN-bowed lash arcs (quadratic control deep below the ends)
  // with one faint lid crease above each — no flicks, no parallel under-eye lines
  arcStroke(c, 726, 480, 796, 502, 874, 484, 4.5, 'rgba(146,84,44,0.5)');
  arcStroke(c, 1194, 480, 1124, 502, 1046, 484, 4.5, 'rgba(146,84,44,0.5)');
  arcStroke(c, 714, 494, 796, 550, 878, 502, 12, '#17110a');
  arcStroke(c, 1206, 494, 1124, 550, 1042, 502, 12, '#17110a');
  // nose: short wide U-outline of the base with two soft nostril shadows inside it
  strokePts(c, [[945, 602], [930, 656], [941, 680], [960, 690], [979, 680], [990, 656], [975, 602]], 'rgba(138,79,44,0.6)', 4.5);
  ell(c, 948, 675, 8, 5, 'rgba(93,51,25,0.55)', 1, -0.2);
  ell(c, 972, 675, 8, 5, 'rgba(93,51,25,0.55)', 1, 0.2);
  // mouth: small downturned line only
  strokePts(c, [[892, 774], [960, 758], [1028, 774]], '#7d3327', 8);
  // --- the single glistening tear: present from the cut, wiped away lt 0.35-1.1
  const wipeP = ss(0.35, 1.1, lt);
  const tearA = 1 - ss(0.55, 1.1, lt);
  const slide = ss(0, 0.8, lt) * 8;
  const glint = 0.55 + 0.45 * Math.sin(lt * 4.2);
  if (tearA > 0.02) {
    const tx = 1136 - wipeP * 24, ty = 530 + slide + wipeP * 16;
    c.save(); c.globalAlpha = tearA;
    const squash = 1 + wipeP * 0.6;
    fillShape(c, [[tx, ty - 34 * squash], [tx + 17, ty + 2], [tx + 13, ty + 25], [tx, ty + 35], [tx - 13, ty + 25], [tx - 17, ty + 2]], '#ffffff', { stroke: 'rgba(146,84,44,0.5)', lw: 2.5, smooth: true, alpha: tearA });
    ell(c, tx - 5, ty + 12, 5, 8, '#fff9ea', tearA, 0.3);
    strokePts(c, [[tx - 22, ty - 8], [tx + 22, ty - 8]], '#ffffff', 3.5, { smooth: false, alpha: tearA * glint });
    strokePts(c, [[tx, ty - 26], [tx, ty + 17]], '#ffffff', 3.5, { smooth: false, alpha: tearA * glint });
    c.restore();
  }
  drawHand(c, lt);
  const touch = ss(0.3, 0.55, lt) * (1 - ss(0.95, 1.3, lt));
  if (touch > 0.03) {
    c.save();
    const sparkA = touch * (0.5 + 0.5 * Math.sin(lt * 9));
    strokePts(c, [[1096, 532], [1176, 532]], '#ffffff', 4, { smooth: false, alpha: sparkA });
    strokePts(c, [[1136, 494], [1136, 572]], '#ffffff', 4, { smooth: false, alpha: sparkA });
    c.restore();
  }
  c.restore(); // breathe
  c.restore(); // head-space scale
  const vg = c.createRadialGradient(960, 540, 660, 960, 540, 1400);
  vg.addColorStop(0, 'rgba(60,30,8,0)'); vg.addColorStop(1, 'rgba(60,30,8,0.18)');
  c.fillStyle = vg; c.fillRect(-140, -100, W + 280, H + 200);
  c.restore(); // push-in
}

// ================= frame =================
window.renderAt = (t) => {
  const tt = clamp(t, 0, 4.5);
  ctx.fillStyle = '#17120d'; ctx.fillRect(0, 0, W, H);
  if (tt < 2.25) drawECU1(ctx, tt);
  else drawECU2(ctx, tt); // clean hard cut at t=2.25 — no blend, per ref #08 -> #09
  drawCornerBadge(ctx, W, H);
};

window.renderAt(0);
window.SHOT_READY = true;
