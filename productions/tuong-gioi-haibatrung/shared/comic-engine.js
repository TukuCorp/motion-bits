/**
 * Shared Flat-Vector Motion Comic engine for Tưởng Giới v3 (Hai Bà Trưng / Vạn Tích style).
 * Crisp 2-3 tone cel fills, olive-brown contours, bright cream rim-lights,
 * herringbone/wave/dot map patterns, and shallow-DOF Gaussian rack-focus layers.
 */

export const PALETTE = {
  parchment: '#fbf5d9',
  creamLight: '#f6e7c1',
  skinLight: '#f1bb86',
  skinMid: '#e19463',
  skinShadow: '#b86a42',
  crimson: '#841a1c',
  crimsonDark: '#4f1d15',
  crimsonBright: '#b52828',
  sageGreen: '#446a48',
  sageLight: '#6a9c67',
  sageDark: '#2a452e',
  oliveContour: '#484a31',
  oliveDark: '#25271a',
  gold: '#b97b47',
  goldBright: '#e6b85c',
  goldShadow: '#7d4e24',
  cyanSky: '#caebe4',
  cyanMid: '#8ecbc0',
  navySea: '#122033',
  navyDeep: '#0c141f',
  black: '#0b0b0c',
  whiteRim: '#fff9ea',
};

export const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const easeInOutCubic = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export const easeOutCubic = (t) => 1 - Math.pow(1 - t, 3);

export function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Draw a cel-shaded polygon/path with olive contour and optional bright rim-light edge. */
export function drawCelShape(ctx, pathFn, {
  fill = PALETTE.crimson,
  stroke = PALETTE.oliveContour,
  lineWidth = 3,
  rimColor = null,
  rimOffsetX = 3,
  rimOffsetY = -2,
} = {}) {
  if (rimColor) {
    ctx.save();
    ctx.translate(rimOffsetX, rimOffsetY);
    ctx.beginPath();
    pathFn(ctx);
    ctx.fillStyle = rimColor;
    ctx.fill();
    ctx.restore();
  }
  ctx.save();
  ctx.beginPath();
  pathFn(ctx);
  ctx.fillStyle = fill;
  ctx.fill();
  if (stroke && lineWidth > 0) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = lineWidth;
    ctx.lineJoin = 'round';
    ctx.stroke();
  }
  ctx.restore();
}

/** Create repeating infographic patterns (herringbone land, dotted polity, wave sea) matching ref #03. */
export function createMapPatterns(ctx) {
  // 1. Red herringbone land pattern
  const hc = document.createElement('canvas');
  hc.width = 40;
  hc.height = 40;
  const hctx = hc.getContext('2d');
  hctx.fillStyle = '#5a1614';
  hctx.fillRect(0, 0, 40, 40);
  hctx.strokeStyle = '#75221e';
  hctx.lineWidth = 2.2;
  for (let y = -10; y < 50; y += 10) {
    hctx.beginPath();
    hctx.moveTo(0, y);
    hctx.lineTo(20, y + 10);
    hctx.lineTo(40, y);
    hctx.stroke();
  }

  // 2. Yellow dotted polity pattern
  const dc = document.createElement('canvas');
  dc.width = 24;
  dc.height = 24;
  const dctx = dc.getContext('2d');
  dctx.fillStyle = '#f2da7d';
  dctx.fillRect(0, 0, 24, 24);
  dctx.fillStyle = '#d4b24e';
  dctx.beginPath();
  dctx.arc(6, 6, 2.1, 0, Math.PI * 2);
  dctx.arc(18, 18, 2.1, 0, Math.PI * 2);
  dctx.fill();

  // 3. Navy wave sea pattern
  const wc = document.createElement('canvas');
  wc.width = 48;
  wc.height = 24;
  const wctx = wc.getContext('2d');
  wctx.fillStyle = PALETTE.navySea;
  wctx.fillRect(0, 0, 48, 24);
  wctx.strokeStyle = '#1f3652';
  wctx.lineWidth = 1.8;
  wctx.beginPath();
  wctx.arc(12, 24, 12, Math.PI, 0);
  wctx.arc(36, 24, 12, Math.PI, 0);
  wctx.arc(24, 12, 12, Math.PI, 0);
  wctx.stroke();

  return {
    herringbone: ctx.createPattern(hc, 'repeat'),
    dots: ctx.createPattern(dc, 'repeat'),
    waves: ctx.createPattern(wc, 'repeat'),
  };
}

/** Render a drawing callback onto a blurred layer for shallow-DOF / rack-focus shots (ref #05, #10-#13). */
export function drawBlurredLayer(ctx, blurPx, drawFn) {
  ctx.save();
  if (blurPx > 0.25) {
    ctx.filter = `blur(${blurPx.toFixed(1)}px)`;
  }
  drawFn(ctx);
  ctx.restore();
}

/** Draw Đông Sơn geometric spiral-meander emblem (used on armor, tortoise shell, and map borders). */
export function drawMeanderBand(ctx, x, y, w, h, color = PALETTE.goldShadow, lineWidth = 3) {
  ctx.save();
  ctx.strokeStyle = color;
  ctx.lineWidth = lineWidth;
  ctx.lineCap = 'square';
  const step = Math.max(16, h * 0.9);
  for (let cx = x; cx < x + w - step * 0.5; cx += step) {
    const s = step * 0.85;
    ctx.beginPath();
    ctx.moveTo(cx, y + h);
    ctx.lineTo(cx, y + h * 0.15);
    ctx.lineTo(cx + s * 0.78, y + h * 0.15);
    ctx.lineTo(cx + s * 0.78, y + h * 0.72);
    ctx.lineTo(cx + s * 0.35, y + h * 0.72);
    ctx.lineTo(cx + s * 0.35, y + h * 0.44);
    ctx.stroke();
  }
  ctx.restore();
}

/** Subtle bottom-right teal seal badge (nod to Vạn Tích's framing signature, branded TƯỞNG GIỚI). */
export function drawCornerBadge(ctx, w, h) {
  ctx.save();
  const bx = w - 62;
  const by = h - 54;
  ctx.globalAlpha = 0.78;
  ctx.fillStyle = '#1f5c54';
  ctx.beginPath();
  ctx.arc(bx, by, 22, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = '#9fe0d4';
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.fillStyle = '#fbf5d9';
  ctx.font = '700 10px "Georgia", serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText('TƯỞNG', bx, by - 4);
  ctx.fillText('GIỚI', bx, by + 7);
  ctx.restore();
}
