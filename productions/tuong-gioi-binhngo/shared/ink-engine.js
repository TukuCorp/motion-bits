/**
 * Shared Thủy Mặc (Digital Ink-Wash) rendering engine for Tưởng Giới v2 (Bình Ngô style).
 * Strictly enforces the Bình Ngô palette: monochrome sumi-e washes + ONLY two accents
 * (hero teal #10B090 and danger crimson #8B1212 / #B51A1A).
 */

export const PALETTE = {
  inkBlack: '#0c0d0e',
  inkDark: '#1e2022',
  inkMid: '#484b4f',
  inkWash: '#808488',
  mistLight: '#c4c6c8',
  paperWhite: '#ecebe6',
  teal: '#10b090',
  tealDark: '#0b6e5b',
  tealBright: '#4ae6c4',
  crimson: '#8b1212',
  crimsonBright: '#c21e1e',
  crimsonDark: '#4a0808',
};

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

export const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const easeInOutCubic = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export const easeOutCubic = (t) => 1 - Math.pow(1 - t, 3);
export const easeOutExpo = (t) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t));

/** Pre-render a tactile xuan/washi paper texture with subtle horizontal fiber tooth and vignette. */
export function createPaperTexture(w, h, seed = 101) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  const ctx = c.getContext('2d');
  const rng = mulberry32(seed);

  // Base warm-cool grey paper tone
  const bg = ctx.createLinearGradient(0, 0, 0, h);
  bg.addColorStop(0, '#d8d9d6');
  bg.addColorStop(0.5, '#c6c8c6');
  bg.addColorStop(1, '#aeb1b0');
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, w, h);

  // Broad dry-brush sky/paper wash bands
  for (let i = 0; i < 42; i++) {
    const y = rng() * h;
    const bh = 18 + rng() * 110;
    const g = ctx.createLinearGradient(0, y, w, y + (rng() - 0.5) * 40);
    const tone = rng() > 0.5 ? 245 : 70;
    const a = 0.025 + rng() * 0.04;
    g.addColorStop(0, `rgba(${tone},${tone},${tone},0)`);
    g.addColorStop(0.25 + rng() * 0.5, `rgba(${tone},${tone},${tone},${a})`);
    g.addColorStop(1, `rgba(${tone},${tone},${tone},0)`);
    ctx.fillStyle = g;
    ctx.fillRect(0, y - bh * 0.5, w, bh);
  }

  // Fine paper fibers (short low-alpha strokes)
  ctx.lineWidth = 1;
  for (let i = 0; i < 2200; i++) {
    const x = rng() * w;
    const y = rng() * h;
    const len = 6 + rng() * 26;
    const ang = (rng() - 0.5) * 0.45;
    const dark = rng() > 0.45;
    ctx.strokeStyle = dark
      ? `rgba(25,26,28,${0.03 + rng() * 0.05})`
      : `rgba(250,249,244,${0.04 + rng() * 0.06})`;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + Math.cos(ang) * len, y + Math.sin(ang) * len);
    ctx.stroke();
  }

  // Subtle ink speckle dust
  for (let i = 0; i < 900; i++) {
    const x = rng() * w;
    const y = rng() * h;
    const r = 0.5 + rng() * 1.6;
    ctx.fillStyle = `rgba(20,22,24,${0.03 + rng() * 0.08})`;
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fill();
  }
  return c;
}

/** Layered wet sumi-e ink wash cloud/mist puff. */
export function drawInkWash(ctx, x, y, rx, ry, color = 'rgba(20,22,24,0.22)', seed = 7, puffs = 9) {
  const rng = mulberry32(seed);
  ctx.save();
  ctx.translate(x, y);
  for (let i = 0; i < puffs; i++) {
    const ox = (rng() - 0.5) * rx * 1.1;
    const oy = (rng() - 0.5) * ry * 0.9;
    const r = (0.45 + rng() * 0.75) * Math.max(rx, ry);
    const sx = rx / Math.max(rx, ry);
    const sy = ry / Math.max(rx, ry);
    ctx.save();
    ctx.translate(ox, oy);
    ctx.scale(sx, sy);
    const g = ctx.createRadialGradient(0, 0, r * 0.08, 0, 0, r);
    g.addColorStop(0, color);
    g.addColorStop(0.55, color.replace(/[\d.]+\)\s*$/, (m) => `${(parseFloat(m) * 0.45).toFixed(3)})`));
    g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
  ctx.restore();
}

/** Multi-bristle dry-brush stroke along an array of [x, y] points. */
export function drawDryBrush(ctx, pts, {
  width = 18,
  color = PALETTE.inkBlack,
  alpha = 0.9,
  bristles = 11,
  taper = true,
  seed = 42,
} = {}) {
  if (pts.length < 2) return;
  const rng = mulberry32(seed);
  ctx.save();
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  ctx.strokeStyle = color;

  for (let b = 0; b < bristles; b++) {
    const frac = (b / Math.max(1, bristles - 1)) - 0.5;
    const offset = frac * width;
    const bAlpha = alpha * (0.35 + rng() * 0.65) * (1 - Math.abs(frac) * 0.65);
    const bWidth = Math.max(1, (width / bristles) * (1.1 + rng() * 1.3));
    ctx.globalAlpha = clamp(bAlpha, 0.05, 1);
    ctx.lineWidth = bWidth;

    let drawing = false;
    ctx.beginPath();
    for (let i = 0; i < pts.length; i++) {
      const p = pts[i];
      const next = pts[Math.min(pts.length - 1, i + 1)];
      const prev = pts[Math.max(0, i - 1)];
      const dx = next[0] - prev[0];
      const dy = next[1] - prev[1];
      const len = Math.hypot(dx, dy) || 1;
      const nx = -dy / len;
      const ny = dx / len;
      const u = i / (pts.length - 1);
      const tScale = taper ? Math.sin(u * Math.PI) * 0.85 + 0.15 : 1;
      const jitter = (rng() - 0.5) * width * 0.16;
      const px = p[0] + nx * (offset * tScale + jitter);
      const py = p[1] + ny * (offset * tScale + jitter);

      // Occasional dry-brush starvation gap on outer bristles
      const gap = Math.abs(frac) > 0.3 && rng() < 0.14;
      if (gap) {
        drawing = false;
      } else if (!drawing) {
        ctx.moveTo(px, py);
        drawing = true;
      } else {
        ctx.lineTo(px, py);
      }
    }
    ctx.stroke();
  }
  ctx.restore();
}

/** Organic ink or blood/teal splatter burst. */
export function drawSplatter(ctx, cx, cy, {
  radius = 120,
  count = 45,
  color = PALETTE.inkBlack,
  alpha = 0.85,
  dirAngle = null,
  spread = Math.PI * 2,
  seed = 99,
} = {}) {
  const rng = mulberry32(seed);
  ctx.save();
  ctx.fillStyle = color;
  for (let i = 0; i < count; i++) {
    const a = dirAngle === null ? rng() * Math.PI * 2 : dirAngle + (rng() - 0.5) * spread;
    const dist = Math.pow(rng(), 0.72) * radius;
    const x = cx + Math.cos(a) * dist;
    const y = cy + Math.sin(a) * dist;
    const r = (1 - dist / (radius * 1.15)) * (2 + rng() * 9) + 0.8;
    ctx.globalAlpha = alpha * (0.4 + rng() * 0.6);
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(a);
    const stretch = 1 + rng() * 1.9;
    ctx.beginPath();
    ctx.ellipse(0, 0, r * stretch, r * 0.72, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
  ctx.restore();
}

/** Flowing hero teal scarf / ribbon (exact signature from Bình Ngô frames #06, #10, #13, #14). */
export function drawFlowingRibbon(ctx, anchorX, anchorY, t, {
  length = 260,
  width = 24,
  dir = -1,
  color = PALETTE.teal,
  highlight = PALETTE.tealBright,
  speed = 4.2,
  amp = 22,
  seed = 13,
} = {}) {
  const segs = 28;
  const topPts = [];
  const botPts = [];
  for (let i = 0; i <= segs; i++) {
    const u = i / segs;
    const x = anchorX + dir * u * length;
    const wave = Math.sin(u * 6.2 - t * speed + seed) * amp * Math.pow(u, 0.75)
               + Math.cos(u * 11.0 - t * speed * 1.4) * amp * 0.28 * u;
    const y = anchorY + wave - u * 18;
    const w = width * (1 - u * 0.68) * (0.85 + 0.15 * Math.sin(u * 9 - t * speed));
    topPts.push([x, y - w * 0.5]);
    botPts.push([x, y + w * 0.5]);
  }
  ctx.save();
  // Dark ink edge shadow
  ctx.fillStyle = PALETTE.tealDark;
  ctx.globalAlpha = 0.88;
  ctx.beginPath();
  ctx.moveTo(topPts[0][0], topPts[0][1] + 3);
  for (const p of topPts) ctx.lineTo(p[0], p[1] + 3);
  for (let i = botPts.length - 1; i >= 0; i--) ctx.lineTo(botPts[i][0], botPts[i][1] + 4);
  ctx.closePath();
  ctx.fill();

  // Main vivid teal ribbon
  const g = ctx.createLinearGradient(anchorX, anchorY, anchorX + dir * length, anchorY);
  g.addColorStop(0, PALETTE.tealDark);
  g.addColorStop(0.35, color);
  g.addColorStop(0.8, highlight);
  g.addColorStop(1, color);
  ctx.fillStyle = g;
  ctx.globalAlpha = 0.94;
  ctx.beginPath();
  ctx.moveTo(topPts[0][0], topPts[0][1]);
  for (const p of topPts) ctx.lineTo(p[0], p[1]);
  for (let i = botPts.length - 1; i >= 0; i--) ctx.lineTo(botPts[i][0], botPts[i][1]);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

/**
 * Character / place calligraphy card with tiny colored seal stamp (matches Bình Ngô #05 & #12).
 * `lines` = array of 1-2 short words, e.g. ['Sử', 'Tướng'] or ['Linh'].
 */
export function drawCalligraphyCard(ctx, x, y, lines, {
  progress = 1,
  inkColor = PALETTE.paperWhite,
  shadowColor = 'rgba(0,0,0,0.75)',
  sealColor = PALETTE.teal,
  sealText = 'TƯỞNG',
  fontSize = 72,
  align = 'center',
} = {}) {
  const p = clamp(progress, 0, 1);
  if (p <= 0.01) return;
  ctx.save();
  ctx.globalAlpha = easeOutCubic(p);
  const slideY = (1 - easeOutCubic(p)) * 18;
  ctx.translate(x, y + slideY);

  // Expressive brush-serif stack
  ctx.font = `italic 700 ${fontSize}px "Georgia", "Times New Roman", serif`;
  ctx.textAlign = align;
  ctx.textBaseline = 'middle';

  lines.forEach((line, idx) => {
    const ly = idx * (fontSize * 0.96);
    ctx.save();
    ctx.shadowColor = shadowColor;
    ctx.shadowBlur = 14;
    ctx.fillStyle = inkColor;
    ctx.fillText(line, 0, ly);
    ctx.restore();
  });

  // Tiny vertical seal stamp next to the calligraphy (signature Bình Ngô detail)
  const sealP = clamp((p - 0.3) / 0.7, 0, 1);
  if (sealP > 0) {
    const sx = align === 'left' ? -28 : fontSize * 0.78;
    const sy = (lines.length - 1) * fontSize * 0.45;
    ctx.save();
    ctx.globalAlpha = easeOutCubic(sealP) * 0.92;
    ctx.fillStyle = sealColor;
    ctx.fillRect(sx - 11, sy - 24, 22, 48);
    ctx.strokeStyle = 'rgba(255,255,255,0.45)';
    ctx.lineWidth = 1.2;
    ctx.strokeRect(sx - 9, sy - 22, 18, 44);
    ctx.fillStyle = '#f4f4f2';
    ctx.font = '700 9px "Georgia", serif';
    ctx.textAlign = 'center';
    const chars = sealText.slice(0, 4).split('');
    chars.forEach((ch, ci) => ctx.fillText(ch, sx, sy - 14 + ci * 10));
    ctx.restore();
  }
  ctx.restore();
}

/** Cinematic ink vignette + subtle film-edge darkening. */
export function drawInkVignette(ctx, w, h, strength = 0.52) {
  const g = ctx.createRadialGradient(w * 0.5, h * 0.48, w * 0.22, w * 0.5, h * 0.5, w * 0.66);
  g.addColorStop(0, 'rgba(0,0,0,0)');
  g.addColorStop(0.7, `rgba(10,11,13,${strength * 0.35})`);
  g.addColorStop(1, `rgba(8,9,10,${strength})`);
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, w, h);
}

/** Silhouette mountain ridge painted with misty fade at base. */
export function drawInkMountains(ctx, w, h, {
  baseY = h * 0.72,
  peaks = 7,
  maxHeight = 220,
  color = '#2b2d30',
  mistAlpha = 0.65,
  offsetX = 0,
  seed = 11,
} = {}) {
  const rng = mulberry32(seed);
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(-80, h + 20);
  const step = (w + 160) / (peaks * 3);
  for (let i = 0; i <= peaks * 3; i++) {
    const x = -80 + i * step + offsetX;
    const ridge = Math.sin(i * 0.9 + seed) * 0.5 + 0.5;
    const jag = (rng() - 0.5) * 0.28;
    const y = baseY - (ridge + jag) * maxHeight;
    ctx.lineTo(x, y);
  }
  ctx.lineTo(w + 160, h + 20);
  ctx.closePath();

  const g = ctx.createLinearGradient(0, baseY - maxHeight, 0, baseY + 120);
  g.addColorStop(0, color);
  g.addColorStop(0.72, color);
  g.addColorStop(1, `rgba(210,212,210,${mistAlpha})`);
  ctx.fillStyle = g;
  ctx.fill();
  ctx.restore();
}
