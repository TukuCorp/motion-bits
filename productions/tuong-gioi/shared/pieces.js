// Tưởng Giới — shared paper pieces (all shots reuse these).
// Paper spec (shot 1): BRIEF night citadel courtyard, big silver moon, Taoist priest interrogates the
// young Sử Tướng ringed by spear soldiers, purple darkness gathering. SUBJECT: priest's pointing arm vs
// young man's hands clutching his head at frame centre-right. STOCK cardstock, quiet fibre.
// PALETTE night purple #4a4470 ground dark / #7a76a0 slab light, stone grey #8d8ca3, moon silver #e9edf4,
// bronze drum #9c7a3a / dark bronze #6e5226, gold #d9a441, priest indigo #3c3a6e, young cream #d9cdb2,
// soldier bronze-green #5c6e5a armour, ink #241a30, shadow leak navy #26368a, haze #141a44.
// LIGHT night preset (moon key #c8d6ff from side, blue fill), warm brazier lamps. LENS fov 26, pitch ~44.
// TYPES: figures = T-cross card models (front + profile per part, arm/head pivots); walls = merlon cards
// (holes for gate); towers = prismFold octagons; moon/drums/shields = disc cards; banners/braziers/pines cards+crosses.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';

export const C = {
  groundDark: '#5b5784', groundLight: '#8d89b0', slabA: '#9d99ba', slabB: '#7f7ba3', slabC: '#aaa6c2',
  stone: '#8d8ca3', stoneDark: '#66638a', stonePale: '#a9a7bc',
  moon: '#e9edf4', moonShade: '#c3c9d8', crater: '#aab2c4',
  bronze: '#9c7a3a', bronzeDark: '#6e5226', bronzePale: '#c9a45c', gold: '#d9a441',
  purple: '#6a4a9c', purpleDeep: '#4a2f73', purplePale: '#9a7fc4',
  indigo: '#4e4c9c', indigoDark: '#38366e', cream: '#e3d7bc', creamShade: '#c4b695',
  armour: '#71836a', armourDark: '#55654e', skin: '#f2cd9f', skinYoung: '#f6dcb4',
  hair: '#2a1c24', ink: '#241a30', wood: '#7a5636', woodDark: '#54381f',
  pine: '#3d4a3a', pineDark: '#2c382c', bannerPurple: '#553a80', red: '#a83a2e',
};
const D = P2.draw2;
let seedN = 700;
const nextSeed = () => (seedN += 17);

// ---- small outline helpers (y up, base y=0 unless noted) ----
export const ell = (cx, cy, rx, ry, n = 26) => Array.from({ length: n }, (_, i) => { const a = i / n * Math.PI * 2; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });
export const trap = (wBot, wTop, y0, y1) => [[-wBot / 2, y0], [wBot / 2, y0], [wTop / 2, y1], [-wTop / 2, y1]];
export const rectPts = (w, h, y0 = 0) => [[-w / 2, y0], [w / 2, y0], [w / 2, y0 + h], [-w / 2, y0 + h]];

// ---- motif drawing (shape units, y up; used inside P.draw / P.layer) ----
// Đông Sơn bronze-drum sun star: many-point star of tapered rays in a ring.
export function sunStar(g, cx, cy, r, rays = 14) {
  g.beginPath();
  for (let i = 0; i < rays * 2; i++) {
    const a = i / (rays * 2) * Math.PI * 2 - Math.PI / 2, rr = i % 2 ? r * 0.42 : r;
    const x = cx + Math.cos(a) * rr, y = cy + Math.sin(a) * rr;
    i ? g.lineTo(x, y) : g.moveTo(x, y);
  }
  g.closePath(); g.fill();
}
export function bird(g, x, y, s, a) {
  g.save(); g.translate(x, y); g.rotate(a); g.beginPath();
  g.ellipse(0, 0, s, s * 0.45, 0.5, 0, Math.PI * 2); g.fill();
  g.beginPath(); g.ellipse(s * 0.75, s * 0.45, s * 0.38, s * 0.3, 0, 0, Math.PI * 2); g.fill(); // head
  g.beginPath(); g.moveTo(-s * 0.8, s * 0.1); g.lineTo(-s * 1.7, s * 0.55); g.lineTo(-s * 0.7, -s * 0.25); g.closePath(); g.fill(); // tail
  g.beginPath(); g.moveTo(-s * 0.1, s * 0.3); g.lineTo(-s * 0.9, s * 1.0); g.lineTo(s * 0.3, s * 0.35); g.closePath(); g.fill(); // wing up
  g.restore();
}
export function drumMedallion(P, cx, cy, r, ink = C.bronzeDark, star = C.bronze) {
  P.layer((g) => {
    g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fillStyle = ink; g.fill();
    g.beginPath(); g.arc(cx, cy, r * 0.8, 0, 7); g.fillStyle = P2.shade(ink, 0.18); g.fill();
  }, ink, { rim: 0.6 });
  P.draw((g) => {
    g.strokeStyle = star; g.lineWidth = r * 0.09;
    g.beginPath(); g.arc(cx, cy, r * 0.62, 0, 7); g.stroke();
    g.fillStyle = star; sunStar(g, cx, cy, r * 0.42, 14);
    g.fillStyle = ink; g.beginPath(); g.arc(cx, cy, r * 0.14, 0, 7); g.fill();
    g.fillStyle = star;
    for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + 0.4; bird(g, cx + Math.cos(a) * r * 0.72, cy + Math.sin(a) * r * 0.72, r * 0.13, a + Math.PI / 2); }
  });
}

// ---- base paints ----
const basePaint = (c0, c1 = null, inkC = C.ink) => (P) => {
  P.gradient(c0, c1 || P2.shade(c0, -0.16), 0.35);
  P.felt(0.7);
  P.innerShade(P2.shade(c0, -0.55), { alpha: 0.35, blurPx: 7 });
};

// ---- the crescent wall with chunky merlons (Cổ Loa stone rampart slab) ----
export function wallPiece(w = 16, h = 6.4, seed = 1) {
  const topY = h * 0.82, mer = Math.max(4, Math.round(w / 2.2)), mw = w / mer, pts = [[-w / 2, 0], [w / 2, 0], [w / 2, topY]];
  for (let i = 0; i < mer; i++) { const x1 = w / 2 - i * mw, x0 = x1 - mw * 0.55; if (i % 2 === 0) pts.push([x1 - mw * 0.22, topY], [x1 - mw * 0.22, h], [x0 + mw * 0.22, h], [x0 + mw * 0.22, topY]); }
  pts.push([-w / 2, topY]);
  const paint = (P) => {
    basePaint(C.stone, P2.shade(C.stone, -0.22))(P);
    P.marks('brick', { color: P2.shade(C.stone, -0.5), alpha: 0.5, size: 0.16 });
    P.marks('dot', { color: P2.shade(C.stone, 0.35), alpha: 0.35, size: 0.04, density: 0.5 });
    P.layer((g) => { g.fillStyle = C.stonePale; g.fillRect(-w / 2, topY - 0.28, w, 0.28); }, C.stonePale, { rim: 0.4 }); // pale cap band
    P.layer((g) => { g.fillStyle = P2.shade(C.stone, -0.35); g.fillRect(-w / 2, 0, w, h * 0.16); }, '#000', { alpha: 0.55 }); // dark foot
    const n = Math.max(2, Math.round(w / 5.5));
    for (let i = 0; i < n; i++) drumMedallion(P, -w / 2 + (i + 0.5) * (w / n), h * 0.48, Math.min(1.15, w / n * 0.3));
    P.draw((g) => { g.fillStyle = C.bronze; for (let x = -w / 2 + 0.8; x < w / 2 - 0.4; x += 1.1) { g.beginPath(); g.arc(x, h * 0.2, 0.13, 0, 7); g.fill(); } });
  };
  return [pts, paint];
}

// ---- big silver moon disc ----
export function moonPiece(r = 5) {
  const pts = ell(0, r, r, r, 40);
  const paint = (P) => {
    P.gradient(P2.shade(C.moon, 0.05), C.moonShade, 0.5); P.felt(0.5);
    for (const [x, y, rr] of [[-0.35, 0.3, 0.16], [0.3, -0.2, 0.2], [0.05, 0.55, 0.11], [-0.55, -0.35, 0.13], [0.55, 0.4, 0.09]])
      P.layer((g) => { g.beginPath(); g.ellipse(x * r, r + y * r, rr * r, rr * r * 0.8, 0.4, 0, 7); g.fill(); }, C.crater, { lip: 0.8, rim: 0.3 });
    P.draw((g) => { g.strokeStyle = P2.rgba(C.crater, 0.7); g.lineWidth = r * 0.025; g.beginPath(); g.arc(0, r, r * 0.8, 0, 7); g.stroke(); });
    P.glow((g) => { g.beginPath(); g.arc(0, r, r * 0.55, 0, 7); g.fill(); }); // glow only at the bright core, never a clipped disc
  };
  return [pts, paint];
}

// ---- bronze drum on a stand (Đông Sơn: sun star centre, bird ring) ----
export function drumPiece(r = 1.25) {
  const pts = [];
  const cy = r + 0.85, legW = r * 0.52;
  pts.push([-legW - 0.16, 0], [-legW + 0.2, 0], [-legW + 0.28, 0.85]);
  for (let i = 0; i <= 20; i++) { const a = Math.PI * (1.25 - i / 20 * 1.5); pts.push([Math.cos(a) * r * 0.99, cy + Math.sin(a) * r]); }
  pts.push([legW - 0.28, 0.85], [legW - 0.2, 0], [legW + 0.16, 0]);
  const paint = (P) => {
    basePaint(C.bronze, C.bronzeDark)(P);
    P.draw((g) => {
      g.fillStyle = C.woodDark; g.fillRect(-legW - 0.16, 0, 0.24, 1.0); g.fillRect(legW - 0.08, 0, 0.24, 1.0);
      g.fillStyle = C.bronzePale; g.beginPath(); g.arc(0, cy, r * 0.94, 0, 7); g.fill();
      g.fillStyle = P2.shade(C.bronze, 0.22); g.beginPath(); g.arc(0, cy, r * 0.8, 0, 7); g.fill();
      g.strokeStyle = C.bronzeDark; g.lineWidth = r * 0.05; g.beginPath(); g.arc(0, cy, r * 0.66, 0, 7); g.stroke();
      g.fillStyle = C.bronzeDark; sunStar(g, 0, cy, r * 0.34, 14);
      g.fillStyle = C.bronzePale; g.beginPath(); g.arc(0, cy, r * 0.1, 0, 7); g.fill();
      g.fillStyle = C.bronzeDark;
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; bird(g, Math.cos(a) * r * 0.55, cy + Math.sin(a) * r * 0.55, r * 0.13, a + 1.85); }
      for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2 + 0.26; g.beginPath(); g.arc(Math.cos(a) * r * 0.74, cy + Math.sin(a) * r * 0.74, r * 0.045, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: P2.shade(C.bronze, -0.4), alpha: 0.4, size: 0.05, density: 0.4, region: { x0: -legW, y0: 0, x1: legW, y1: 1.0 } });
  };
  return [pts, paint];
}

// ---- round shield with bronze boss and drum ring ----
export function shieldPiece(r = 0.85) {
  const pts = ell(0, r * 0.92, r, r * 0.92, 30), cy = r * 0.92;
  const paint = (P) => {
    basePaint(C.wood, C.woodDark)(P);
    P.draw((g) => {
      g.strokeStyle = C.bronzeDark; g.lineWidth = r * 0.09; g.beginPath(); g.arc(0, cy, r * 0.8, 0, 7); g.stroke();
      g.fillStyle = C.bronze; for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; bird(g, Math.cos(a) * r * 0.55, cy + Math.sin(a) * r * 0.55, r * 0.14, a + 1.85); }
    });
    P.layer((g) => { g.beginPath(); g.arc(0, cy, r * 0.26, 0, 7); g.fill(); }, C.bronzePale, { rim: 0.8 });
    P.draw((g) => { g.fillStyle = C.bronzeDark; g.beginPath(); g.arc(0, cy, r * 0.1, 0, 7); g.fill(); });
  };
  return [pts.map(([x, y]) => [x, y - r * 0.1]), paint];
}

// ---- jar (stoneware mound with painted bands) ----
export function jarPiece(w = 1.3, h = 1.7) {
  const pts = [[-w * 0.3, 0], [w * 0.3, 0], [w * 0.5, h * 0.25], [w * 0.52, h * 0.55], [w * 0.34, h * 0.82], [w * 0.36, h], [-w * 0.36, h], [-w * 0.34, h * 0.82], [-w * 0.52, h * 0.55], [-w * 0.5, h * 0.25]];
  const paint = (P) => {
    basePaint('#7d6a58', '#5d4c3e')(P);
    P.draw((g) => {
      g.fillStyle = '#3a2c22'; g.fillRect(-w * 0.36, h * 0.97, w * 0.72, h * 0.06);
      g.fillStyle = C.bronze; g.fillRect(-w * 0.5, h * 0.62, w, h * 0.05); g.fillRect(-w * 0.44, h * 0.3, w * 0.88, h * 0.04);
      g.fillStyle = P2.rgba('#e8dcc2', 0.85);
      for (let x = -w * 0.4; x < w * 0.4; x += w * 0.16) { g.beginPath(); g.arc(x, h * 0.78, w * 0.045, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: P2.shade('#7d6a58', -0.4), alpha: 0.35, size: 0.05, density: 0.5 });
  };
  return [pts, paint];
}

// ---- banner cloth (swallowtail) on its own card; pole added in scene ----
export function bannerPiece(w = 1.5, h = 3.6) {
  const pts = [[-w / 2, h * 0.35], [w / 2, h * 0.35], [w / 2, h], [-w / 2, h]];
  // swallowtail: bottom edge notched up at centre
  const cloth = [[-w / 2, 0.55], [-0.18, 0.55], [0, 1.05], [0.18, 0.55], [w / 2, 0.55], [w / 2, h], [-w / 2, h]];
  const paint = (P) => {
    basePaint(C.bannerPurple, P2.shade(C.bannerPurple, -0.2))(P);
    P.draw((g) => {
      g.fillStyle = C.gold; g.fillRect(-w / 2, h - 0.28, w, 0.16);
      g.fillStyle = C.bronzePale; sunStar(g, 0, h * 0.68, w * 0.3, 14);
      g.strokeStyle = P2.rgba(C.bronzePale, 0.8); g.lineWidth = 0.06; g.beginPath(); g.arc(0, h * 0.68, w * 0.4, 0, 7); g.stroke();
      g.fillStyle = C.gold;
      for (let x = -w / 2 + 0.2; x < w / 2; x += 0.34) bird(g, x, h * 0.4, 0.16, 0.3);
    });
    P.marks('hatch', { color: P2.shade(C.bannerPurple, -0.35), alpha: 0.3, size: 0.06, angle: 0.9 });
  };
  return [cloth, paint];
}

// ---- pine tiers (chunky scalloped) ----
export function pinePiece(w = 3.2, h = 6.5) {
  // four stacked scalloped tiers over a fat trunk (chunky lobes, no lightning zigzag)
  const half = [[-0.3, 0], [-0.22, h * 0.28], [-w * 0.5, h * 0.33], [-w * 0.34, h * 0.42], [-w * 0.44, h * 0.47], [-w * 0.2, h * 0.54], [-w * 0.32, h * 0.6], [-w * 0.12, h * 0.67], [-w * 0.18, h * 0.74], [0, h]];
  const pts = [...half, ...half.slice(0, -1).reverse().map(([x, y]) => [-x, y])];
  const paint = (P) => {
    basePaint(C.pine, C.pineDark)(P);
    P.marks('scale', { color: P2.shade(C.pine, 0.35), alpha: 0.5, size: 0.09, light: 'rgba(220,235,200,0.5)' });
    P.draw((g) => { g.fillStyle = C.woodDark; g.fillRect(-0.3, 0, 0.6, h * 0.34); g.fillStyle = P2.shade(C.woodDark, 0.25); g.fillRect(-0.12, 0, 0.18, h * 0.34); });
    P.marks('dot', { color: C.gold, alpha: 0.5, size: 0.035, density: 0.25 });
  };
  return [pts, paint];
}

// ---- flame tongues (mover cards) & brazier bowl ----
export function flamePiece(w = 0.72, h = 1.65) {
  const pts = [[-w / 2, 0], [-w * 0.2, h * 0.22], [-w * 0.34, h * 0.5], [-w * 0.08, h * 0.42], [0, h], [w * 0.16, h * 0.55], [w * 0.36, h * 0.62], [w * 0.45, h * 0.3], [w / 2, 0]];
  const paint = (P) => {
    P.fill('#e8762a');
    P.layer((g) => { g.beginPath(); g.moveTo(-w * 0.28, h * 0.04); g.lineTo(-w * 0.05, h * 0.4); g.lineTo(w * 0.1, h * 0.68); g.lineTo(w * 0.3, h * 0.35); g.lineTo(w * 0.34, h * 0.04); g.closePath(); g.fill(); }, '#f7b733', { lip: 0.7 });
    P.layer((g) => { g.beginPath(); g.moveTo(-w * 0.1, h * 0.04); g.lineTo(w * 0.06, h * 0.3); g.lineTo(w * 0.16, h * 0.04); g.closePath(); g.fill(); }, '#ffe9a8', { lip: 0.5 });
    P.glow((g) => { g.beginPath(); g.moveTo(-w * 0.4, 0); g.lineTo(0, h); g.lineTo(w * 0.4, 0); g.closePath(); g.fill(); });
  };
  return [pts, paint];
}
export function brazierBowl(w = 1.6) {
  const pts = [[-w * 0.5, 0.55], [w * 0.5, 0.55], [w * 0.38, 0.15], [w * 0.1, 0.12], [0.1, 0], [-0.1, 0], [-0.1, 0.12], [-w * 0.38, 0.15]];
  const paint = (P) => {
    basePaint(C.bronzeDark, '#3d2c14')(P);
    P.draw((g) => { g.fillStyle = '#2a1c10'; g.fillRect(-w * 0.5, 0.5, w, 0.12); g.fillStyle = C.bronzePale; for (let x = -w * 0.4; x < w * 0.4; x += 0.32) { g.beginPath(); g.arc(x, 0.32, 0.05, 0, 7); g.fill(); } });
  };
  return [pts, paint];
}

// ---- purple smoke curls (the gathering darkness): solid paper curls, animated as movers ----
export function curlPiece(r = 0.8) {
  const pts = [];
  for (let i = 0; i <= 26; i++) { const a = i / 26 * Math.PI * 1.9, rr = r * (1 - i / 26 * 0.72); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.9 + r]); }
  for (let i = 26; i >= 0; i--) { const a = i / 26 * Math.PI * 1.9, rr = Math.max(0.12, r * (1 - i / 26 * 0.72) - r * 0.34); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.9 + r]); }
  const paint = (P) => {
    P.gradient(C.purpleDeep, '#2e1c4e', 0.6); P.felt(0.4);
    P.draw((g) => { g.strokeStyle = P2.rgba(C.purplePale, 0.45); g.lineWidth = r * 0.07; g.beginPath(); g.arc(0, r, r * 0.5, 0.4, 5.2); g.stroke(); });
  };
  return [pts, paint];
}

// ============================================================================
// FIGURES: small T-cross paper models. Front card + profile card behind per part.
// Faces +z (toward camera when yaw=0). Parts on pivots returned for animation.
// ============================================================================
function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, parent, back = 'mirror', name = '' } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: 84, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.y = ry; m.name = name; parent.add(m); return m;
}
const PROFILE = -Math.PI / 2;

function facePaint(skin, mood, hairCol) {
  return (P) => {
    P.gradient(skin, P2.shade(skin, -0.08), 0.3); P.felt(0.6);
    // Hair arc over the CROWN. In shape (user) space theta=+PI/2 is the top of the ellipse,
    // so the crown arc runs PI*0.12 .. PI*0.88. (PI*1.12..1.88 put it at the chin: the old black oval.)
    P.draw((g) => {
      g.strokeStyle = hairCol; g.lineWidth = 0.19; g.beginPath(); g.ellipse(0, 0.42, 0.32, 0.36, 0, Math.PI * 0.14, Math.PI * 0.86); g.stroke();
      g.fillStyle = C.ink;
      const browY = 0.33, eyeY = 0.2;
      if (mood === 'priest') { // stern angled brows, narrow eyes
        g.save(); g.translate(-0.17, browY); g.rotate(0.42); g.fillRect(-0.11, -0.035, 0.22, 0.07); g.restore();
        g.save(); g.translate(0.17, browY); g.rotate(-0.42); g.fillRect(-0.11, -0.035, 0.22, 0.07); g.restore();
        g.fillRect(-0.23, eyeY - 0.025, 0.12, 0.05); g.fillRect(0.11, eyeY - 0.025, 0.12, 0.05);
      } else if (mood === 'young') { // pain: brows wrenched up-inward, eyes squeezed to slits, grimace
        g.save(); g.translate(-0.17, browY + 0.03); g.rotate(-0.6); g.fillRect(-0.11, -0.03, 0.22, 0.06); g.restore();
        g.save(); g.translate(0.17, browY + 0.03); g.rotate(0.6); g.fillRect(-0.11, -0.03, 0.22, 0.06); g.restore();
        g.save(); g.translate(-0.17, eyeY); g.rotate(-0.25); g.fillRect(-0.09, -0.028, 0.18, 0.055); g.restore();
        g.save(); g.translate(0.17, eyeY); g.rotate(0.25); g.fillRect(-0.09, -0.028, 0.18, 0.055); g.restore();
      } else { // soldier: plain brows, round eyes
        g.fillRect(-0.26, browY, 0.18, 0.045); g.fillRect(0.08, browY, 0.18, 0.045);
        g.beginPath(); g.ellipse(-0.17, eyeY, 0.045, 0.06, 0, 0, 7); g.fill();
        g.beginPath(); g.ellipse(0.17, eyeY, 0.045, 0.06, 0, 0, 7); g.fill();
      }
      g.fillStyle = P2.shade(skin, -0.38); g.fillRect(-0.03, 0.03, 0.06, 0.13); // nose
      g.fillStyle = '#7a2e22';
      if (mood === 'young') { // open grimace with clenched teeth
        g.beginPath(); g.ellipse(0, -0.14, 0.11, 0.075, 0, 0, 7); g.fill();
        g.fillStyle = '#f4ead2'; g.fillRect(-0.085, -0.1, 0.17, 0.05);
        g.fillStyle = '#7a2e22';
      } else if (mood === 'priest') g.fillRect(-0.11, -0.11, 0.22, 0.04);
      else g.fillRect(-0.09, -0.12, 0.18, 0.035);
      if (mood === 'priest') { g.fillStyle = '#e2dccc'; g.beginPath(); g.ellipse(0, -0.27, 0.16, 0.12, 0, 0, 7); g.fill(); g.fillStyle = '#b9b2a2'; g.beginPath(); g.ellipse(0, -0.3, 0.1, 0.08, 0, 0, 7); g.fill(); } // beard below mouth
      if (mood === 'soldier') { g.strokeStyle = '#3a2a1a'; g.lineWidth = 0.035; g.beginPath(); g.ellipse(0, 0.18, 0.3, 0.34, 0, Math.PI * 1.25, Math.PI * 1.75); g.stroke(); } // helmet chin strap (thin line, bottom arc in user space)
      if (mood === 'young') { g.fillStyle = P2.rgba(C.purple, 0.5); g.beginPath(); g.ellipse(-0.31, 0.3, 0.07, 0.13, 0.3, 0, 7); g.fill(); g.beginPath(); g.ellipse(0.32, 0.18, 0.06, 0.11, -0.3, 0, 7); g.fill(); g.strokeStyle = P2.rgba(C.purpleDeep, 0.8); g.lineWidth = 0.045; g.beginPath(); g.moveTo(-0.2, 0.48); g.lineTo(-0.12, 0.34); g.lineTo(-0.2, 0.24); g.stroke(); } // purple creeping + temple vein
    });
  };
}
function torsoPaint(col, style) {
  return (P) => {
    P.gradient(col, P2.shade(col, -0.2), 0.35); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = P2.shade(col, -0.3); g.fillRect(-0.05, 0.1, 0.1, 1.0); // centre seam
      g.fillStyle = style === 'priest' ? C.gold : style === 'soldier' ? C.bronzePale : C.purple;
      g.fillRect(-0.42, 0.86, 0.84, 0.11); // belt / sash band
      g.fillStyle = P2.rgba('#f2e6c8', 0.9);
      if (style === 'priest') { g.beginPath(); g.moveTo(-0.2, 1.08); g.lineTo(0.2, 1.08); g.lineTo(0, 0.82); g.closePath(); g.fillStyle = C.gold; g.fill(); } // robe V + gold clasp triangle below
      if (style === 'young') { for (const bx of [-0.22, 0.22]) { g.fillStyle = P2.rgba(C.purple, 0.5); g.beginPath(); g.ellipse(bx, 0.45, 0.13, 0.2, bx, 0, 7); g.fill(); } }
    });
    if (style === 'soldier') P.marks('scale', { color: P2.shade(col, 0.3), alpha: 0.55, size: 0.11, region: { x0: -0.45, y0: 0.95, x1: 0.45, y1: 2.4 } });
    P.marks('dot', { color: P2.shade(col, -0.4), alpha: 0.3, size: 0.04, density: 0.4 });
  };
}

export function makeFigure(H, { style = 'young', seed = 1, scaleF = 1 } = {}) {
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const skin = style === 'young' ? C.skinYoung : C.skin;
  const torsoCol = style === 'priest' ? C.indigo : style === 'soldier' ? C.armour : '#b3a37e';
  const legCol = style === 'priest' ? C.indigoDark : style === 'soldier' ? '#6b6250' : '#7d7260';
  const T = 0.055, GAP = 0.035;
  const s = seed * 31 + 5;
  // --- legs (front cards, behind torso) ---
  const legPiece = () => [ [[-0.21, 0.16], [0.04, 0.16], [0.13, 0.95], [-0.13, 0.95]], (P) => { P.gradient(legCol, P2.shade(legCol, -0.15), 0.3); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = '#33241a'; ctx.fillRect(-0.22, 0, 0.3, 0.18); }); } ];
  const legs = [];
  for (const sx of [-1, 1]) {
    const hip = new H.THREE.Group(); hip.position.set(sx * 0.21, 0.98, -0.14); body.add(hip);
    cardMesh(H, legPiece(), s + legs.length, { y: -0.98, parent: hip, name: `${style} leg` });
    cardMesh(H, legPiece(), s + 20 + legs.length, { y: -0.98, z: -0.16, ry: PROFILE, parent: hip, name: `${style} leg side` });
    legs.push(hip);
  }
  // --- torso: front + profile + (priest robe skirt / cloak) ---
  const torsoY = 1.32;
  const torsoFront = style === 'priest'
    ? [trap(1.25, 0.92, -torsoY + 0.32, 1.45), torsoPaint(torsoCol, style)]
    : [trap(0.78, 0.95, 0, 1.18), torsoPaint(torsoCol, style)];
  cardMesh(H, torsoFront, s + 2, { y: torsoY - (style === 'priest' ? 0.32 : 0), z: 0.1, parent: body, name: `${style} torso` });
  if (style !== 'priest') { // tunic skirt front: covers the leg tops, hem band at the bottom
    const skirt = [trap(0.98, 0.82, 0, 0.55), (P) => { P.gradient(torsoCol, P2.shade(torsoCol, -0.22), 0.4); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = style === 'soldier' ? C.bronzePale : C.purple; ctx.fillRect(-0.49, 0.02, 0.98, 0.09); ctx.fillStyle = P2.shade(torsoCol, -0.35); ctx.fillRect(-0.03, 0.08, 0.06, 0.42); }); }];
    cardMesh(H, skirt, s + 34, { y: 0.92, z: 0.07, parent: body, name: `${style} skirt` });
  }
  const torsoSide = [trap(0.52, 0.55, 0, 1.14), (P) => { P.gradient(P2.shade(torsoCol, -0.08), P2.shade(torsoCol, -0.25), 0.3); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = P2.shade(torsoCol, 0.25); ctx.fillRect(0.08, 0.5, 0.12, 0.5); }); }];
  cardMesh(H, torsoSide, s + 3, { y: torsoY + 0.02, z: -0.27, ry: PROFILE, parent: body, name: `${style} torso side` }); // wholly behind the front card
  if (style === 'priest') { // hanging sash + wide sleeves trim print handled in arms
  }
  // cloak behind priest (own pivot at shoulders)
  let cloak = null;
  if (style === 'priest') {
    cloak = new H.THREE.Group(); cloak.position.set(0, 2.42, -0.42); body.add(cloak);
    const cloakPiece = [ [[-0.55, 0], [0.55, 0], [0.72, -1.7], [0.3, -1.95], [-0.3, -1.95], [-0.72, -1.7]], (P) => { basePaint(C.indigoDark, '#1e1c3e')(P); P.draw((ctx) => { ctx.strokeStyle = C.gold; ctx.lineWidth = 0.05; ctx.beginPath(); ctx.moveTo(-0.68, -1.72); ctx.lineTo(0.68, -1.72); ctx.stroke(); }); } ];
    cardMesh(H, cloakPiece, s + 4, { parent: cloak, back: (P) => basePaint(C.indigoDark)(P), name: 'priest cloak' });
  }
  // --- head group (pivot at neck) ---
  const headG = new H.THREE.Group(); headG.position.set(0, 2.5, 0.02); body.add(headG);
  const headPiece = [ell(0, 0.42, 0.4, 0.44, 26), facePaint(skin, style, style === 'soldier' ? C.hair : '#241a20')];
  cardMesh(H, headPiece, s + 6, { z: 0.1, parent: headG, name: `${style} head` });
  const headSidePiece = [ell(0, 0.42, 0.26, 0.38, 24), (P) => { P.gradient(P2.shade(skin, -0.04), P2.shade(skin, -0.16), 0.3); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = C.ink; ctx.beginPath(); ctx.ellipse(0.13, 0.44, 0.035, 0.05, 0, 0, 7); ctx.fill(); ctx.strokeStyle = '#241a20'; ctx.lineWidth = 0.08; ctx.beginPath(); ctx.ellipse(0, 0.42, 0.19, 0.3, 0, Math.PI * 0.45, Math.PI * 0.95); ctx.stroke(); }); }]; // smaller plain profile, mostly hidden behind the face card at 3/4 views
  cardMesh(H, headSidePiece, s + 7, { z: -0.3, ry: PROFILE, parent: headG, name: `${style} head side` }); // front edge stays behind the face card
  // headgear / hair
  if (style === 'priest') {
    const cap = [ [[-0.34, 0.72], [0.34, 0.72], [0.3, 1.22], [0.12, 1.34], [-0.12, 1.34], [-0.3, 1.22]], (P) => { basePaint(C.indigoDark, '#17142e')(P); P.draw((ctx) => { ctx.fillStyle = C.gold; ctx.fillRect(-0.34, 0.72, 0.68, 0.1); ctx.beginPath(); ctx.arc(0, 1.18, 0.09, 0, 7); ctx.fill(); }); } ];
    cardMesh(H, cap, s + 8, { z: 0.16, parent: headG, name: 'priest cap' }); // front cap only: a side cap read as a second cap at 3/4 views
  } else if (style === 'soldier') {
    const helm = [ [[-0.46, 0.62], [0.46, 0.62], [0.34, 1.02], [0.08, 1.3], [-0.08, 1.2], [-0.34, 1.02]], (P) => { basePaint(C.bronze, C.bronzeDark)(P); P.marks('scale', { color: P2.shade(C.bronze, 0.3), alpha: 0.5, size: 0.1 }); P.draw((ctx) => { ctx.fillStyle = C.bronzePale; ctx.beginPath(); ctx.arc(0, 1.26, 0.09, 0, 7); ctx.fill(); ctx.fillRect(-0.46, 0.6, 0.92, 0.07); }); } ];
    cardMesh(H, helm, s + 8, { z: 0.16, parent: headG, name: 'soldier helmet' }); // front helmet only (see priest cap)
  } else {
    const hairPiece = [ell(0, 0.8, 0.4, 0.17, 22), (P) => { basePaint(C.hair, '#171016')(P); }];
    cardMesh(H, hairPiece, s + 8, { z: 0.15, parent: headG, name: 'young hair' });
    const knot = [ell(0, 0.14, 0.15, 0.13, 16), (P) => { basePaint('#171016')(P); }];
    cardMesh(H, knot, s + 9, { y: 0.86, z: 0.12, parent: headG, name: 'young topknot' });
    cardMesh(H, knot, s + 10, { y: 0.86, z: -0.18, ry: PROFILE, parent: headG, name: 'young topknot side' });
  }
  // --- arms on shoulder pivots ---
  const sleeveW = style === 'priest' ? 0.3 : 0.22;
  const armPiece = () => [ [[-sleeveW / 2, 0.14], [sleeveW / 2, 0.14], [sleeveW * 0.42, -0.55], [0.13, -0.98], [0.05, -1.08], [-0.07, -1.0], [-sleeveW * 0.42, -0.55]], (P) => {
    P.gradient(torsoCol, P2.shade(torsoCol, -0.2), 0.35); P.felt(0.6);
    P.draw((ctx) => { ctx.fillStyle = skin; ctx.beginPath(); ctx.ellipse(0, -1.02, 0.11, 0.1, 0, 0, 7); ctx.fill(); if (style === 'priest') { ctx.fillStyle = C.gold; ctx.fillRect(-sleeveW * 0.48, -0.62, sleeveW * 0.96, 0.08); } });
  } ];
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new H.THREE.Group(); sh.position.set(sx * (style === 'priest' ? 0.55 : 0.52), 2.38, 0.04); body.add(sh);
    cardMesh(H, armPiece(), s + 12 + arms.length, { z: 0.08, parent: sh, name: `${style} arm` });
    cardMesh(H, armPiece(), s + 22 + arms.length, { z: -0.14, ry: PROFILE, parent: sh, name: `${style} arm side` });
    arms.push(sh);
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, headG, armL: arms[0], armR: arms[1], legs, cloak };
  return g;
}

// ---- spear (chunky shaft + leaf blade), pivot at butt ----
export function spearPiece(len = 4.6) {
  const pts = [[-0.07, 0], [0.07, 0], [0.07, len - 0.62], [0.2, len - 0.28], [0, len], [-0.2, len - 0.28], [-0.07, len - 0.62]];
  const paint = (P) => {
    P.gradient(C.wood, C.woodDark, 0.8); P.felt(0.6);
    P.draw((g) => { g.fillStyle = '#cfd6e2'; g.beginPath(); g.moveTo(-0.2, len - 0.62); g.lineTo(0.2, len - 0.62); g.lineTo(0, len); g.closePath(); g.fill(); g.fillStyle = '#8d99ad'; g.fillRect(0.02, len - 0.62, 0.06, 0.34); g.fillStyle = C.bronzeDark; g.fillRect(-0.1, len - 0.7, 0.2, 0.1); });
  };
  return [pts, paint];
}
export function swordPiece(len = 1.7) {
  const pts = [[-0.09, 0], [0.09, 0], [0.11, len - 0.3], [0, len], [-0.11, len - 0.3]];
  const paint = (P) => {
    P.gradient('#cfd6e2', '#8d99ad', 0.6); P.felt(0.4);
    P.draw((g) => { g.fillStyle = C.bronzeDark; g.fillRect(-0.22, 0.14, 0.44, 0.09); g.fillStyle = '#33241a'; g.fillRect(-0.07, -0.22, 0.14, 0.34); });
  };
  return [pts, paint];
}

// ---- Cổ Loa earth rampart segment: packed-earth face, grassy crest, stone specks ----
export function rampartPiece(w = 6, h = 2.8) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w * 0.42, h * 0.72], [w * 0.28, h], [-w * 0.28, h], [-w * 0.42, h * 0.72]];
  const paint = (P) => {
    P.gradient('#8f7a5c', '#6d5b44', 0.35); P.felt(0.8);
    P.marks('brick', { color: P2.shade('#7a6a54', -0.45), alpha: 0.4, size: 0.14 });
    P.layer((g) => { g.beginPath(); g.moveTo(-w * 0.3, h * 0.99); g.lineTo(w * 0.3, h * 0.99); g.lineTo(w * 0.4, h * 0.78); g.lineTo(-w * 0.4, h * 0.78); g.closePath(); g.fill(); }, '#46523e', { rim: 0.5 }); // grassy crest
    P.draw((g) => {
      g.fillStyle = P2.shade('#7a6a54', -0.3); g.fillRect(-w / 2, 0, w, h * 0.14);
      g.strokeStyle = P2.rgba('#cbb98f', 0.6); g.lineWidth = 0.09; g.beginPath(); g.moveTo(-w * 0.44, h * 0.72); g.lineTo(w * 0.44, h * 0.72); g.stroke();
      g.fillStyle = '#a9a7bc'; for (let x = -w * 0.4; x < w * 0.42; x += w * 0.13) { g.beginPath(); g.ellipse(x, h * (0.3 + 0.12 * Math.sin(x * 2.1)), 0.14, 0.09, 0.3, 0, 7); g.fill(); } // embedded stones
    });
    P.marks('dot', { color: P2.shade('#7a6a54', 0.3), alpha: 0.35, size: 0.05, density: 0.5 });
  };
  return [pts, paint];
}
