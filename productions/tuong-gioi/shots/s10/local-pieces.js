// Shot 10 local pieces (merge into shared/pieces.js later if worth sharing).
// The Great Banyan Seal: giant banyan trunk/fins, buttress roots, aerial roots, canopy
// leaf clusters, ferns, banana leaves, stones, mushrooms, the glowing turtle shell,
// the seal crack + glow halo, joss-paper offering bundles and paper lanterns.
// Palette (research row 9): deep banyan green, root brown, moon gold, shade dark, joss white.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { C, ell, sunStar, bird } from '../../shared/pieces.js';

export const BC = {
  bark: '#7d5c3e', barkDark: '#4f3823', barkPale: '#a37f58', barkShade: '#3a2a1c',
  root: '#6e5040', rootPale: '#93735c',
  moss: '#557a3e', mossLight: '#72905288',
  leafDeep: '#38582c', leaf: '#557a44', leafLight: '#7fa065', leafPale: '#a8bf88',
  fern: '#4d7038', fernLight: '#729052',
  gold: '#e8b64e', goldPale: '#f7dc9a', sealGold: '#c9a45c',
  jossWhite: '#f2ecd8', jossGold: '#e9c46a', jossRed: '#b03024',
  lanternRed: '#c0402a', lanternGold: '#e8b64e',
  stone: '#7d8478', stoneDark: '#565f52',
  shell: '#7a6a4a', shellDark: '#55452c', shellPale: '#9a8a64',
  glow: '#ffd97a',
};

function base(P, c0, c1 = null) {
  P.gradient(c0, c1 || P2.shade(c0, -0.18), 0.35);
  P.felt(0.65);
  P.innerShade(P2.shade(c0, -0.55), { alpha: 0.32, blurPx: 7 });
}
export function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0, parent, back = 'mirror', name = '', px = 36 } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.06, edgeWidth: 0.04, pxPerUnit: px, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.name = name; if (parent) parent.add(m); return m;
}
function barkDraw(g, w, h, cx = 0, cy0 = 0, cy1 = null) {
  const top = cy1 === null ? h : cy1;
  // vertical wavy bark streaks, dark and pale, full value steps
  for (let i = 0; i < 26; i++) {
    const x = cx - w / 2 + (i / 26) * w + Math.sin(i * 7.3) * w * 0.012;
    g.strokeStyle = i % 2 ? P2.rgba(BC.barkDark, 0.55) : P2.rgba(BC.barkPale, 0.5);
    g.lineWidth = w * (0.012 + (i % 3) * 0.006);
    g.beginPath(); g.moveTo(x, cy0);
    for (let yy = cy0; yy <= top; yy += (top - cy0) / 6) g.lineTo(x + Math.sin(yy * 1.4 + i) * w * 0.014, yy);
    g.stroke();
  }
  // knot whorls
  for (const [kx, ky, kr] of [[cx - w * 0.22, h * 0.62, w * 0.055], [cx + w * 0.26, h * 0.34, w * 0.045], [cx + w * 0.05, h * 0.82, w * 0.04]]) {
    g.strokeStyle = P2.rgba(BC.barkDark, 0.75); g.lineWidth = kr * 0.3;
    for (let r = kr; r > kr * 0.25; r -= kr * 0.3) { g.beginPath(); g.ellipse(kx, ky, r, r * 1.35, 0.2, 0, 7); g.stroke(); }
    g.fillStyle = BC.barkShade; g.beginPath(); g.ellipse(kx, ky, kr * 0.32, kr * 0.45, 0.2, 0, 7); g.fill();
  }
}
function mossDraw(g, w, h, baseY = 0) {
  g.fillStyle = P2.rgba(BC.moss, 0.85);
  g.beginPath();
  g.moveTo(-w / 2, baseY + h * 0.16);
  for (let i = 0; i <= 10; i++) { const x = -w / 2 + i * w / 10; g.lineTo(x, baseY + h * (0.13 + 0.07 * Math.sin(i * 2.4 + 1))); }
  g.lineTo(w / 2, baseY); g.lineTo(-w / 2, baseY); g.closePath(); g.fill();
  g.fillStyle = P2.rgba(BC.leafLight, 0.7);
  for (let i = 0; i < 9; i++) { const x = -w * 0.42 + i * w * 0.1; g.beginPath(); g.ellipse(x, baseY + h * (0.1 + 0.05 * Math.sin(i * 3.1)), w * 0.05, h * 0.035, i, 0, 7); g.fill(); }
}
// Dong Son seal ring printed around a centre: sun star + bird ring + studs (on trunk/fin face)
export function sealRingDraw(g, cx, cy, r) {
  g.strokeStyle = BC.sealGold; g.lineWidth = r * 0.07;
  g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke();
  g.lineWidth = r * 0.04;
  g.beginPath(); g.arc(cx, cy, r * 0.78, 0, 7); g.stroke();
  g.fillStyle = BC.sealGold; sunStar(g, cx, cy, r * 0.3, 14);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + 0.39; bird(g, cx + Math.cos(a) * r * 0.89, cy + Math.sin(a) * r * 0.89, r * 0.1, a + Math.PI / 2); }
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; g.beginPath(); g.arc(cx + Math.cos(a) * r * 1.13, cy + Math.sin(a) * r * 1.13, r * 0.035, 0, 7); g.fill(); }
}
// ---- giant banyan trunk front card: buttress flare at base, seal ring carved mid-face ----
export function banyanTrunkPiece(w = 11, h = 15) {
  const pts = [
    [-w * 0.52, 0], [-w * 0.3, 0], [-w * 0.44, h * 0.05], [-w * 0.4, h * 0.2], [-w * 0.34, h * 0.48],
    [-w * 0.3, h * 0.78], [-w * 0.22, h], [w * 0.22, h], [w * 0.3, h * 0.78], [w * 0.34, h * 0.48],
    [w * 0.4, h * 0.2], [w * 0.44, h * 0.05], [w * 0.3, 0], [w * 0.52, 0], [w * 0.3, h * 0.02],
    [w * 0.18, h * 0.09], [-w * 0.18, h * 0.09], [-w * 0.3, h * 0.02],
  ];
  const paint = (P) => {
    P.gradient(BC.bark, BC.barkDark, 0.3); P.felt(0.8);
    P.draw((g) => {
      barkDraw(g, w * 0.86, h);
      // deep vertical crease shadows between root toes at the base
      g.fillStyle = P2.rgba(BC.barkShade, 0.65);
      for (const tx of [-0.3, -0.1, 0.12, 0.3]) g.fillRect(w * tx - w * 0.012, 0, w * 0.024, h * 0.13);
      sealRingDraw(g, w * 0.08, h * 0.3, Math.min(w * 0.16, h * 0.13));
      mossDraw(g, w * 0.95, h, 0);
      // moonlit pale rim strokes on the right (lit) edge
      g.strokeStyle = P2.rgba('#cfe0b8', 0.5); g.lineWidth = w * 0.014;
      g.beginPath(); g.moveTo(w * 0.31, h * 0.12); g.lineTo(w * 0.27, h * 0.55); g.lineTo(w * 0.21, h * 0.97); g.stroke();
    });
    P.marks('dot', { color: P2.shade(BC.bark, 0.3), alpha: 0.35, size: 0.06, density: 0.5 });
    P.layer((g) => { // mossy shoulder where the canopy branches leave
      g.fillStyle = BC.moss; g.beginPath();
      g.moveTo(-w * 0.28, h * 0.9); g.lineTo(w * 0.28, h * 0.9); g.lineTo(w * 0.24, h * 1.0); g.lineTo(-w * 0.24, h * 1.0); g.closePath(); g.fill();
    }, BC.moss, { rim: 0.5 });
  };
  return [pts, paint];
}
// ---- buttress root fin: triangular plate from trunk (x=0) tapering to a ground tip ----
export function rootFinPiece(len = 7, ht = 3.4) {
  const pts = [[0, 0], [len * 0.96, 0], [len, ht * 0.1], [len * 0.8, ht * 0.34], [len * 0.45, ht * 0.62], [0, ht]];
  const paint = (P) => {
    P.gradient(BC.root, BC.barkDark, 0.45); P.felt(0.8);
    P.draw((g) => {
      barkDraw(g, len * 0.9, ht, len * 0.45, 0);
      // mossy top edge strip following the fin slope
      g.fillStyle = P2.rgba(BC.moss, 0.9);
      g.beginPath(); g.moveTo(0, ht); g.lineTo(len * 0.45, ht * 0.62); g.lineTo(len * 0.8, ht * 0.34); g.lineTo(len, ht * 0.1);
      g.lineTo(len * 0.92, ht * 0.16); g.lineTo(len * 0.72, ht * 0.4); g.lineTo(len * 0.4, ht * 0.68); g.lineTo(0, ht * 0.92); g.closePath(); g.fill();
      g.fillStyle = P2.rgba(BC.leafLight, 0.65);
      for (let i = 0; i < 8; i++) { const x = len * (0.08 + i * 0.1), y = ht * (0.92 - i * 0.1); g.beginPath(); g.ellipse(x, y, len * 0.035, ht * 0.045, 0.5, 0, 7); g.fill(); }
      // root toe knuckles near the tip
      g.strokeStyle = P2.rgba(BC.barkShade, 0.7); g.lineWidth = ht * 0.03;
      g.beginPath(); g.arc(len * 0.9, ht * 0.08, ht * 0.09, 0.4, 4.4); g.stroke();
    });
    P.marks('dot', { color: P2.shade(BC.root, 0.3), alpha: 0.35, size: 0.05, density: 0.5 });
  };
  return [pts, paint];
}
// ---- standing root-slab fin (the seal face): short trunk slab with the carved ring ----
export function rootSlabPiece(w = 4.4, h = 5.6) {
  const pts = [
    [-w * 0.5, 0], [w * 0.5, 0], [w * 0.42, h * 0.3], [w * 0.46, h * 0.62], [w * 0.3, h * 0.88],
    [w * 0.12, h], [-w * 0.16, h * 0.97], [-w * 0.38, h * 0.8], [-w * 0.44, h * 0.45], [-w * 0.48, h * 0.18],
  ];
  const paint = (P) => {
    P.gradient(BC.root, BC.barkDark, 0.4); P.felt(0.8);
    P.draw((g) => {
      barkDraw(g, w * 0.88, h);
      sealRingDraw(g, 0, h * 0.42, Math.min(w * 0.27, h * 0.2));
      mossDraw(g, w * 0.9, h, 0);
      g.strokeStyle = P2.rgba('#cfe0b8', 0.45); g.lineWidth = w * 0.02;
      g.beginPath(); g.moveTo(w * 0.4, h * 0.15); g.lineTo(w * 0.36, h * 0.6); g.stroke();
    });
    P.marks('dot', { color: P2.shade(BC.root, 0.3), alpha: 0.35, size: 0.05, density: 0.5 });
  };
  return [pts, paint];
}
// ---- seal crack: jagged vertical slit, dark mouth with a molten gold seam ----
export function crackSeamPiece(h = 3.2, wdt = 0.55) {
  const pts = [];
  for (let i = 0; i <= 7; i++) { const y = i / 7 * h; pts.push([-wdt / 2 * (0.6 + 0.4 * Math.sin(i * 2.6)) - (i % 2 ? wdt * 0.18 : 0), y]); }
  for (let i = 7; i >= 0; i--) { const y = i / 7 * h; pts.push([wdt / 2 * (0.6 + 0.4 * Math.cos(i * 2.2)) + (i % 2 ? -wdt * 0.12 : 0), y]); }
  const paint = (P) => {
    P.fill('#120c08'); P.felt(0.4);
    P.draw((g) => {
      // golden seam bleeding up the centre
      g.strokeStyle = BC.gold; g.lineWidth = wdt * 0.34; g.lineCap = 'round';
      g.beginPath(); g.moveTo(0, h * 0.04);
      for (let i = 1; i <= 6; i++) g.lineTo(Math.sin(i * 2.4) * wdt * 0.16, i / 7 * h);
      g.stroke();
      g.strokeStyle = BC.goldPale; g.lineWidth = wdt * 0.14;
      g.beginPath(); g.moveTo(wdt * 0.05, h * 0.06);
      for (let i = 1; i <= 5; i++) g.lineTo(wdt * 0.05 + Math.sin(i * 2.4 + 0.4) * wdt * 0.12, (i + 0.4) / 7 * h);
      g.stroke();
      // side branch cracks
      g.strokeStyle = P2.rgba(BC.gold, 0.85); g.lineWidth = wdt * 0.1;
      for (const [sx, sy, ex, ey] of [[-0.05, 0.55, -0.42, 0.68], [0.04, 0.35, 0.4, 0.44], [-0.03, 0.22, -0.34, 0.3]]) {
        g.beginPath(); g.moveTo(sx * wdt * 2, sy * h); g.lineTo(ex * wdt * 2, ey * h); g.stroke();
      }
    });
    P.glow((g) => { g.beginPath(); g.moveTo(0, 0); g.lineTo(wdt * 0.3, h * 0.5); g.lineTo(0, h); g.lineTo(-wdt * 0.3, h * 0.5); g.closePath(); g.fill(); });
  };
  return [pts, paint];
}
// ---- golden glow halo: thin 12-ray starburst (pulses/turns behind shell and crack) ----
export function glowStarPiece(r = 1.6) {
  const pts = [];
  for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2, rr = i % 2 ? r * 0.42 : r; pts.push([Math.cos(a) * rr, Math.sin(a) * rr]); }
  const paint = (P) => {
    P.gradient('#d99a36', '#a86a1e', 0.5); P.felt(0.35);
    P.draw((g) => { g.fillStyle = P2.rgba(BC.goldPale, 0.8); g.beginPath(); g.arc(0, 0, r * 0.17, 0, 7); g.fill(); });
    P.glow((g) => { g.beginPath(); g.arc(0, 0, r * 0.3, 0, 7); g.fill(); });
  };
  return [pts, paint];
}
// ---- aerial root strand: hanging tapered root with ring bands ----
export function aerialRootPiece(len = 5) {
  const w0 = len * 0.024;
  const pts = [[-w0, 0], [w0, 0], [w0 * 0.72, len * 0.55], [w0 * 0.4, len * 0.88], [0, len], [-w0 * 0.45, len * 0.88], [-w0 * 0.8, len * 0.55]];
  const paint = (P) => {
    P.gradient(BC.rootPale, BC.root, 0.6); P.felt(0.6);
    P.draw((g) => {
      g.fillStyle = P2.rgba(BC.barkDark, 0.8);
      for (let yy = 0.5; yy < len * 0.92; yy += len * 0.16) g.fillRect(-w0 * 1.05, yy, w0 * 2.1, len * 0.03);
      g.fillStyle = P2.rgba('#e8dcc0', 0.6); g.fillRect(-w0 * 0.55, len * 0.1, w0 * 0.3, len * 0.6);
      g.fillStyle = P2.rgba(BC.moss, 0.75); g.beginPath(); g.ellipse(0, len * 0.06, w0 * 1.15, len * 0.045, 0, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}
// ---- thick banyan limb/branch (tapered, slight forks) ----
export function branchPiece(len = 8, wdt = 1.1) {
  const pts = [[0, -wdt * 0.3], [len * 0.55, -wdt * 0.22], [len, 0], [len * 0.62, wdt * 0.1], [len * 0.3, wdt * 0.34], [len * 0.16, wdt * 0.62], [len * 0.1, wdt * 0.3], [0, wdt * 0.42]];
  const paint = (P) => {
    P.gradient(BC.bark, BC.barkDark, 0.5); P.felt(0.75);
    P.draw((g) => {
      g.strokeStyle = P2.rgba(BC.barkDark, 0.6); g.lineWidth = wdt * 0.05;
      for (let i = 0; i < 7; i++) { g.beginPath(); g.moveTo(len * 0.06 + i * len * 0.13, -wdt * 0.2); g.lineTo(len * 0.12 + i * len * 0.13, wdt * 0.26); g.stroke(); }
      g.fillStyle = P2.rgba(BC.moss, 0.85);
      for (let i = 0; i < 7; i++) { g.beginPath(); g.ellipse(len * (0.14 + i * 0.12), wdt * 0.28, len * 0.05, wdt * 0.09, 0.3, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: P2.shade(BC.bark, 0.3), alpha: 0.3, size: 0.05, density: 0.45 });
  };
  return [pts, paint];
}
// ---- canopy leaf cluster: chunky scalloped lobes, 3+ value steps, veins, new leaves ----
export function leafClusterPiece(w = 6, hgt = 3.4) {
  const pts = [];
  const N = 36;
  for (let i = 0; i <= N; i++) {
    const a = i / N * Math.PI * 2;
    const rr = 1 + 0.16 * Math.sin(a * 5 + 0.7) + 0.1 * Math.sin(a * 9);
    const x = Math.cos(a) * w * 0.5 * rr, y = hgt * 0.5 + Math.sin(a) * hgt * 0.5 * rr;
    pts.push([x, y]);
  }
  const paint = (P) => {
    P.gradient(BC.leaf, BC.leafDeep, 0.45); P.felt(0.7);
    // inner leaf lobes in stepped values
    for (const [lx, ly, lr, col] of [[-0.22, 0.15, 0.3, BC.leafLight], [0.08, 0.3, 0.34, BC.leaf], [0.3, 0.02, 0.26, BC.leafDeep], [-0.02, -0.18, 0.3, '#476e36']]) {
      P.layer((g) => { g.fillStyle = col; g.beginPath(); g.ellipse(lx * w, hgt * 0.5 + ly * hgt, lr * w, lr * hgt * 1.15, lx * 2, 0, 7); g.fill(); }, col, { lip: 0.7, rim: 0.35 });
    }
    P.draw((g) => {
      // veins
      g.strokeStyle = P2.rgba(BC.leafDeep, 0.7); g.lineWidth = w * 0.012;
      for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2 + 0.3; g.beginPath(); g.moveTo(0, hgt * 0.5); g.lineTo(Math.cos(a) * w * 0.42, hgt * 0.5 + Math.sin(a) * hgt * 0.4); g.stroke(); }
      // pale new-leaf tips catching moonlight
      g.fillStyle = P2.rgba(BC.leafPale, 0.9);
      for (const [lx, ly] of [[-0.3, 0.62], [0.12, 0.78], [0.38, 0.5], [-0.08, 0.86]]) { g.beginPath(); g.ellipse(lx * w, ly * hgt, w * 0.055, hgt * 0.07, lx * 3, 0, 7); g.fill(); }
      // a few gold moon glints
      g.fillStyle = P2.rgba(BC.goldPale, 0.8);
      for (const [lx, ly] of [[-0.2, 0.4], [0.28, 0.66], [0.02, 0.24]]) { g.beginPath(); g.arc(lx * w, ly * hgt, w * 0.02, 0, 7); g.fill(); }
    });
  };
  return [pts, paint];
}
// ---- banana leaf (long pointed blade with midrib) ----
export function bananaLeafPiece(len = 3.4, wdt = 0.85) {
  const pts = [[0, 0], [wdt * 0.42, len * 0.3], [wdt * 0.34, len * 0.72], [0, len], [-wdt * 0.34, len * 0.72], [-wdt * 0.42, len * 0.3]];
  const paint = (P) => {
    P.gradient(BC.leafLight, BC.leaf, 0.45); P.felt(0.65);
    P.draw((g) => {
      g.strokeStyle = BC.leafDeep; g.lineWidth = len * 0.025;
      g.beginPath(); g.moveTo(0, len * 0.04); g.lineTo(0, len * 0.96); g.stroke();
      g.lineWidth = len * 0.012;
      for (let i = 0; i < 7; i++) { const y = len * (0.16 + i * 0.11); g.beginPath(); g.moveTo(0, y); g.lineTo(wdt * 0.3, y + len * 0.05); g.moveTo(0, y); g.lineTo(-wdt * 0.3, y + len * 0.05); g.stroke(); }
      g.fillStyle = P2.rgba(BC.leafPale, 0.8); g.beginPath(); g.ellipse(wdt * 0.14, len * 0.62, wdt * 0.12, len * 0.06, 0.5, 0, 7); g.fill();
    });
    P.marks('tick', { color: P2.shade(BC.leaf, 0.3), alpha: 0.4, size: 0.07, angle: 0.5 });
  };
  return [pts, paint];
}
// ---- fern fan: five wide arching frond blades notched at 40% height (never thin spikes) ----
export function fernPiece(w = 3, hgt = 2) {
  const fronds = 5;
  const frond = (i) => {
    const t = i / (fronds - 1);                       // 0 left .. 1 right
    const bx = -w * 0.42 + t * w * 0.84;
    const tipX = bx + (t - 0.5) * w * 0.34;
    const tipY = hgt * (0.55 + 0.45 * Math.sin(Math.PI * (0.18 + t * 0.64)));
    return { bx, tipX, tipY, hw: w * 0.085 };
  };
  const pts = [[-w * 0.5, 0]];
  for (let i = 0; i < fronds; i++) {
    const f = frond(i);
    pts.push([f.bx - f.hw, hgt * 0.32], [(f.bx + f.tipX) / 2 - f.hw * 0.8, f.tipY * 0.62], [f.tipX, f.tipY], [(f.bx + f.tipX) / 2 + f.hw * 0.8, f.tipY * 0.62], [f.bx + f.hw, hgt * 0.3]);
  }
  pts.push([w * 0.5, 0]);
  const paint = (P) => {
    P.gradient(BC.fernLight, BC.fern, 0.4); P.felt(0.65);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#e6efc8', 0.85); g.lineWidth = w * 0.016; g.lineCap = 'round';
      for (let i = 0; i < fronds; i++) { const f = frond(i); g.beginPath(); g.moveTo(f.bx, hgt * 0.05); g.quadraticCurveTo((f.bx + f.tipX) / 2, f.tipY * 0.6, f.tipX, f.tipY * 0.94); g.stroke(); }
      g.strokeStyle = P2.rgba(BC.fern, 0.7); g.lineWidth = w * 0.01;
      for (let i = 0; i < fronds; i++) { const f = frond(i); for (let k = 1; k <= 3; k++) { const y = hgt * 0.18 * k; g.beginPath(); g.moveTo(f.bx, y); g.lineTo(f.bx - f.hw * 0.7, y + hgt * 0.07); g.moveTo(f.bx, y); g.lineTo(f.bx + f.hw * 0.7, y + hgt * 0.07); g.stroke(); } }
      g.fillStyle = P2.rgba(BC.leafPale, 0.8);
      for (const [lx, ly] of [[-0.2, 0.75], [0.05, 0.98], [0.28, 0.72]]) { g.beginPath(); g.ellipse(lx * w, ly * hgt * 0.55, w * 0.05, hgt * 0.045, lx * 2, 0, 7); g.fill(); }
    });
    P.marks('tick', { color: P2.shade(BC.fern, 0.4), alpha: 0.45, size: 0.06, angle: 0.9 });
  };
  return [pts, paint];
}
// ---- the turtle shell (mai rùa): scute dome, gold seams, 3 gold coins + tiny banyan glyph ----
export function shellPiece(r = 0.85) {
  const pts = [];
  for (let i = 0; i <= 20; i++) { const a = Math.PI * (1 - i / 20); pts.push([Math.cos(a) * r, Math.sin(a) * r * 0.78 + r * 0.12]); }
  pts.push([r * 0.92, 0], [-r * 0.92, 0]);
  const paint = (P) => {
    P.gradient('#8f7a54', BC.shellDark, 0.35); P.felt(0.6);
    P.draw((g) => {
      // scute divisions: concentric arcs + radials, dark ink
      g.strokeStyle = P2.rgba(BC.shellDark, 0.85); g.lineWidth = r * 0.045;
      for (const rr of [0.34, 0.58, 0.8]) { g.beginPath(); g.ellipse(0, r * 0.12, r * rr, r * rr * 0.78, 0, Math.PI, 0); g.stroke(); }
      for (const a of [0.5, 0.95, 1.57, 2.2, 2.65]) { g.beginPath(); g.moveTo(Math.cos(a) * r * 0.3, r * 0.12 + Math.sin(a) * r * 0.3 * 0.78); g.lineTo(Math.cos(a) * r * 0.88, r * 0.12 + Math.sin(a) * r * 0.88 * 0.78); g.stroke(); }
      // glowing gold seams along two scute rings
      g.strokeStyle = BC.gold; g.lineWidth = r * 0.035;
      g.beginPath(); g.ellipse(0, r * 0.12, r * 0.58, r * 0.58 * 0.78, 0, Math.PI * 1.05, Math.PI * 1.95); g.stroke();
      g.beginPath(); g.ellipse(0, r * 0.12, r * 0.82, r * 0.82 * 0.78, 0, Math.PI * 0.15, Math.PI * 0.8); g.stroke();
      // rim band + studs
      g.fillStyle = BC.shellDark; g.fillRect(-r * 0.92, 0, r * 1.84, r * 0.1);
      g.fillStyle = BC.goldPale;
      for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(-r * 0.8 + i * r * 0.2, r * 0.05, r * 0.035, 0, 7); g.fill(); }
      // three gold coins, top-right corner glyph
      for (let i = 0; i < 3; i++) {
        const cx = r * (0.42 + i * 0.17), cy = r * (0.72 - i * 0.02);
        g.fillStyle = BC.gold; g.beginPath(); g.arc(cx, cy, r * 0.065, 0, 7); g.fill();
        g.fillStyle = BC.shellDark; g.fillRect(cx - r * 0.028, cy - r * 0.028, r * 0.056, r * 0.056);
      }
      // tiny banyan glyph, top-left: trunk + canopy blob + aerial strands
      g.strokeStyle = BC.shellDark; g.lineWidth = r * 0.03;
      g.beginPath(); g.moveTo(-r * 0.52, r * 0.34); g.lineTo(-r * 0.52, r * 0.72); g.stroke();
      g.fillStyle = BC.moss; g.beginPath(); g.ellipse(-r * 0.52, r * 0.8, r * 0.16, r * 0.1, 0, 0, 7); g.fill();
      g.strokeStyle = BC.moss; g.lineWidth = r * 0.018;
      for (const dx of [-0.1, 0, 0.1]) { g.beginPath(); g.moveTo(-r * 0.52 + dx * r, r * 0.74); g.lineTo(-r * 0.52 + dx * r * 1.3, r * 0.52); g.stroke(); }
      // centre sun-star map mark
      g.fillStyle = BC.gold; sunStar(g, 0, r * 0.42, r * 0.13, 14);
    });
    P.glow((g) => { g.fillStyle = BC.gold; g.beginPath(); g.arc(0, r * 0.42, r * 0.09, 0, 7); g.fill(); });
  };
  return [pts, paint];
}
// ---- joss-paper offering bundle (stack of white/gold sheets, red stamps) ----
export function jossBundlePiece(w = 1.15, hgt = 1.5) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w * 0.46, hgt * 0.78], [w * 0.3, hgt], [-w * 0.32, hgt], [-w * 0.47, hgt * 0.76]];
  const paint = (P) => {
    base(P, BC.jossWhite, '#cfc4a4');
    P.draw((g) => {
      // sheet layers
      for (let i = 0; i < 5; i++) { g.fillStyle = i % 2 ? P2.rgba(BC.jossGold, 0.75) : P2.rgba('#e6dcc0', 0.9); g.fillRect(-w * 0.47, hgt * (0.08 + i * 0.17), w * 0.94, hgt * 0.09); }
      // string band
      g.fillStyle = BC.jossRed; g.fillRect(-w * 0.06, 0, w * 0.12, hgt * 0.96);
      // red seal stamps + gold coin prints
      g.fillStyle = BC.jossRed;
      for (const [sx, sy] of [[-0.3, 0.5], [0.28, 0.34], [-0.18, 0.78]]) { g.save(); g.translate(sx * w, sy * hgt); g.rotate(0.3); g.fillRect(-w * 0.055, -w * 0.055, w * 0.11, w * 0.11); g.restore(); }
      g.fillStyle = BC.gold;
      for (const [sx, sy] of [[0.24, 0.62], [-0.28, 0.26]]) { g.beginPath(); g.arc(sx * w, sy * hgt, w * 0.07, 0, 7); g.fill(); }
      g.fillStyle = BC.jossWhite; g.fillRect(-w * 0.3, hgt * 0.12, w * 0.14, hgt * 0.05); // flame lick highlight
    });
    P.marks('hatch', { color: P2.shade(BC.jossWhite, -0.3), alpha: 0.3, size: 0.04, angle: 0.1 });
  };
  return [pts, paint];
}
// ---- round paper lantern (warm festival/joss lantern, sun-star print) ----
export function lanternPiece(r = 0.8) {
  const pts = ell(0, r, r, r * 0.84, 26);
  const paint = (P) => {
    base(P, BC.lanternRed, '#8a2a18');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#5e150d', 0.75); g.lineWidth = r * 0.045;
      for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(i * r * 0.27, r * 0.24); g.lineTo(i * r * 0.3, r * 1.76); g.stroke(); }
      g.fillStyle = BC.lanternGold; g.fillRect(-r * 0.42, r * 1.74, r * 0.84, r * 0.12); g.fillRect(-r * 0.42, r * 0.14, r * 0.84, r * 0.12);
      g.fillStyle = BC.goldPale; sunStar(g, 0, r, r * 0.3, 14);
      g.strokeStyle = BC.lanternGold; g.lineWidth = r * 0.045;
      for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(i * r * 0.13, r * 0.14); g.lineTo(i * r * 0.16, -r * 0.14); g.stroke(); }
      g.fillStyle = P2.rgba('#ffe9a8', 0.3); g.beginPath(); g.ellipse(0, r, r * 0.2, r * 0.15, 0, 0, 7); g.fill();
    });
    P.glow((g) => { g.beginPath(); g.ellipse(0, r, r * 0.4, r * 0.3, 0, 0, 7); g.fill(); });
  };
  return [pts, paint];
}
// ---- mossy stepping stone slab ----
export function stoneSlabPiece(w = 2.2, hgt = 1.05) {
  const pts = [[-w / 2, hgt * 0.12], [-w * 0.28, hgt * 0.55], [-w * 0.08, hgt * 0.92], [w * 0.24, hgt], [w * 0.46, hgt * 0.6], [w * 0.5, hgt * 0.18], [w * 0.3, 0], [-w * 0.3, 0]];
  const paint = (P) => {
    P.gradient(BC.stone, BC.stoneDark, 0.45); P.felt(0.75);
    P.draw((g) => {
      g.fillStyle = P2.rgba(BC.moss, 0.8);
      for (const [mx, my] of [[-0.28, 0.3], [0.18, 0.62], [0.32, 0.22]]) { g.beginPath(); g.ellipse(mx * w, my * hgt, w * 0.1, hgt * 0.09, mx * 3, 0, 7); g.fill(); }
      g.strokeStyle = P2.rgba(BC.stoneDark, 0.7); g.lineWidth = hgt * 0.04;
      g.beginPath(); g.moveTo(-w * 0.3, hgt * 0.5); g.lineTo(-w * 0.05, hgt * 0.62); g.lineTo(w * 0.16, hgt * 0.45); g.stroke();
      g.fillStyle = P2.rgba('#d8e2c8', 0.5); g.beginPath(); g.ellipse(-w * 0.1, hgt * 0.8, w * 0.16, hgt * 0.08, 0.2, 0, 7); g.fill();
    });
    P.marks('dot', { color: P2.shade(BC.stone, -0.4), alpha: 0.4, size: 0.045, density: 0.5 });
  };
  return [pts, paint];
}
// ---- mushroom cluster at the root base ----
export function mushroomPiece(s = 0.5) {
  const pts = [[-s * 0.16, 0], [s * 0.16, 0], [s * 0.14, s * 0.7], [s * 0.5, s * 0.72], [s * 0.44, s * 1.05], [s * 0.1, s * 1.22], [-s * 0.22, s * 1.16], [-s * 0.48, s * 0.95], [-s * 0.42, s * 0.7], [-s * 0.14, s * 0.68]];
  const paint = (P) => {
    base(P, '#d9c9a8', '#a8936e');
    P.draw((g) => {
      g.fillStyle = '#8a6a48'; g.beginPath(); g.ellipse(0, s * 1.0, s * 0.42, s * 0.16, 0, Math.PI, 0); g.fill();
      g.fillStyle = P2.rgba('#f4ead2', 0.85);
      for (const [dx, dy] of [[-0.2, 1.08], [0.12, 1.14], [0.3, 0.98]]) { g.beginPath(); g.ellipse(dx * s, dy * s, s * 0.05, s * 0.035, 0, 0, 7); g.fill(); }
      g.fillStyle = P2.rgba(BC.moss, 0.7); g.beginPath(); g.ellipse(-s * 0.1, s * 0.15, s * 0.16, s * 0.07, 0.3, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}
// ---- pale incense smoke curl (mover at the offering) ----
export function smokeCurlPiece(r = 0.6) {
  const pts = [];
  for (let i = 0; i <= 26; i++) { const a = i / 26 * Math.PI * 1.9, rr = r * (1 - i / 26 * 0.72); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.9 + r]); }
  for (let i = 26; i >= 0; i--) { const a = i / 26 * Math.PI * 1.9, rr = Math.max(0.12, r * (1 - i / 26 * 0.72) - r * 0.34); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.9 + r]); }
  const paint = (P) => {
    P.gradient('#e8e2d2', '#a9b39a', 0.6); P.felt(0.4);
    P.draw((g) => { g.strokeStyle = P2.rgba('#8a9a7a', 0.6); g.lineWidth = r * 0.06; g.beginPath(); g.arc(0, r, r * 0.5, 0.4, 5.2); g.stroke(); });
  };
  return [pts, paint];
}
export { sunStar, bird, C };
