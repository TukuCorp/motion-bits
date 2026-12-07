// bn-s11 "Biển Hiệu Tưởng Giới" — Bình Ngô title card homage (ref #17), 1920x824, 4.5s, 24fps.
// Pitch-black ink ground (#0A0A0C), slow drifting grey mist, faint crimson/silver embers.
// Line 1 'TƯỞNG GIỚI' distressed metallic silver-white (#ECEBE6) with a thin ink/sword drip
// below the final 'I'; line 2 'ĐỨA CON TRỞ VỀ' blood-crimson (#9E1414); clean spaced small-caps
// 'TIỂU THUYẾT · NHẤT QUANG' below. Zero teal. Camera: scale 1.00 -> 1.045, black fade-in 0-0.6s.
// Deterministic: all randomness seeded at init (mulberry32); renderAt(t) is a pure function of t.
import {
  mulberry32, clamp, lerp, easeInOutCubic, drawInkWash, drawInkVignette,
} from '../../shared/ink-engine.js';

const W = 1920, H = 824, CX = W / 2;
const canvas = document.getElementById('stage');
const ctx = canvas.getContext('2d');

const GROUND = '#0A0A0C';
const SILVER = '#ECEBE6';
const CRIMSON = '#9E1414';
const CRIMSON_B = '#C21E1E';

const LINE1 = 'TƯỞNG GIỚI';
const LINE2 = 'ĐỨA CON TRỞ VỀ';
const LINE3 = 'TIỂU THUYẾT · NHẤT QUANG';
const FS1 = 198, FS2 = 154, FS3 = 32;
const Y1 = 274, Y2 = 516, Y3 = 640; // glyph-band centres

const ss = (a, b, x) => { const v = clamp((x - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
// Times New Roman first: its Vietnamese stacked marks (Ổ, Ề, Ỏ) sit on the glyph —
// Georgia displaces them so the grave on Ề floats detached (seen in still round 1).
const SERIF = '"Times New Roman", Georgia, serif';

// ---------- distressed metallic text sprite (generated once at init) ----------
function makeTextSprite(text, fontPx, stops, seed, { distress = 1, dripCharIndex = -1 } = {}) {
  const font = `700 ${fontPx}px ${SERIF}`;
  const meas = document.createElement('canvas').getContext('2d');
  meas.font = font;
  const textW = meas.measureText(text).width;
  const padX = 90, bandH = fontPx * 2.05;
  const c = document.createElement('canvas');
  c.width = Math.ceil(textW + padX * 2);
  c.height = Math.ceil(bandH);
  const g = c.getContext('2d');
  const cy = c.height / 2;
  g.font = font;
  g.textAlign = 'center';
  g.textBaseline = 'middle';

  // emboss highlight peeking at the top-left edge
  g.fillStyle = 'rgba(255,255,255,0.20)';
  g.fillText(text, CX * 0 + (c.width / 2) - 2, cy - 2);
  // dark chisel edge at the bottom-right
  g.fillStyle = 'rgba(0,0,0,0.45)';
  g.fillText(text, c.width / 2 + 3, cy + 3);
  // main metallic fill: vertical gradient across the glyph band
  const grad = g.createLinearGradient(0, cy - fontPx * 0.62, 0, cy + fontPx * 0.62);
  for (const [p, col] of stops) grad.addColorStop(p, col);
  g.fillStyle = grad;
  g.fillText(text, c.width / 2, cy);
  // thin dark keyline so glyphs separate from the mist
  g.strokeStyle = 'rgba(0,0,0,0.30)';
  g.lineWidth = Math.max(1, fontPx * 0.012);
  g.strokeText(text, c.width / 2, cy);

  // top sheen clipped inside the glyphs
  g.save();
  g.globalCompositeOperation = 'source-atop';
  const sheen = g.createLinearGradient(0, cy - fontPx * 0.62, 0, cy + fontPx * 0.10);
  sheen.addColorStop(0, 'rgba(255,255,255,0.28)');
  sheen.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = sheen;
  g.fillRect(0, 0, c.width, c.height);
  // grime flecks inside the glyphs
  const rngG = mulberry32(seed + 1);
  for (let i = 0; i < 320 * distress; i++) {
    g.fillStyle = `rgba(8,8,10,${0.10 + rngG() * 0.22})`;
    g.fillRect(rngG() * c.width, cy + (rngG() - 0.5) * fontPx * 1.35, 2 + rngG() * 9, 1 + rngG() * 2.2);
  }
  g.restore();

  // distress erosion: seeded destination-out chips + horizontal dry-brush nicks
  const rng = mulberry32(seed);
  g.save();
  g.globalCompositeOperation = 'destination-out';
  const nChips = Math.round(620 * distress);
  for (let i = 0; i < nChips; i++) {
    const x = (c.width / 2 - textW / 2) + rng() * textW;
    const y = cy + (rng() - 0.5) * fontPx * 1.30;
    g.globalAlpha = 0.14 + rng() * 0.38;
    g.fillRect(x, y, 1 + rng() * 3.5, 1 + rng() * 2.4);
  }
  for (let i = 0; i < 52 * distress; i++) {
    const x = (c.width / 2 - textW / 2) + rng() * textW;
    const y = cy + (rng() - 0.5) * fontPx * 1.25;
    g.globalAlpha = 0.12 + rng() * 0.30;
    g.fillRect(x, y, 6 + rng() * 38, 1 + rng() * 2);
  }
  // a few deeper vertical nicks (chisel damage in the thick strokes)
  for (let i = 0; i < 26 * distress; i++) {
    const x = (c.width / 2 - textW / 2) + rng() * textW;
    const y = cy + (rng() - 0.5) * fontPx * 1.1;
    g.globalAlpha = 0.30 + rng() * 0.5;
    g.fillRect(x, y, 1.2 + rng() * 1.8, 5 + rng() * 16);
  }
  g.restore();

  // drip anchor: centre-x of the requested glyph, relative to sprite centre
  let dripDx = 0;
  if (dripCharIndex >= 0) {
    const chars = Array.from(text);
    const before = chars.slice(0, dripCharIndex).join('');
    const ch = chars[dripCharIndex];
    dripDx = -textW / 2 + meas.measureText(before).width + meas.measureText(ch).width / 2;
  }
  return { canvas: c, w: c.width, h: c.height, textW, dripDx, fontPx };
}

const title1 = makeTextSprite(LINE1, FS1, [
  [0, '#F4F3EC'], [0.38, SILVER], [0.62, '#B9B8B2'], [0.82, '#E3E1D8'], [1, '#8F8E88'],
], 1101, { distress: 1.0, dripCharIndex: Array.from(LINE1).length - 1 });

const title2 = makeTextSprite(LINE2, FS2, [
  [0, '#AE1B1B'], [0.38, CRIMSON], [0.62, '#660C0C'], [0.82, '#A81919'], [1, '#57100F'],
], 1202, { distress: 0.55 });

// ---------- mist sprites (edge-masked puffs) ----------
function makePuffSprite(w, h, inner, seed) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); const rng = mulberry32(seed);
  for (let i = 0; i < 46; i++) {
    const x = w * (0.22 + rng() * 0.56), y = h * (0.30 + rng() * 0.40);
    const r = (0.16 + rng() * 0.26) * w;
    const gr = g.createRadialGradient(x, y, r * 0.06, x, y, r);
    gr.addColorStop(0, inner); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }
  g.save(); g.globalCompositeOperation = 'destination-in';
  g.translate(w / 2, h / 2); g.scale(1, h / w);
  const mask = g.createRadialGradient(0, 0, 0, 0, 0, w / 2);
  mask.addColorStop(0, 'rgba(0,0,0,1)'); mask.addColorStop(0.62, 'rgba(0,0,0,0.85)'); mask.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = mask; g.fillRect(-w / 2, -w / 2, w, w);
  g.restore();
  return c;
}
const mistGrey = makePuffSprite(720, 240, 'rgba(185,188,191,0.12)', 31);
const mistDeep = makePuffSprite(720, 260, 'rgba(6,6,8,0.22)', 37);

// ---------- ember glow sprites ----------
function makeGlowSprite(rgba) {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 1, 32, 32, 31);
  gr.addColorStop(0, rgba); gr.addColorStop(0.35, rgba.replace(/[\d.]+\)\s*$/, '0.35)')); gr.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64);
  return c;
}
const glowSilver = makeGlowSprite('rgba(236,235,230,0.85)');
const glowCrimson = makeGlowSprite('rgba(194,30,30,0.85)');

// ---------- dark grain (pre-baked speckle overlay) ----------
function makeGrain() {
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d'); const rng = mulberry32(4242);
  for (let i = 0; i < 2600; i++) {
    const x = rng() * W, y = rng() * H, r = 0.4 + rng() * 1.3;
    g.fillStyle = rng() > 0.5 ? `rgba(235,235,230,${0.02 + rng() * 0.05})` : `rgba(0,0,0,${0.05 + rng() * 0.10})`;
    g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  }
  for (let i = 0; i < 500; i++) {
    const x = rng() * W, y = rng() * H, len = 4 + rng() * 18;
    g.strokeStyle = `rgba(220,220,215,${0.015 + rng() * 0.035})`;
    g.lineWidth = 1;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + len, y + (rng() - 0.5) * 3); g.stroke();
  }
  return c;
}
const grainTex = makeGrain();

// ---------- precomputed deterministic detail ----------
const mistsBack = [], mistsFront = [], embers = [];
{
  const rng = mulberry32(20261211);
  for (let i = 0; i < 6; i++) mistsBack.push({
    x: rng() * W, y: 120 + rng() * 560, w: 620 + rng() * 560,
    a: 0.16 + rng() * 0.20, sp: 0.05 + rng() * 0.06, ph: rng() * 7, dir: rng() > 0.3 ? 1 : -1,
  });
  for (let i = 0; i < 4; i++) mistsFront.push({
    x: rng() * W, y: 560 + rng() * 210, w: 520 + rng() * 460,
    a: 0.13 + rng() * 0.16, sp: 0.07 + rng() * 0.07, ph: rng() * 7, dir: rng() > 0.5 ? 1 : -1,
  });
  for (let i = 0; i < 48; i++) {
    const crim = rng() > 0.66;
    embers.push({
      x: rng() * W, y: 170 + rng() * (H - 170), r: 0.9 + rng() * 2.0,
      rise: 9 + rng() * 26, sway: 8 + rng() * 22, sp: 0.5 + rng() * 1.3,
      ph: rng() * 7, flare: 1.2 + rng() * 2.6, crim, glow: 14 + rng() * 26,
    });
  }
}

// static faint grey wash pools behind the title (depth on the black ground)
const washLayer = document.createElement('canvas'); washLayer.width = W; washLayer.height = H;
{
  const g = washLayer.getContext('2d');
  drawInkWash(g, 620, 300, 520, 210, 'rgba(150,153,156,0.055)', 71, 8);
  drawInkWash(g, 1330, 330, 480, 200, 'rgba(140,143,146,0.045)', 72, 8);
  drawInkWash(g, 960, 620, 700, 170, 'rgba(145,148,151,0.04)', 73, 8);
  drawInkWash(g, 300, 640, 420, 150, 'rgba(10,10,12,0.35)', 74, 7);
  drawInkWash(g, 1640, 640, 420, 150, 'rgba(10,10,12,0.35)', 75, 7);
}

// ---------- the ink/sword drip below the final 'I' of line 1 ----------
function drawDrip(c, x, topY, len, t, grow) {
  if (len <= 2) return;
  const wTop = 11;
  const tipY = topY + len;
  c.save();
  const grad = c.createLinearGradient(x, topY, x, tipY);
  grad.addColorStop(0, '#EDECE4');
  grad.addColorStop(0.55, '#B9B8B1');
  grad.addColorStop(1, 'rgba(185,184,177,0.55)');
  c.fillStyle = grad;
  c.beginPath();
  c.moveTo(x - wTop / 2, topY - 6);
  c.lineTo(x + wTop / 2, topY - 6);
  c.lineTo(x + wTop * 0.16, tipY - len * 0.18);
  c.lineTo(x, tipY);
  c.lineTo(x - wTop * 0.16, tipY - len * 0.18);
  c.closePath();
  c.fill();
  // dark central fuller line + bright left edge
  c.strokeStyle = 'rgba(12,12,14,0.55)';
  c.lineWidth = 2;
  c.beginPath(); c.moveTo(x, topY + 2); c.lineTo(x, tipY - len * 0.16); c.stroke();
  c.strokeStyle = 'rgba(255,255,255,0.5)';
  c.lineWidth = 1.6;
  c.beginPath(); c.moveTo(x - wTop * 0.32, topY); c.lineTo(x - wTop * 0.1, tipY - len * 0.2); c.stroke();

  // bead swelling at the tip during the hold
  const bead = ss(2.1, 3.0, t) * grow;
  if (bead > 0.02) {
    const br = 3.2 + bead * 3.4;
    const bg2 = c.createRadialGradient(x - br * 0.3, tipY - br * 0.4, 0.5, x, tipY, br * 1.7);
    bg2.addColorStop(0, 'rgba(240,239,232,0.9)');
    bg2.addColorStop(0.6, 'rgba(185,184,177,0.8)');
    bg2.addColorStop(1, 'rgba(185,184,177,0)');
    c.fillStyle = bg2;
    c.beginPath(); c.ellipse(x, tipY + br * 0.55, br * 0.72, br, 0, 0, Math.PI * 2); c.fill();
  }
  // one droplet lets go in the hold and falls into the gap, fading out
  const fall = ss(3.05, 3.05, t); // 0 before, ramps via position below
  if (t > 3.05 && t < 4.05) {
    const u = (t - 3.05) / 1.0;
    const dy = u * u * 95;
    const a = (1 - u) * 0.85;
    c.save(); c.globalAlpha = a;
    const dg = c.createLinearGradient(x, tipY + dy, x, tipY + dy + 12);
    dg.addColorStop(0, 'rgba(225,224,216,0.9)');
    dg.addColorStop(1, 'rgba(225,224,216,0.25)');
    c.fillStyle = dg;
    c.beginPath(); c.ellipse(x, tipY + dy + 5, 2.6, 5.2, 0, 0, Math.PI * 2); c.fill();
    c.restore();
  }
  void fall;
  c.restore();
}

// ---------- frame ----------
window.renderAt = (t) => {
  const tt = clamp(t, 0, 4.5);
  const prog = easeInOutCubic(tt / 4.5);
  const scale = 1 + 0.045 * prog;

  // pitch-black ground with a whisper of centre glow
  const bg = ctx.createLinearGradient(0, 0, 0, H);
  bg.addColorStop(0, '#0D0D10');
  bg.addColorStop(0.5, GROUND);
  bg.addColorStop(1, '#060607');
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, W, H);
  const halo = ctx.createRadialGradient(CX, 400, 60, CX, 400, 620);
  halo.addColorStop(0, 'rgba(120,123,128,0.045)');
  halo.addColorStop(1, 'rgba(120,123,128,0)');
  ctx.fillStyle = halo;
  ctx.fillRect(0, 0, W, H);
  ctx.drawImage(washLayer, 0, 0);

  // drifting grey mist behind the title (slow, pure function of t)
  for (const m of mistsBack) {
    const x = m.x + m.dir * tt * m.sp * 130 + Math.sin(tt * 0.11 + m.ph) * 46;
    ctx.save();
    ctx.globalAlpha = m.a * (0.8 + 0.2 * Math.sin(tt * 0.18 + m.ph * 2));
    ctx.drawImage(mistGrey, x - m.w / 2, m.y - m.w * 0.17, m.w, m.w * 0.34);
    ctx.restore();
  }

  // ---- title block under the slow camera scale-in ----
  ctx.save();
  ctx.translate(CX, H / 2);
  ctx.scale(scale, scale);
  ctx.translate(-CX, -H / 2);

  const a1 = ss(0.35, 1.5, tt);
  const a2 = ss(0.75, 1.9, tt);
  const a3 = ss(1.25, 2.35, tt);

  if (a1 > 0.01) {
    ctx.save();
    ctx.globalAlpha = a1;
    const dy1 = (1 - easeInOutCubic(a1)) * 10;
    ctx.drawImage(title1.canvas, CX - title1.w / 2, Y1 - title1.h / 2 + dy1);
    ctx.restore();

    // drip hangs from the final 'I': scene x maps sprite offset 1:1 (drawn at native size)
    const dripX = CX + title1.dripDx;
    const glyphBottom = Y1 + FS1 * 0.36 + dy1;
    const dripGrow = ss(1.05, 2.35, tt);
    drawDrip(ctx, dripX, glyphBottom, 66 * dripGrow, tt, dripGrow);
  }

  if (a2 > 0.01) {
    ctx.save();
    ctx.globalAlpha = a2;
    const dy2 = (1 - easeInOutCubic(a2)) * 9;
    ctx.drawImage(title2.canvas, CX - title2.w / 2, Y2 - title2.h / 2 + dy2);
    ctx.restore();
  }

  if (a3 > 0.01) {
    ctx.save();
    ctx.globalAlpha = a3 * 0.96;
    ctx.font = `600 ${FS3}px ${SERIF}`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    try { ctx.letterSpacing = '11px'; } catch (e) { /* older canvas: unspaced fallback */ }
    ctx.fillStyle = '#DCD9CF';
    ctx.fillText(LINE3, CX + 5, Y3);
    try { ctx.letterSpacing = '0px'; } catch (e) { /* noop */ }
    ctx.restore();
  }
  ctx.restore();

  // foreground mist crossing the lower frame (in front of the type, very faint)
  for (const m of mistsFront) {
    const x = m.x + m.dir * tt * m.sp * 150 + Math.sin(tt * 0.13 + m.ph) * 50;
    ctx.save();
    ctx.globalAlpha = m.a * 0.34 * (0.8 + 0.2 * Math.sin(tt * 0.2 + m.ph));
    ctx.drawImage(mistGrey, x - m.w / 2, m.y - m.w * 0.16, m.w, m.w * 0.32);
    ctx.restore();
  }
  // a couple of deep smoke puffs low in the corners for ink depth
  ctx.save(); ctx.globalAlpha = 0.5;
  ctx.drawImage(mistDeep, -180 + Math.sin(tt * 0.12) * 22, 600, 640, 240);
  ctx.drawImage(mistDeep, 1460 + Math.sin(tt * 0.1 + 2) * 22, 610, 640, 240);
  ctx.restore();

  // embers: silver + crimson, gentle rise with flicker (no wrap, pure function of t)
  for (const e of embers) {
    const x = e.x + Math.sin(tt * e.sp + e.ph) * e.sway + tt * 3.5;
    const y = e.y - tt * e.rise + Math.sin(tt * e.sp * 0.7 + e.ph * 2) * 9;
    const flick = 0.45 + 0.55 * (0.5 + 0.5 * Math.sin(tt * e.flare + e.ph * 3));
    const fadeIn = ss(0.15, 0.9, tt);
    ctx.save();
    ctx.globalAlpha = 0.15 * flick * fadeIn;
    ctx.drawImage(e.crim ? glowCrimson : glowSilver, x - e.glow / 2, y - e.glow / 2, e.glow, e.glow);
    ctx.globalAlpha = 0.55 * flick * fadeIn;
    ctx.fillStyle = e.crim ? CRIMSON_B : SILVER;
    ctx.beginPath(); ctx.arc(x, y, e.r, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  // black fade-in over the first 0.6 s
  const bleed = 1 - ss(0, 0.6, tt);
  if (bleed > 0.01) {
    ctx.fillStyle = `rgba(4,4,6,${bleed * 0.99})`;
    ctx.fillRect(0, 0, W, H);
  }

  drawInkVignette(ctx, W, H, 0.5);
  ctx.save();
  ctx.globalAlpha = 0.55;
  ctx.drawImage(grainTex, 0, 0);
  ctx.restore();
};

window.renderAt(0);
window.SHOT_READY = true;
