// hbt-s10 "Tưởng Giới — Bảng Tên & Credit" — Hai Bà Trưng flat-vector motion comic, final shot.
// 1920x1080, 24 fps, 6.0 s. Deterministic: window.renderAt(t) is a pure function of t
// (no Math.random, no Date). Homage to ref #01 (Vinamation logo on warm paper) and
// ref #20 (clean white credit typography on pitch black).
// 0.0-0.6 fade from black onto parchment card -> 0.4-2.6 sun-tortoise emblem paints on,
// title lines fade/rise in -> hold to 3.4 -> 3.4-4.4 gentle dissolve to pitch-black
// credit block -> credits fade softly to black by 6.0. Static camera throughout.
import {
  PALETTE as P, clamp, lerp, drawMeanderBand, drawCornerBadge,
} from '../../shared/comic-engine.js';

const W = 1920, H = 1080;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');
const OLIVE = P.oliveContour;
// Times New Roman first: s01 rev1 proved Georgia lacks Ề/Ắ/Ồ glyphs in headless Chromium,
// which split Vietnamese tone marks. Arial/Segoe UI carry Vietnamese for the sans credits.
const SERIF = '"Times New Roman","Georgia","Times",serif';
const SANS = 'Arial,"Segoe UI","Helvetica Neue",sans-serif';
const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };

// NFC-normalize every string and NEVER apply canvas letterSpacing: Chrome splits
// Vietnamese vowel+tone clusters under letter-spacing (seen on MỎ/ẮC/HỒ in s01 rev1).
function text(c, txt, x, y, { font, color, alpha = 1, align = 'center' }) {
  c.save();
  c.globalAlpha = alpha;
  c.font = font;
  c.textAlign = align;
  c.textBaseline = 'middle';
  try { c.letterSpacing = '0px'; } catch (e) { /* older canvas */ }
  c.fillStyle = color;
  c.fillText(String(txt).normalize('NFC'), x, y);
  c.restore();
}
function ell(c, x, y, rx, ry, fill, { alpha = 1, rot = 0, stroke = null, lw = 3 } = {}) {
  c.save(); c.globalAlpha = alpha; c.fillStyle = fill;
  c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); c.fill();
  if (stroke) { c.strokeStyle = stroke; c.lineWidth = lw; c.stroke(); }
  c.restore();
}
function poly(c, pts, fill, { alpha = 1, stroke = OLIVE, lw = 3 } = {}) {
  c.save(); c.globalAlpha = alpha;
  c.beginPath();
  pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])));
  c.closePath(); c.fillStyle = fill; c.fill();
  if (stroke && lw > 0) { c.strokeStyle = stroke; c.lineWidth = lw; c.lineJoin = 'round'; c.stroke(); }
  c.restore();
}
function diamond(c, x, y, r, fill, alpha = 1) {
  poly(c, [[x, y - r], [x + r, y], [x, y + r], [x - r, y]], fill, { alpha, stroke: null });
}
function spiral(c, x, y, r, color, alpha, lw = 3.5) {
  c.save(); c.globalAlpha = alpha; c.strokeStyle = color; c.lineWidth = lw; c.lineCap = 'round';
  c.beginPath(); c.arc(x, y, r, 0.4, Math.PI * 1.75); c.stroke();
  c.beginPath(); c.arc(x, y, r * 0.52, Math.PI * 1.1, Math.PI * 2.3); c.stroke();
  c.restore();
}

// ---------------- CRIMSON-GOLD ĐÔNG SƠN SUN-TORTOISE EMBLEM ----------------
// Top-down tortoise inside a Dong Son sun disc. Painting-on is driven by four
// deterministic progress values: rays -> ring sweep -> disc -> tortoise -> detail.
function drawEmblem(c, cx, cy, R, t) {
  const pRay = ss(0.4, 1.9, t);
  const pRing = ss(0.55, 2.05, t);
  const pDisc = ss(0.85, 1.6, t);
  const pTort = ss(1.05, 2.25, t);
  const pDetail = ss(1.55, 2.6, t);
  const ringR = R * 0.78;        // 211 at R=270
  const discR = R * 0.66;        // 178

  // soft warm halo behind the disc (flat, gentle — parchment stays crisp)
  c.save(); c.globalAlpha = pDisc * 0.5;
  const halo = c.createRadialGradient(cx, cy, ringR * 0.5, cx, cy, R * 1.35);
  halo.addColorStop(0, 'rgba(230,184,92,0.20)');
  halo.addColorStop(1, 'rgba(230,184,92,0)');
  c.fillStyle = halo; c.fillRect(cx - R * 1.4, cy - R * 1.4, R * 2.8, R * 2.8);
  c.restore();

  // sun rays: 14 alternating long/short pointed rays, revealed one by one clockwise.
  // Wide bases tucked under the ring (r0 inside ringR) so they read as a Dong Son sunburst, not thorns.
  const N = 14;
  for (let i = 0; i < N; i++) {
    const local = clamp(pRay * N - i, 0, 1);
    if (local <= 0.01) continue;
    const a = -Math.PI / 2 + (i / N) * Math.PI * 2;
    const long = i % 2 === 0;
    const r0 = ringR - 20;
    const r1 = (long ? R * 1.04 : R * 0.94) * (0.62 + 0.38 * local);
    const baseHalf = ringR * (long ? 0.115 : 0.095) * (0.5 + 0.5 * local);
    const bx = cx + Math.cos(a) * r0, by = cy + Math.sin(a) * r0;
    const tx = cx + Math.cos(a) * r1, ty = cy + Math.sin(a) * r1;
    const px = Math.cos(a + Math.PI / 2), py = Math.sin(a + Math.PI / 2);
    poly(c, [[bx + px * baseHalf, by + py * baseHalf],
             [tx, ty],
             [bx - px * baseHalf, by - py * baseHalf]],
      long ? P.crimson : P.goldBright,
      { alpha: local, stroke: OLIVE, lw: 2.5 });
  }

  // outer rings painting on as a sweeping arc (gold stroke, then crimson hairline)
  if (pRing > 0.01) {
    c.save(); c.globalAlpha = Math.min(1, pRing * 1.6);
    c.strokeStyle = P.gold; c.lineWidth = 11; c.lineCap = 'round';
    c.beginPath(); c.arc(cx, cy, ringR, -Math.PI / 2, -Math.PI / 2 + pRing * Math.PI * 2); c.stroke();
    c.strokeStyle = P.crimson; c.lineWidth = 4;
    c.beginPath(); c.arc(cx, cy, ringR - 14, -Math.PI / 2, -Math.PI / 2 + pRing * Math.PI * 2); c.stroke();
    c.restore();
  }
  // rim dots on the gold ring (fade in with the detail pass)
  if (pDetail > 0.01) {
    for (let i = 0; i < 28; i++) {
      const a = (i / 28) * Math.PI * 2;
      ell(c, cx + Math.cos(a) * ringR, cy + Math.sin(a) * ringR, 4.2, 4.2, P.crimsonDark,
        { alpha: pDetail * 0.9 });
    }
  }

  // inner disc
  if (pDisc > 0.01) {
    ell(c, cx, cy, discR, discR, P.creamLight, { alpha: pDisc, stroke: OLIVE, lw: 4 });
    ell(c, cx - discR * 0.3, cy - discR * 0.38, discR * 0.42, discR * 0.26, 'rgba(255,255,255,0.35)',
      { alpha: pDisc * 0.7, rot: -0.5 });
  }

  // tortoise (top-down), growing subtly as it paints on
  if (pTort > 0.01) {
    const sc = 0.92 + 0.08 * pTort;
    c.save();
    c.translate(cx, cy); c.scale(sc, sc); c.translate(-cx, -cy);
    c.globalAlpha = pTort;
    const shellRx = discR * 0.60, shellRy = discR * 0.68, sy = cy + 8;

    // four legs splayed from under the shell: centres tucked inside the shell rim
    // (shell drawn over their inner halves), long axis pointing radially outward
    for (const [lx, ly] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
      const rot = Math.atan2(ly * shellRy, lx * shellRx);
      ell(c, cx + lx * shellRx * 0.80, sy + ly * shellRy * 0.64, shellRx * 0.36, shellRx * 0.19,
        P.crimson, { alpha: pTort, rot, stroke: OLIVE, lw: 3 });
    }
    // tail at the south rim
    poly(c, [[cx - 13, sy + shellRy * 0.92], [cx + 13, sy + shellRy * 0.92], [cx, sy + shellRy * 1.14]],
      P.crimsonDark, { alpha: pTort, lw: 2.5 });

    // shell base with crimson rim + olive contour (two rings so the rim reads flat-cel)
    ell(c, cx, sy, shellRx + 9, shellRy + 9, P.crimson, { alpha: pTort, stroke: OLIVE, lw: 3.5 });
    ell(c, cx, sy, shellRx, shellRy, P.gold, { alpha: pTort, stroke: OLIVE, lw: 3.5 });

    // scute plates clipped inside the shell: curved flank tones (offset ellipses, no hard
    // diagonal seams) under three tapered centre plates with olive divisions
    c.save();
    c.beginPath(); c.ellipse(cx, sy, shellRx, shellRy, 0, 0, Math.PI * 2); c.clip();
    c.globalAlpha = pTort;
    ell(c, cx - shellRx * 0.52, sy - shellRy * 0.1, shellRx * 0.62, shellRy * 1.02, '#c08a44', { alpha: pTort });
    ell(c, cx + shellRx * 0.58, sy + shellRy * 0.08, shellRx * 0.58, shellRy * 1.02, '#9c6a30', { alpha: pTort });
    ell(c, cx, sy + shellRy * 0.78, shellRx * 0.72, shellRy * 0.42, '#8a5a28', { alpha: pTort * 0.85 });
    // centre plates: tapering trapezoids, brightest at the front
    const plate = (y0, y1, wTop, wBot, fill) => poly(c, [
      [cx - shellRx * wTop, sy + shellRy * y0], [cx + shellRx * wTop, sy + shellRy * y0],
      [cx + shellRx * wBot, sy + shellRy * y1], [cx - shellRx * wBot, sy + shellRy * y1]],
      fill, { alpha: pTort, lw: 3 });
    plate(-0.97, -0.36, 0.20, 0.30, P.goldBright);
    plate(-0.36, 0.24, 0.30, 0.30, '#d9a84e');
    plate(0.24, 0.97, 0.30, 0.18, P.gold);
    ell(c, cx - shellRx * 0.45, sy - shellRy * 0.5, shellRx * 0.34, shellRy * 0.2,
      'rgba(255,240,190,0.35)', { alpha: pTort * 0.8, rot: -0.4 });
    c.restore();
    // inner crimson rim line inside the shell edge
    c.save(); c.globalAlpha = pTort; c.strokeStyle = P.crimson; c.lineWidth = 7;
    c.beginPath(); c.ellipse(cx, sy, shellRx - 8, shellRy - 8, 0, 0, Math.PI * 2); c.stroke();
    c.restore();

    // Đông Sơn spirals on the plates (detail pass)
    if (pDetail > 0.01) {
      spiral(c, cx, sy - shellRy * 0.66, 16, P.goldShadow, pDetail * 0.95);
      spiral(c, cx, sy - shellRy * 0.06, 16, P.goldShadow, pDetail * 0.95);
      spiral(c, cx, sy + shellRy * 0.52, 14, P.goldShadow, pDetail * 0.9);
      spiral(c, cx - shellRx * 0.66, sy + shellRy * 0.02, 11, P.crimsonDark, pDetail * 0.85, 3);
      spiral(c, cx + shellRx * 0.66, sy + shellRy * 0.02, 11, P.crimsonDark, pDetail * 0.85, 3);
      // cream rim-light on the upper-left shell edge
      c.save(); c.globalAlpha = pDetail * 0.85; c.strokeStyle = P.whiteRim; c.lineWidth = 5; c.lineCap = 'round';
      c.beginPath(); c.ellipse(cx, sy, shellRx - 5, shellRy - 5, 0, Math.PI * 1.08, Math.PI * 1.55); c.stroke();
      c.restore();
    }

    // head + neck north of the shell: elongated head, visible neck, small side-set eyes
    poly(c, [[cx - 21, sy - shellRy * 0.86], [cx + 21, sy - shellRy * 0.86],
             [cx + 26, sy - shellRy * 1.10], [cx - 26, sy - shellRy * 1.10]],
      P.crimsonDark, { alpha: pTort, lw: 2.5 });
    ell(c, cx, sy - shellRy * 1.20, 27, 40, P.crimson,
      { alpha: pTort, stroke: OLIVE, lw: 3.5 });
    ell(c, cx - 19, sy - shellRy * 1.24, 4.2, 4.2, P.whiteRim, { alpha: pTort * pDetail });
    ell(c, cx + 19, sy - shellRy * 1.24, 4.2, 4.2, P.whiteRim, { alpha: pTort * pDetail });
    ell(c, cx - 19, sy - shellRy * 1.24, 2.1, 2.1, '#241a12', { alpha: pTort * pDetail });
    ell(c, cx + 19, sy - shellRy * 1.24, 2.1, 2.1, '#241a12', { alpha: pTort * pDetail });
    ell(c, cx - 6, sy - shellRy * 1.38, 3, 3, P.crimsonDark, { alpha: pTort * pDetail });
    ell(c, cx + 6, sy - shellRy * 1.38, 3, 3, P.crimsonDark, { alpha: pTort * pDetail });
    ell(c, cx - 9, sy - shellRy * 1.34, 11, 6, 'rgba(255,249,234,0.45)', { alpha: pTort, rot: -0.4 });
    c.restore();
  }
}

// ---------------- PARCHMENT TITLE CARD ----------------
function drawParchmentCard(c, t) {
  c.fillStyle = P.parchment;
  c.fillRect(0, 0, W, H);

  // double rule border: olive outer, gold inner (print-card framing, ref #01 paper edge)
  c.save();
  c.strokeStyle = OLIVE; c.lineWidth = 4; c.strokeRect(34, 34, W - 68, H - 68);
  c.strokeStyle = P.gold; c.lineWidth = 2; c.strokeRect(50, 50, W - 100, H - 100);
  c.restore();
  for (const [x, y] of [[34, 34], [W - 34, 34], [34, H - 34], [W - 34, H - 34]]) {
    diamond(c, x, y, 10, P.crimson, 1);
  }

  // short Đông Sơn meander bands centred along the top and bottom inner rules
  c.save(); c.globalAlpha = ss(1.2, 2.2, t) * 0.9;
  drawMeanderBand(c, 660, 62, 600, 26, P.goldShadow, 3);
  c.restore();
  c.save(); c.globalAlpha = ss(1.2, 2.2, t) * 0.9;
  drawMeanderBand(c, 660, H - 88, 600, 26, P.goldShadow, 3);
  c.restore();

  // emblem beside the title
  drawEmblem(c, 545, H / 2, 288, t);

  // vertical gold divider with a crimson centre diamond
  const divA = ss(1.0, 1.9, t);
  if (divA > 0.01) {
    c.save(); c.globalAlpha = divA; c.strokeStyle = P.gold; c.lineWidth = 4; c.lineCap = 'round';
    c.beginPath(); c.moveTo(878, 330); c.lineTo(878, 750); c.stroke();
    c.restore();
    diamond(c, 878, 540, 13, P.crimson, divA);
    diamond(c, 878, 540, 6, P.whiteRim, divA);
  }

  // title block — whole-line fades only (never per-character: Vietnamese diacritics)
  const tx = 950;
  const rise1 = (1 - ss(0.9, 1.9, t)) * 22;
  text(c, 'TƯỞNG GIỚI', tx, 472 + rise1, {
    font: `700 130px ${SERIF}`, color: P.crimson,
    alpha: ss(0.9, 1.9, t), align: 'left',
  });
  // gold rule under the main title, growing left to right
  const ruleP = ss(1.25, 2.15, t);
  if (ruleP > 0.01) {
    c.save(); c.globalAlpha = ruleP; c.fillStyle = P.gold;
    c.fillRect(tx + 4, 552, 640 * ruleP, 6);
    c.restore();
    diamond(c, tx + 12, 555, 9, P.crimson, ruleP);
  }
  const rise2 = (1 - ss(1.4, 2.4, t)) * 18;
  text(c, 'ĐỨA CON TRỞ VỀ', tx, 628 + rise2, {
    font: `700 56px ${SERIF}`, color: '#7d4e24',
    alpha: ss(1.4, 2.4, t), align: 'left',
  });
  // meander band under the subtitle, tied to the emblem motif
  c.save(); c.globalAlpha = ss(1.7, 2.6, t) * 0.95;
  drawMeanderBand(c, tx + 4, 672, 430, 34, P.crimson, 4);
  c.restore();

  drawCornerBadge(c, W, H);
}

// ---------------- PITCH-BLACK CREDIT BLOCK (ref #20) ----------------
function drawCredits(c, t) {
  const aIn = ss(3.9, 4.7, t);
  const aOut = 1 - ss(5.45, 6.0, t); // fades softly to pure black at 6.0
  const a = aIn * aOut;
  if (a <= 0.01) return;
  c.fillStyle = '#000000';
  c.fillRect(0, 0, W, H);
  // small gold rule + diamond above the block (same motif as the card, quiet here)
  c.save(); c.globalAlpha = a * 0.9; c.fillStyle = P.gold;
  c.fillRect(W / 2 - 60, 430, 120, 4);
  c.restore();
  diamond(c, W / 2, 458, 8, P.goldBright, a);
  text(c, 'Chuyển thể từ tiểu thuyết của Nhất Quang', W / 2, 528, {
    font: `600 46px ${SANS}`, color: '#ffffff', alpha: a,
  });
  text(c, 'Motion Comic Teaser', W / 2, 600, {
    font: `400 36px ${SANS}`, color: '#e9e9e9', alpha: a * 0.92,
  });
  text(c, 'Vạn Tích Tribute', W / 2, 658, {
    font: `400 36px ${SANS}`, color: '#e9e9e9', alpha: a * 0.92,
  });
}

// ---------------- frame ----------------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 6);
  ctx.fillStyle = '#000000'; ctx.fillRect(0, 0, W, H);
  drawParchmentCard(ctx, tt); // includes drawCornerBadge; overlays below bury it on the black credits
  // 0.0-0.6 fade from black
  const fadeIn = 1 - ss(0, 0.6, tt);
  if (fadeIn > 0.01) { ctx.fillStyle = '#000000'; ctx.globalAlpha = fadeIn; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
  // 3.4-4.4 gentle dissolve to pitch black, then the credit block (badge is under the black: omitted on credits)
  const dissolve = ss(3.4, 4.4, tt);
  if (dissolve > 0.01) {
    ctx.fillStyle = '#000000'; ctx.globalAlpha = dissolve; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1;
  }
  drawCredits(ctx, tt);
};

window.renderAt(0);
window.SHOT_READY = true;
