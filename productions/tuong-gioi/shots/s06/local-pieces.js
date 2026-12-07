// Shot 06 local pieces (to be merged into shared/pieces.js later): joss-paper money bills and
// ingots, bound bill bundles, sacks, the Tam Gioi portal ring, coin strings, the money-pile
// mounds, the golden flying creature, and Linh herself (modern Hanoi schoolgirl: white tee,
// jeans, black doll shoes, shoulder bob — per research.md chapter 7 description).
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { C, ell, trap, rectPts, sunStar, bird } from '../../shared/pieces.js';

export const MC = {
  billA: '#e3c478', billB: '#c99b45', billPale: '#f7ecc0', billDeep: '#a87c2e',
  paperCream: '#efe3c2', seamRed: '#a83a2e', portalPurple: '#5b3a8c', portalDeep: '#3c2560',
  portalPale: '#9a7fc4', nightGround: '#4a4578', jeans: '#4a5f8a', jeansDark: '#35486a',
  teeWhite: '#f2ead8', bobHair: '#1e1418',
};

// ---- soft moon (local copy of the shared moon without the big glow core: the glow read as a lamp) ----
export function softMoonPiece(r = 10) {
  const pts = ell(0, r, r, r, 44);
  const paint = (P) => {
    P.gradient(P2.shade(C.moon, 0.05), C.moonShade, 0.5); P.felt(0.5);
    for (const [x, y, rr] of [[-0.35, 0.3, 0.16], [0.3, -0.2, 0.2], [0.05, 0.55, 0.11], [-0.55, -0.35, 0.13], [0.55, 0.4, 0.09], [-0.15, -0.5, 0.12]])
      P.layer((g) => { g.beginPath(); g.ellipse(x * r, r + y * r, rr * r, rr * r * 0.8, 0.4, 0, 7); g.fill(); }, C.crater, { lip: 0.8, rim: 0.3 });
    P.draw((g) => { g.strokeStyle = P2.rgba(C.crater, 0.7); g.lineWidth = r * 0.025; g.beginPath(); g.arc(0, r, r * 0.8, 0, 7); g.stroke(); });
  };
  return [pts, paint];
}

// card in a group, same recipe as s01's cardIn
export function cardIn(H, piece, seed, o = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.05, edgeWidth: 0.03, pxPerUnit: 60, seed, back: o.back || 'mirror', folds: [], holes: o.holes || null });
  if (o.x !== undefined || o.y !== undefined || o.z !== undefined) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  if (o.rx) m.rotation.x = o.rx;
  if (o.ry) m.rotation.y = o.ry;
  if (o.rz) m.rotation.z = o.rz;
  if (o.parent) o.parent.add(m);
  return m;
}
function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, parent, back = 'mirror', name = '' } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: 84, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.y = ry; m.name = name; parent.add(m); return m;
}

// ---- a sheet of vàng mã joss money: gold-foil paper, ingots, coins with square holes, red seal ----
// outline centred on the origin (w x h) so movers can tumble it about its centre.
export function jossBillPiece(w = 2.2, h = 1.05, variant = 0) {
  const pts = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]];
  const paint = (P) => {
    P.gradient(MC.billPale, MC.billB, 0.45); P.felt(0.65);
    P.layer((g) => { // darker gold field inside the border
      g.fillStyle = MC.billA; g.fillRect(-w / 2 + w * 0.09, -h / 2 + h * 0.11, w * 0.82, h * 0.78);
    }, MC.billDeep, { lip: 0.7, rim: 0.5 });
    P.draw((g) => {
      // double border lines
      g.strokeStyle = MC.seamRed; g.lineWidth = h * 0.045; g.strokeRect(-w / 2 + w * 0.055, -h / 2 + h * 0.07, w * 0.89, h * 0.86);
      g.strokeStyle = P2.rgba(MC.billDeep, 0.8); g.lineWidth = h * 0.03; g.strokeRect(-w / 2 + w * 0.1, -h / 2 + h * 0.12, w * 0.8, h * 0.76);
      // gold ingots (thỏi vàng): little boat trapezoids with pale tops, a row of three
      const ing = (cx, cy, s) => {
        g.fillStyle = '#8a5f16'; g.beginPath();
        g.moveTo(cx - s, cy - s * 0.32); g.lineTo(cx + s, cy - s * 0.32); g.lineTo(cx + s * 0.55, cy + s * 0.3); g.lineTo(cx - s * 0.55, cy + s * 0.3); g.closePath(); g.fill();
        g.fillStyle = '#f7e39a'; g.beginPath(); g.ellipse(cx, cy + s * 0.08, s * 0.52, s * 0.2, 0, 0, 7); g.fill();
      };
      const iy = variant === 1 ? -h * 0.12 : h * 0.05;
      ing(-w * 0.24, iy, w * 0.11); ing(0, iy + h * 0.02, w * 0.13); ing(w * 0.24, iy, w * 0.11);
      if (variant === 2) { ing(-w * 0.12, iy - h * 0.24, w * 0.1); ing(w * 0.12, iy - h * 0.24, w * 0.1); }
      // ancient coins: bronze discs with a square hole
      const coin = (cx, cy, r) => {
        g.fillStyle = MC.billDeep; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fill();
        g.fillStyle = '#e9d18a'; g.beginPath(); g.arc(cx, cy, r * 0.78, 0, 7); g.fill();
        g.fillStyle = MC.billDeep; g.fillRect(cx - r * 0.3, cy - r * 0.3, r * 0.6, r * 0.6);
      };
      coin(-w * 0.38, h * 0.26, h * 0.13); coin(w * 0.38, h * 0.26, h * 0.13);
      coin(-w * 0.38, -h * 0.28, h * 0.11); coin(w * 0.38, -h * 0.28, h * 0.11);
      // red seal stamp + scribbled denomination lines
      g.fillStyle = MC.seamRed; g.fillRect(w * 0.3, -h * 0.4, w * 0.13, h * 0.2);
      g.fillStyle = P2.rgba('#f4e3ac', 0.9); g.fillRect(w * 0.325, -h * 0.355, w * 0.08, h * 0.045); g.fillRect(w * 0.325, -h * 0.27, w * 0.08, h * 0.045);
      g.strokeStyle = P2.rgba('#6e4a12', 0.75); g.lineWidth = h * 0.035; g.lineCap = 'round';
      for (let i = 0; i < 3; i++) { const yy = -h * 0.3 + i * h * 0.13; g.beginPath(); g.moveTo(-w * 0.2, yy); g.lineTo(w * 0.14 + (i % 2) * w * 0.05, yy); g.stroke(); }
    });
    P.marks('dot', { color: P2.shade(MC.billB, -0.3), alpha: 0.35, size: 0.045, density: 0.45 });
  };
  return [pts, paint];
}

// ---- one gold ingot (boat-shaped thỏi vàng with stacked smaller ones), base y=0 ----
export function ingotPiece(s = 1) {
  const pts = [[-0.9, 0.08], [0.9, 0.08], [0.62, 0.52], [-0.62, 0.52]];
  const paint = (P) => {
    P.gradient('#d9a441', '#9c6e1e', 0.4); P.felt(0.5);
    P.layer((g) => { g.beginPath(); g.ellipse(0, 0.5, 0.52, 0.2, 0, 0, 7); g.fill(); }, '#f7e39a', { lip: 0.8, rim: 0.5 });
    P.draw((g) => { g.fillStyle = P2.shade('#d9a441', -0.3); g.fillRect(-0.9, 0.08, 1.8, 0.1); g.fillStyle = '#6e4a12'; g.beginPath(); g.ellipse(0, 0.44, 0.3, 0.11, 0, 0, 7); g.fill(); });
    P.marks('dot', { color: '#ffe9a8', alpha: 0.5, size: 0.05, density: 0.3 });
  };
  return [pts.map(([x, y]) => [x * s, y * s]), paint];
}

// ---- bound bundle of joss bills (a tied stack), base y=0 ----
export function bundlePiece(w = 1.5, h = 1.9) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w / 2, h], [-w / 2, h]];
  const paint = (P) => {
    P.gradient(MC.billA, MC.billDeep, 0.35); P.felt(0.7);
    P.draw((g) => {
      // horizontal bill edges stacking up
      g.strokeStyle = P2.rgba('#6e4a12', 0.65); g.lineWidth = 0.05;
      for (let yy = 0.22; yy < h; yy += 0.24) { g.beginPath(); g.moveTo(-w / 2 + 0.04, yy); g.lineTo(w / 2 - 0.04, yy); g.stroke(); }
      // a loose bill fanned on top
      g.fillStyle = MC.billPale; g.beginPath();
      g.moveTo(-w * 0.34, h); g.lineTo(w * 0.2, h); g.lineTo(w * 0.42, h + h * 0.22); g.lineTo(-w * 0.12, h + h * 0.22); g.closePath(); g.fill();
      g.fillStyle = '#8a5f16'; g.beginPath(); g.ellipse(0.02 * w, h + h * 0.1, w * 0.13, h * 0.055, 0.3, 0, 7); g.fill();
      // red string ties: two thin verticals + a knot band
      g.fillStyle = MC.seamRed; g.fillRect(-w * 0.3, 0, 0.045, h); g.fillRect(w * 0.24, 0, 0.045, h);
      g.fillRect(-w * 0.36, h * 0.47, w * 0.72, h * 0.05);
      g.beginPath(); g.arc(0, h * 0.55, 0.07, 0, 7); g.fill();
    });
    P.marks('dot', { color: P2.shade(MC.billA, 0.25), alpha: 0.35, size: 0.04, density: 0.4 });
  };
  return [pts, paint];
}

// ---- burlap sack bulging with joss bills, base y=0 ----
export function sackPiece(w = 1.6, h = 2.0) {
  const pts = [[-w * 0.42, 0], [w * 0.42, 0], [w * 0.5, h * 0.3], [w * 0.46, h * 0.62], [w * 0.2, h * 0.8], [w * 0.18, h * 0.92], [w * 0.34, h], [-w * 0.1, h * 1.02], [-w * 0.3, h * 0.9], [-w * 0.2, h * 0.8], [-w * 0.46, h * 0.6], [-w * 0.5, h * 0.3]];
  const paint = (P) => {
    P.gradient('#9a7c56', '#6d543a', 0.4); P.felt(0.9);
    P.draw((g) => {
      // bills poking out of the mouth
      g.fillStyle = MC.billA; g.beginPath();
      g.moveTo(-w * 0.16, h * 0.9); g.lineTo(w * 0.08, h * 0.9); g.lineTo(w * 0.2, h * 1.14); g.lineTo(-w * 0.04, h * 1.14); g.closePath(); g.fill();
      g.fillStyle = '#8a5f16'; g.beginPath(); g.ellipse(w * 0.05, h * 1.02, w * 0.09, h * 0.04, 0.4, 0, 7); g.fill();
      // rope tie + patches
      g.fillStyle = P2.shade('#6d543a', -0.35); g.fillRect(-w * 0.22, h * 0.74, w * 0.44, h * 0.07);
      g.fillStyle = P2.rgba('#c9a87a', 0.8); g.fillRect(-w * 0.3, h * 0.3, w * 0.24, h * 0.18);
      g.strokeStyle = P2.rgba('#4a3822', 0.6); g.lineWidth = 0.035; g.strokeRect(-w * 0.3, h * 0.3, w * 0.24, h * 0.18);
      g.strokeStyle = P2.rgba('#54381f', 0.5);
      for (let yy = 0.18; yy < 0.7; yy += 0.16) { g.beginPath(); g.moveTo(-w * 0.44, h * yy); g.lineTo(w * 0.44, h * (yy + 0.03)); g.stroke(); }
    });
    P.marks('tick', { color: P2.shade('#9a7c56', -0.35), alpha: 0.4, size: 0.06, angle: 0.4 });
  };
  return [pts, paint];
}

// ---- stepped money-pile mound: stacked bill courses with ingots, base y=0 (use cross:true) ----
export function pileMoundPiece(w = 8, h = 2.4) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w * 0.4, h * 0.55], [w * 0.3, h * 0.85], [w * 0.12, h], [-w * 0.12, h], [-w * 0.3, h * 0.85], [-w * 0.4, h * 0.55]];
  const paint = (P) => {
    P.gradient(P2.shade(MC.billA, 0.05), MC.billDeep, 0.3); P.felt(0.7);
    P.draw((g) => {
      // bill-edge courses
      for (let yy = 0.3; yy < h * 0.9; yy += 0.34) {
        g.strokeStyle = P2.rgba('#6e4a12', 0.55); g.lineWidth = 0.055;
        g.beginPath(); g.moveTo(-w / 2 + yy * 1.4, yy); g.lineTo(w / 2 - yy * 1.4, yy); g.stroke();
        g.fillStyle = P2.rgba('#f4e3ac', 0.5);
        for (let x = -w / 2 + yy * 1.5 + 0.3; x < w / 2 - yy * 1.5; x += 0.85) g.fillRect(x, yy + 0.05, 0.5, 0.09);
      }
      // ingot silhouettes sprinkled on the courses
      g.fillStyle = '#8a5f16';
      for (let i = 0; i < 9; i++) { const x = -w * 0.36 + i * w * 0.09, yy = h * (0.25 + 0.55 * ((i * 37) % 10) / 10); g.beginPath(); g.ellipse(x, yy, 0.3, 0.13, 0.2, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: '#ffe9a8', alpha: 0.45, size: 0.05, density: 0.35 });
  };
  return [pts, paint];
}

// ---- Tam Gioi portal ring: purple band with gold rims, Dong Son sun-stars, coin row. Centred origin. ----
export function portalRingPiece(R = 7.5, band = 1.7) {
  const pts = ell(0, 0, R, R, 56);
  const inner = ell(0, 0, R - band, R - band, 56);
  const paint = (P) => {
    P.gradient(MC.portalPurple, MC.portalDeep, 0.25); P.felt(0.6);
    P.innerShade(P2.shade(MC.portalDeep, -0.4), { alpha: 0.4, blurPx: 9 });
    P.draw((g) => {
      const ring = (r, col, lw) => { g.strokeStyle = col; g.lineWidth = lw; g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke(); };
      ring(R - band * 0.18, C.gold, R * 0.035);
      ring(R - band * 0.82, C.bronzePale, R * 0.03);
      ring(R - band * 0.5, P2.rgba(C.bronzeDark, 0.85), R * 0.045);
      // coin row around the band: bronze discs with square holes
      const n = 16;
      for (let i = 0; i < n; i++) {
        const a = i / n * Math.PI * 2 + 0.2, cx = Math.cos(a) * (R - band * 0.5), cy = Math.sin(a) * (R - band * 0.5), r = band * 0.21;
        g.fillStyle = C.bronzeDark; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fill();
        g.fillStyle = C.bronzePale; g.beginPath(); g.arc(cx, cy, r * 0.8, 0, 7); g.fill();
        g.fillStyle = MC.portalDeep; g.fillRect(cx - r * 0.28, cy - r * 0.28, r * 0.56, r * 0.56);
      }
      // Dong Son sun-stars seated between the coins, outer plinth ring of little birds
      g.fillStyle = C.gold;
      for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + 0.39; sunStar(g, Math.cos(a) * (R - band * 0.5), Math.sin(a) * (R - band * 0.5), band * 0.17, 12); }
    });
    P.marks('dot', { color: P2.rgba(MC.portalPale, 0.7), alpha: 0.4, size: 0.06, density: 0.3 });
  };
  return [pts, paint, [inner]];
}

// ---- pillar under the portal: timber post with a Dong Son medallion, base y=0 ----
export function portalPillarPiece(w = 1.5, h = 7) {
  const pts = trap(w, w * 0.8, 0, h);
  const paint = (P) => {
    P.gradient('#4a3a5e', MC.portalDeep, 0.3); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = P2.shade('#4a3a5e', -0.3); g.fillRect(-w * 0.5, 0, w, h * 0.08);
      g.fillStyle = C.gold; g.fillRect(-w * 0.42, h * 0.94, w * 0.84, h * 0.035);
      // bronze drum medallion mid-post
      const cy = h * 0.55, r = w * 0.44;
      g.fillStyle = C.bronzeDark; g.beginPath(); g.arc(0, cy, r, 0, 7); g.fill();
      g.fillStyle = C.bronzePale; g.beginPath(); g.arc(0, cy, r * 0.8, 0, 7); g.fill();
      g.fillStyle = C.bronzeDark; sunStar(g, 0, cy, r * 0.4, 14);
      for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + 0.4; bird(g, Math.cos(a) * r * 0.58, cy + Math.sin(a) * r * 0.58, r * 0.16, a + 1.85); }
      g.fillStyle = C.bronzePale;
      for (let yy = h * 0.12; yy < h * 0.42; yy += h * 0.1) { g.beginPath(); g.arc(-w * 0.22, yy, 0.09, 0, 7); g.fill(); g.beginPath(); g.arc(w * 0.22, yy, 0.09, 0, 7); g.fill(); }
    });
    P.marks('tick', { color: P2.shade('#4a3a5e', 0.3), alpha: 0.4, size: 0.06, angle: 1.4 });
  };
  return [pts, paint];
}

// ---- hanging string of ancient coins (foreground dressing), top y=0 going down ----
export function coinStringPiece(len = 3.2, coins = 5) {
  const pts = [[-0.09, 0], [0.09, 0], [0.14, -len], [-0.14, -len]];
  const paint = (P) => {
    P.fill('#5a4a2a');
    P.draw((g) => {
      for (let i = 0; i < coins; i++) {
        const cy = -len * (i + 0.62) / coins, r = 0.34;
        g.fillStyle = C.bronzeDark; g.beginPath(); g.arc(0, cy, r, 0, 7); g.fill();
        g.fillStyle = C.bronzePale; g.beginPath(); g.arc(0, cy, r * 0.82, 0, 7); g.fill();
        g.fillStyle = '#4a3820'; g.fillRect(-r * 0.32, cy - r * 0.32, r * 0.64, r * 0.64);
        g.strokeStyle = P2.rgba('#6e5226', 0.9); g.lineWidth = 0.06; g.beginPath(); g.arc(0, cy, r * 0.62, 0, 7); g.stroke();
      }
    });
  };
  return [pts, paint];
}

// ---- the golden flying creature of chapter 7: square tail, long beak, gold feathered wings ----
// body card centred at origin, head up (+y); wings are separate cards on pivots (side = -1 left, +1 right)
export function birdBodyPiece(s = 1) {
  const pts = [[-0.5, -0.55], [0.5, -0.55], [0.62, 0.1], [0.3, 0.62], [0.14, 1.0], [-0.14, 1.0], [-0.3, 0.62], [-0.62, 0.1]];
  const paint = (P) => {
    P.gradient('#d9a94a', '#9c6e26', 0.35); P.felt(0.55);
    P.draw((g) => {
      // square tail fan below the body (the chapter's big square tail)
      g.fillStyle = '#b57f24'; g.fillRect(-0.55, -1.35, 1.1, 0.85);
      g.strokeStyle = P2.rgba('#6e4a12', 0.8); g.lineWidth = 0.07;
      for (let x = -0.4; x <= 0.41; x += 0.27) { g.beginPath(); g.moveTo(x, -0.55); g.lineTo(x, -1.3); g.stroke(); }
      g.fillStyle = '#f7e39a'; g.fillRect(-0.55, -1.35, 1.1, 0.12);
      // long beak pointing up-forward in the print (bird flies toward +y in print space)
      g.fillStyle = '#e8d9ae'; g.beginPath(); g.moveTo(-0.13, 0.95); g.lineTo(0.13, 0.95); g.lineTo(0.02, 1.62); g.closePath(); g.fill();
      g.fillStyle = '#8a5f16'; g.beginPath(); g.ellipse(0, 1.1, 0.1, 0.07, 0, 0, 7); g.fill(); // eye band
      g.fillStyle = C.ink; g.beginPath(); g.ellipse(-0.17, 0.82, 0.05, 0.06, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(0.17, 0.82, 0.05, 0.06, 0, 0, 7); g.fill();
      // red crest tuft
      g.strokeStyle = MC.seamRed; g.lineWidth = 0.09; g.lineCap = 'round';
      for (const dx of [-0.16, 0, 0.16]) { g.beginPath(); g.moveTo(dx, 0.98); g.quadraticCurveTo(dx * 1.6, 1.25, dx * 2.1, 1.42); g.stroke(); }
      // breast feather scallops
      g.strokeStyle = P2.rgba('#6e4a12', 0.7); g.lineWidth = 0.06;
      for (let yy = -0.3; yy < 0.5; yy += 0.24) { g.beginPath(); g.moveTo(-0.4, yy); g.quadraticCurveTo(0, yy - 0.18, 0.4, yy); g.stroke(); }
    });
    P.marks('tick', { color: P2.shade('#d9a94a', -0.35), alpha: 0.45, size: 0.09, angle: 0.5 });
  };
  return [pts.map(([x, y]) => [x * s, y * s]), paint];
}
export function birdWingPiece(side = 1, s = 1) {
  const pts = [[0, 0.35], [side * 1.5, 0.85], [side * 2.5, 0.95], [side * 2.85, 0.55], [side * 2.2, 0.1], [side * 1.3, -0.25], [side * 0.4, -0.3]];
  const paint = (P) => {
    P.gradient('#d9a94a', '#8a5f16', 0.4); P.felt(0.55);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#6e4a12', 0.75); g.lineWidth = 0.07;
      for (let i = 1; i <= 4; i++) { const x = side * i * 0.55; g.beginPath(); g.moveTo(x * 0.4, 0.3); g.lineTo(x + side * 0.25, 0.62 - i * 0.07); g.stroke(); }
      g.fillStyle = P2.rgba('#f7e39a', 0.85);
      for (let i = 0; i < 5; i++) { g.beginPath(); g.ellipse(side * (0.6 + i * 0.45), 0.32 - i * 0.04, 0.2, 0.09, side * 0.3, 0, 7); g.fill(); }
    });
    P.marks('scale', { color: P2.shade('#d9a94a', -0.3), alpha: 0.5, size: 0.11 });
  };
  return [pts.map(([x, y]) => [x * s, y * s]), paint];
}

// ============================================================================
// LINH — SUPERSEDED (2026-12-07 fix pass): scene.js now imports the canonical teen Linh
// from ../s04/local-pieces.js (makeModernFigure) so she matches shot 4. This local
// makeLinh is kept unused for reference; do not merge it into shared.
// A 15-year-old Hanoi schoolgirl paper model (front + profile cards per
// part, pivots at shoulders/hips/neck). White tee, jeans, black doll shoes,
// shoulder-length bob with a straight fringe. Face: wide dizzy eyes looking up,
// raised brows, open "O" mouth, blush. userData.parts for poses.
// ============================================================================
function linhFacePaint(P) {
  const skin = '#f6dcb4';
  P.gradient(skin, P2.shade(skin, -0.08), 0.3); P.felt(0.6);
  P.draw((g) => {
    // bob hair: straight fringe across the forehead + side locks to the jaw
    g.fillStyle = MC.bobHair;
    g.beginPath(); g.ellipse(0, 0.42, 0.37, 0.4, 0, Math.PI * 0.08, Math.PI * 0.92); g.lineTo(0.34, 0.6); g.lineTo(-0.34, 0.6); g.closePath(); g.fill();
    g.fillRect(-0.4, 0.02, 0.15, 0.52); g.fillRect(0.25, 0.02, 0.15, 0.52); // side locks
    g.fillStyle = P2.shade(MC.bobHair, 0.35);
    g.beginPath(); g.ellipse(-0.08, 0.68, 0.2, 0.08, 0.3, 0, 7); g.fill(); // hair sheen
    // raised brows wrenched up-inward (startled rects, as in shared young face), big round eyes
    g.fillStyle = MC.bobHair;
    g.save(); g.translate(-0.18, 0.33); g.rotate(0.55); g.fillRect(-0.11, -0.028, 0.22, 0.056); g.restore();
    g.save(); g.translate(0.18, 0.33); g.rotate(-0.55); g.fillRect(-0.11, -0.028, 0.22, 0.056); g.restore();
    g.fillStyle = '#ffffff';
    g.beginPath(); g.ellipse(-0.18, 0.16, 0.095, 0.115, 0, 0, 7); g.fill();
    g.beginPath(); g.ellipse(0.18, 0.16, 0.095, 0.115, 0, 0, 7); g.fill();
    g.fillStyle = C.ink;
    g.beginPath(); g.ellipse(-0.17, 0.21, 0.045, 0.055, 0, 0, 7); g.fill();
    g.beginPath(); g.ellipse(0.19, 0.21, 0.045, 0.055, 0, 0, 7); g.fill();
    g.fillStyle = '#ffffff';
    g.beginPath(); g.arc(-0.155, 0.23, 0.016, 0, 7); g.fill(); g.beginPath(); g.arc(0.205, 0.23, 0.016, 0, 7); g.fill();
    g.fillStyle = P2.shade(skin, -0.38); g.fillRect(-0.03, 0.0, 0.06, 0.12);
    // open O mouth (a falling scream) + tongue hint
    g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, -0.12, 0.14, 0.17, 0, 0, 7); g.fill();
    g.fillStyle = '#c46a5a'; g.beginPath(); g.ellipse(0, -0.2, 0.07, 0.055, 0, 0, 7); g.fill();
    // blush + a sweat drop at the temple
    g.fillStyle = P2.rgba('#e8866a', 0.55);
    g.beginPath(); g.ellipse(-0.3, -0.06, 0.09, 0.055, 0.25, 0, 7); g.fill();
    g.beginPath(); g.ellipse(0.3, -0.06, 0.09, 0.055, -0.25, 0, 7); g.fill();
    g.fillStyle = P2.rgba('#bcd6f2', 0.9);
    g.beginPath(); g.moveTo(0.34, 0.42); g.quadraticCurveTo(0.3, 0.3, 0.34, 0.24); g.quadraticCurveTo(0.38, 0.3, 0.34, 0.42); g.fill();
  });
}
function linhProfilePaint(H) {
  return (P) => {
    const skin = '#f2d5ac';
    P.gradient(P2.shade(skin, -0.04), P2.shade(skin, -0.16), 0.3); P.felt(0.6);
    P.draw((g) => {
      // bob mass covering the back of the head, one wide eye, small open mouth
      g.fillStyle = MC.bobHair; g.beginPath(); g.ellipse(-0.05, 0.46, 0.24, 0.34, 0.15, 0, 7); g.fill();
      g.fillRect(-0.26, 0.08, 0.16, 0.5);
      g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(0.1, 0.3, 0.07, 0.09, 0, 0, 7); g.fill();
      g.fillStyle = C.ink; g.beginPath(); g.ellipse(0.13, 0.34, 0.035, 0.045, 0, 0, 7); g.fill();
      g.strokeStyle = MC.bobHair; g.lineWidth = 0.05; g.beginPath(); g.arc(0.1, 0.42, 0.09, Math.PI * 1.15, Math.PI * 1.8); g.stroke();
      g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0.16, 0.08, 0.045, 0.06, 0, 0, 7); g.fill();
    });
  };
}
export function makeLinh(H, { seed = 1, scaleF = 1.42 } = {}) {
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const skin = '#f6dcb4';
  const s = seed * 31 + 7;
  // --- legs: jeans front + profile, white sock band, black doll shoe in the print ---
  const legPiece = () => [ [[-0.2, 0.16], [0.05, 0.16], [0.12, 0.95], [-0.12, 0.95]], (P) => {
    P.gradient(MC.jeans, MC.jeansDark, 0.3); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = P2.shade(MC.jeans, 0.25); ctx.fillRect(-0.13, 0.34, 0.05, 0.5); // seam highlight
      ctx.fillStyle = '#8a6a3a'; ctx.fillRect(-0.14, 0.24, 0.27, 0.04); // cuff stitch line above sock
      ctx.fillStyle = '#f2ead8'; ctx.fillRect(-0.16, 0.16, 0.3, 0.1); // white sock
      ctx.fillStyle = '#221418'; ctx.beginPath(); ctx.ellipse(0.02, 0.07, 0.19, 0.09, 0, 0, 7); ctx.fill(); // doll shoe
      ctx.fillStyle = '#5a4a3a'; ctx.beginPath(); ctx.arc(0.05, 0.16, 0.045, 0, 7); ctx.fill(); // shoe button
    });
  } ];
  const legs = [];
  for (const sx of [-1, 1]) {
    const hip = new H.THREE.Group(); hip.position.set(sx * 0.2, 0.98, -0.14); body.add(hip);
    cardMesh(H, legPiece(), s + legs.length, { y: -0.98, parent: hip, name: 'linh leg' });
    cardMesh(H, legPiece(), s + 20 + legs.length, { y: -0.98, z: -0.15, ry: -Math.PI / 2, parent: hip, name: 'linh leg side' });
    legs.push(hip);
  }
  // --- torso: white tee front + profile, jeans waistband, grandma's gold ring pendant ---
  const torsoPaint = (P) => {
    P.gradient(MC.teeWhite, P2.shade(MC.teeWhite, -0.14), 0.35); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = MC.jeans; ctx.fillRect(-0.4, 0.02, 0.8, 0.22); // jeans waistband
      ctx.fillStyle = '#c9a45c'; ctx.fillRect(-0.06, 0.1, 0.12, 0.1); // buckle
      ctx.fillStyle = '#e8b4c4'; ctx.beginPath(); ctx.ellipse(0, 1.12, 0.26, 0.09, 0, 0, 7); ctx.fill(); // pink collar
      ctx.strokeStyle = '#8a6a3a'; ctx.lineWidth = 0.035; // pendant on its cord
      ctx.beginPath(); ctx.moveTo(-0.16, 1.1); ctx.lineTo(0, 0.82); ctx.lineTo(0.16, 1.1); ctx.stroke();
      ctx.fillStyle = C.gold; ctx.beginPath(); ctx.arc(0, 0.78, 0.075, 0, 7); ctx.fill();
      ctx.fillStyle = '#8a5f16'; ctx.fillRect(-0.03, 0.75, 0.06, 0.06);
      ctx.fillStyle = P2.rgba('#e8b4c4', 0.9); // small heart print on the tee
      ctx.beginPath(); ctx.moveTo(0.24, 0.52); ctx.bezierCurveTo(0.1, 0.66, 0.3, 0.74, 0.24, 0.6); ctx.bezierCurveTo(0.18, 0.74, 0.38, 0.66, 0.24, 0.52); ctx.fill();
    });
    P.marks('dot', { color: P2.shade(MC.teeWhite, -0.25), alpha: 0.25, size: 0.04, density: 0.3 });
  };
  cardMesh(H, [trap(0.8, 0.92, 0, 1.18), torsoPaint], s + 2, { y: 1.32, z: 0.1, parent: body, name: 'linh torso' });
  const torsoSide = [trap(0.52, 0.55, 0, 1.14), (P) => { P.gradient(P2.shade(MC.teeWhite, -0.1), P2.shade(MC.teeWhite, -0.24), 0.3); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = MC.jeans; ctx.fillRect(-0.26, 0, 0.52, 0.2); }); }];
  cardMesh(H, torsoSide, s + 3, { y: 1.34, z: -0.25, ry: -Math.PI / 2, parent: body, name: 'linh torso side' });
  // --- head group (pivot at neck) ---
  const headG = new H.THREE.Group(); headG.position.set(0, 2.5, 0.02); body.add(headG);
  cardMesh(H, [ell(0, 0.42, 0.42, 0.46, 26), linhFacePaint], s + 6, { z: 0.1, parent: headG, name: 'linh head' });
  cardMesh(H, [ell(0, 0.42, 0.27, 0.39, 24), linhProfilePaint(H)], s + 7, { z: -0.28, ry: -Math.PI / 2, parent: headG, name: 'linh head side' });
  // (flyaway tufts tried in rounds 1-2 read as horns at review size — removed; the bob
  // side locks in the face print carry her hair. strands=[] keeps the pose code simple.)
  const strands = [];
  // --- arms: short tee sleeve + bare forearm + hand, on shoulder pivots ---
  const armPiece = () => [ [[-0.13, 0.14], [0.13, 0.14], [0.11, -0.5], [0.12, -0.98], [0.05, -1.08], [-0.05, -1.0], [-0.11, -0.5]], (P) => {
    P.gradient(skin, P2.shade(skin, -0.1), 0.3); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = MC.teeWhite; ctx.fillRect(-0.13, -0.02, 0.26, 0.3); // tee sleeve
      ctx.fillStyle = '#e8b4c4'; ctx.fillRect(-0.13, -0.02, 0.26, 0.05); // sleeve trim
      ctx.fillStyle = skin; ctx.beginPath(); ctx.ellipse(0, -1.02, 0.11, 0.1, 0, 0, 7); ctx.fill(); // hand
    });
  } ];
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new H.THREE.Group(); sh.position.set(sx * 0.5, 2.36, 0.04); body.add(sh);
    cardMesh(H, armPiece(), s + 12 + arms.length, { z: 0.08, parent: sh, name: 'linh arm' });
    cardMesh(H, armPiece(), s + 22 + arms.length, { z: -0.13, ry: -Math.PI / 2, parent: sh, name: 'linh arm side' });
    arms.push(sh);
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, headG, armL: arms[0], armR: arms[1], legs, strands };
  return g;
}
