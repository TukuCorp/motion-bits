// Shot 11 local pieces (to be merged into shared/pieces.js later if worth sharing).
// Row 11: pull-back over Làng Đa to the village gate sign "TƯỞNG GIỚI".
// Palette (row): banyan green, moon gold, village browns, sign white, one red offering lantern.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard, boxFold, prismFold } from 'papercraft/lib/paperkit-3d.js';
import { ell, trap, rectPts, sunStar, bird } from '../../shared/pieces.js';

export const VC = {
  earth: '#5d4c34', earthDark: '#463a28', grass: '#4c6034', grassDark: '#37492a',
  path: '#9a8a68', pathPale: '#b3a37e', stone: '#8d8ca3', stoneDark: '#66638a',
  leafA: '#4e6e38', leafB: '#3c582c', leafC: '#648a46', leafDark: '#2c4420',
  bark: '#7d5f40', barkDark: '#57402a', thatch: '#b3a06a', thatchDark: '#8a7648',
  tile: '#8f6f58', tileDark: '#6d5240', wallEarth: '#c2b08c', wood: '#86643e', woodDark: '#5f4228',
  cream: '#f4ecd8', inkBrown: '#4a2410', bronze: '#9c7a3a', bronzePale: '#c9a45c', gold: '#d9a441',
  bamboo: '#718c4c', bambooPale: '#a8b878',
};
function base(P, c0, c1 = null) {
  P.gradient(c0, c1 || P2.shade(c0, -0.18), 0.35);
  P.felt(0.7);
  P.innerShade(P2.shade(c0, -0.55), { alpha: 0.3, blurPx: 7 });
}
export function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0, parent, back = 'mirror', name = '', ppu = 72 } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: ppu, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.name = name; if (parent) parent.add(m); return m;
}
const blobPts = (cx, cy, r, lobes = 6, ph = 0) => Array.from({ length: 30 }, (_, i) => {
  const a = i / 30 * Math.PI * 2, rr = r * (1 + 0.16 * Math.sin(a * lobes + ph) + 0.07 * Math.sin(a * 11 + ph * 2));
  return [cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * 0.82];
});

// ---- the gate sign board: cream board, dark letters "TƯỞNG GIỚI", Đông Sơn stars at the ends ----
// Reviewer fixes (rounds after clip): (1) the name read "TƯƠNG GIỚI" — the hỏi hook on Ở (U+1EDE) was
// lost at the old board size/foreshortening. (2) Ư/Ở rendered at lowercase height next to full capitals.
// Fixes: precomposed string via explicit escapes, full-Vietnamese font stack, much larger board
// (see scene gate), and segment layout with per-glyph ascent matching (see text block below).
export function gateSignPiece(w = 14, h = 3.3) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    base(P, VC.cream, '#ddd2b2');
    const FS = 1.65;
    P.draw((g) => {
      // double border + bronze corner studs
      g.strokeStyle = VC.inkBrown; g.lineWidth = 0.15; g.strokeRect(-w / 2 + 0.24, 0.24, w - 0.48, h - 0.48);
      g.lineWidth = 0.055; g.strokeRect(-w / 2 + 0.46, 0.46, w - 0.92, h - 0.92);
      g.fillStyle = VC.bronze;
      for (const [sx, sy] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) { g.beginPath(); g.arc(sx * (w / 2 - 0.34), h / 2 + sy * (h / 2 - 0.34), 0.12, 0, 7); g.fill(); }
      // Đông Sơn sun-stars flanking the words
      const starR = h * 0.21, ringR = h * 0.29;
      g.fillStyle = VC.bronze; sunStar(g, -w / 2 + 1.25, h / 2, starR, 14); sunStar(g, w / 2 - 1.25, h / 2, starR, 14);
      g.strokeStyle = VC.bronze; g.lineWidth = 0.07;
      g.beginPath(); g.arc(-w / 2 + 1.25, h / 2, ringR, 0, 7); g.stroke();
      g.beginPath(); g.arc(w / 2 - 1.25, h / 2, ringR, 0, 7); g.stroke();
      // the name — drawn counter-flipped so it reads correctly on the card face.
      // Explicit escapes: T + Ư(U+01AF) + Ở(U+1EDE, Ơ + hỏi hook) + NG + space + GI + Ớ(U+1EDA) + I
      // Reviewer fix 2: in the resolved font the Ư/Ở capitals render SHORTER than T/N/G (mixed case look).
      // So the word is laid out segment by segment on one baseline, and each horn/accented capital is
      // font-sized up by (T ascent / its ascent) measured live in the browser — cap heights then match T
      // exactly, whatever font the stack resolves to (Segoe UI / Arial / Tahoma bold all carry U+01AF+U+1EDE).
      const FONT = (px) => `700 ${px}px "Segoe UI", Arial, Tahoma, "Be Vietnam Pro", "Noto Sans", sans-serif`;
      g.save();
      g.translate(0, h / 2);
      g.scale(1, -1);
      g.textAlign = 'left'; g.textBaseline = 'alphabetic';
      const ascOf = (ch, px) => { g.font = FONT(px); const mm = g.measureText(ch); return mm.actualBoundingBoxAscent ?? px * 0.72; };
      const ascT = ascOf('T', FS) || FS * 0.72;
      const kFor = (ch) => Math.min(1.5, Math.max(1, ascT / (ascOf(ch, FS) || FS * 0.72)));
      const segs = [
        ['T', 1],
        ['\u01AF', kFor('\u01AF')],
        ['\u1EDE', kFor('\u1EDE')],
        ['NG GI', 1],
        ['\u1EDA', kFor('\u1EDA')],
        ['I', 1],
      ];
      let totalW = 0;
      for (const [s, k] of segs) { g.font = FONT(FS * k); totalW += g.measureText(s).width; }
      const fit = Math.min(1, (w - 3.9) / (totalW || w * 0.7));
      g.scale(fit, fit);
      const baseY = ascT / 2; // in this counter-flipped space ascenders run toward -y (verified by capture)
      const drawSegs = (ox, oy, col) => {
        g.fillStyle = col;
        let x = -totalW / 2 + ox;
        for (const [s, k] of segs) { g.font = FONT(FS * k); g.fillText(s, x, baseY + oy); x += g.measureText(s).width; }
      };
      drawSegs(0.05, -0.055, 'rgba(122,84,40,0.55)');
      drawSegs(0, 0, VC.inkBrown);
      g.restore();
    });
    // NOTE (reviewer fix): a manual hỏi hook over the Ơ was tried two ways and both failed in print —
    // a direct stroke ghosted mirrored on the bottom border (the print pass replays strokes under a
    // flipped transform), and a P.layer appliqué blew up into a blob. The shipped sign therefore relies
    // on the precomposed Ở (U+1EDE) from the full-Vietnamese font stack below, at the enlarged board
    // size where its hook renders clearly (verified in zoomed test/end crops).
    P.marks('dot', { color: '#b3a37e', alpha: 0.25, size: 0.04, density: 0.3 });
  };
  return [pts, paint];
}

// ---- Vietnamese village house: rammed-earth walls, plank door, lit lattice windows, thatch or tile gable roof ----
export function makeHouse(H, { seed = 1, w = 6.6, d = 4.6, wallH = 2.7, roofH = 1.9, thatch = true, x = 0, z = 0 } = {}) {
  const frontPaint = (P) => {
    base(P, VC.wallEarth, '#9a8663');
    P.marks('brick', { color: P2.shade(VC.wallEarth, -0.3), alpha: 0.28, size: 0.13 });
    P.draw((g) => {
      g.fillStyle = P2.shade(VC.wallEarth, -0.32); g.fillRect(-w / 2, 0, w, wallH * 0.16); // plinth
      // central plank door with lintel + studs
      const dw = w * 0.3, dh = wallH * 0.8;
      g.fillStyle = VC.woodDark; g.fillRect(-dw / 2 - 0.12, dh, dw + 0.24, 0.14);
      g.fillStyle = '#6d4c2c'; g.fillRect(-dw / 2, 0.06, dw, dh);
      g.strokeStyle = '#3a2814'; g.lineWidth = 0.05;
      for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(-dw / 2 + dw * i / 4, 0.1); g.lineTo(-dw / 2 + dw * i / 4, dh); g.stroke(); }
      g.fillStyle = VC.bronzePale;
      for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { g.beginPath(); g.arc(-dw / 2 + dw * (0.25 + i * 0.25), 0.35 + j * dh * 0.3, 0.055, 0, 7); g.fill(); }
      g.fillStyle = VC.woodDark; g.beginPath(); g.arc(dw * 0.32, dh * 0.52, 0.09, 0, 7); g.fill(); // ring handle boss
      // lit lattice windows either side (warm amber, night)
      for (const sx of [-1, 1]) {
        const wx = sx * w * 0.29, ww = w * 0.2, wh = wallH * 0.42, wy = wallH * 0.3;
        g.fillStyle = '#3a2a16'; g.fillRect(wx - ww / 2 - 0.09, wy - 0.09, ww + 0.18, wh + 0.18);
        g.fillStyle = '#e8a83e'; g.fillRect(wx - ww / 2, wy, ww, wh);
        g.fillStyle = 'rgba(255,214,130,0.85)'; g.fillRect(wx - ww / 2 + 0.08, wy + wh * 0.55, ww * 0.4, wh * 0.3);
        g.strokeStyle = '#3a2a16'; g.lineWidth = 0.055;
        for (let i = 0; i <= 3; i++) { g.beginPath(); g.moveTo(wx - ww / 2 + ww * i / 3, wy); g.lineTo(wx - ww / 2 + ww * i / 3, wy + wh); g.stroke(); }
        for (let j = 0; j <= 2; j++) { g.beginPath(); g.moveTo(wx - ww / 2, wy + wh * j / 2); g.lineTo(wx + ww / 2, wy + wh * j / 2); g.stroke(); }
        g.fillStyle = VC.woodDark; g.fillRect(wx - ww / 2 - 0.16, wy - 0.24, ww + 0.32, 0.12); // lintel
      }
      // threshold step shadow under the door
      g.fillStyle = 'rgba(58,40,20,0.5)'; g.fillRect(-dw / 2 - 0.3, 0, dw + 0.6, 0.1);
    });
  };
  const gablePaint = (P) => {
    base(P, P2.shade(VC.wallEarth, -0.08), '#8a7654');
    P.draw((g) => {
      g.strokeStyle = 'rgba(70,52,30,0.5)'; g.lineWidth = 0.05;
      for (let x = -d / 2 + 0.7; x < d / 2; x += 0.7) { g.beginPath(); g.moveTo(x, 0.15); g.lineTo(x, wallH + roofH * 0.55); g.stroke(); }
      g.fillStyle = P2.shade(VC.wallEarth, -0.3); g.fillRect(-d / 2, 0, d, wallH * 0.16);
    });
    P.marks('dot', { color: '#7a6440', alpha: 0.3, size: 0.05, density: 0.4 });
  };
  const roofPaint = (P) => {
    if (thatch) {
      base(P, VC.thatch, VC.thatchDark);
      P.marks('tick', { color: P2.shade(VC.thatch, -0.38), alpha: 0.5, size: 0.09, angle: 0.12 });
      P.draw((g) => {
        g.strokeStyle = 'rgba(84,66,32,0.65)'; g.lineWidth = 0.09;
        for (let y = 0.5; y < roofH + d / 2; y += 0.55) { g.beginPath(); g.moveTo(-w / 2 - 0.3, y); g.lineTo(w / 2 + 0.3, y + Math.sin(y * 3) * 0.04); g.stroke(); }
      });
    } else {
      base(P, VC.tile, VC.tileDark);
      P.marks('scallop', { color: P2.shade(VC.tile, 0.28), alpha: 0.55, size: 0.11 });
      P.draw((g) => {
        g.strokeStyle = 'rgba(46,32,22,0.6)'; g.lineWidth = 0.07;
        for (let x = -w / 2 + 0.4; x < w / 2; x += 0.8) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 0.15, roofH + d / 2); g.stroke(); }
      });
    }
  };
  const grp = boxFold({
    w, d, wallH, roofH, overhang: 0.55, paper: H.paper, seed, thickness: 0.06, edgeWidth: 0.04,
    paints: { front: frontPaint, gable: gablePaint, roof: roofPaint },
    print: H.cardOpts(x, z),
  });
  return grp;
}

// ---- the Great Banyan of Làng Đa: crossed gnarled trunk, arching roots, scalloped canopy, aerial roots ----
export function makeBanyan(H, seed = 7) {
  const g = new H.THREE.Group();
  const swayPivs = [];
  // banyan prints skip innerShade (measured ~2 s/card on the tall trunk canvas at build)
  const baseB = (P, c0, c1 = null) => { P.gradient(c0, c1 || P2.shade(c0, -0.18), 0.35); P.felt(0.7); };
  const barkPaint = (P) => {
    baseB(P, VC.bark, VC.barkDark);
    P.draw((ctx) => {
      ctx.strokeStyle = 'rgba(46,30,16,0.75)'; ctx.lineWidth = 0.13;
      for (let i = 0; i < 7; i++) {
        const x = -2.2 + i * 0.72;
        ctx.beginPath(); ctx.moveTo(x, 0.2);
        ctx.bezierCurveTo(x + 0.5, 2.4, x - 0.5, 5.2, x + 0.3, 8.6); ctx.stroke();
      }
      ctx.fillStyle = 'rgba(76,96,52,0.75)';
      for (const [mx, my, mr] of [[-1.6, 1.2, 0.7], [1.8, 2.6, 0.55], [-0.4, 0.7, 0.5], [0.9, 4.4, 0.4]]) { ctx.beginPath(); ctx.ellipse(mx, my, mr, mr * 0.7, 0.4, 0, 7); ctx.fill(); }
      ctx.strokeStyle = 'rgba(200,170,120,0.5)'; ctx.lineWidth = 0.08;
      for (let i = 0; i < 5; i++) { const x = -1.8 + i * 0.95; ctx.beginPath(); ctx.moveTo(x, 0.4); ctx.lineTo(x + 0.35, 8.4); ctx.stroke(); }
    });
    P.marks('dot', { color: '#3a2814', alpha: 0.4, size: 0.06, density: 0.5 });
  };
  const trunkPts = [[-2.9, 0], [-1.9, 0.9], [-1.55, 3.4], [-1.35, 6.2], [-1.7, 8.4], [-0.7, 9.3], [0.8, 9.4], [1.75, 8.5], [1.4, 6.2], [1.6, 3.4], [2.0, 0.9], [2.9, 0]];
  cardMesh(H, [trunkPts, barkPaint], seed + 1, { parent: g, back: 'kraft', name: 'banyan trunk', ppu: 44 });
  cardMesh(H, [trunkPts, barkPaint], seed + 2, { ry: Math.PI / 2, parent: g, back: 'kraft', name: 'banyan trunk cross', ppu: 44 });
  // limbs from the trunk top out to the canopy (connect crown to trunk, visible structure at the start frame)
  const branchPts = (L) => [[-0.42, 0], [0.42, 0], [0.2, L * 0.6], [0.1, L], [-0.12, L], [-0.22, L * 0.6]];
  for (let i = 0; i < 6; i++) {
    const a = i / 6 * Math.PI * 2 + 0.7;
    const piv = new H.THREE.Group(); piv.position.set(0, 8.3, 0); piv.rotation.y = a; piv.rotation.z = -0.82 - (i % 3) * 0.14; g.add(piv);
    swayPivs.push({ piv, ph: i * 1.7, baseRz: piv.rotation.z });
    cardMesh(H, [branchPts(4.6 + (i % 2) * 1.2), barkPaint], seed + 5 + i, { parent: piv, back: 'kraft', name: 'banyan limb', ppu: 44 });
  }
  // arching surface roots radiating from the base
  const rootPaint = (P) => { baseB(P, '#7a5c3e', VC.barkDark); P.marks('hatch', { color: 'rgba(46,30,16,0.5)', alpha: 0.4, size: 0.07, angle: 0.4 }); };
  const rootPts = (L) => [[-0.5, 0], [L * 0.55, 0.28], [L, 0.12], [L * 0.8, 0.55], [L * 0.3, 1.15], [-0.35, 1.7]];
  for (let i = 0; i < 8; i++) {
    const a = i / 8 * Math.PI * 2 + 0.35, L = 4.6 + (i % 3) * 1.1;
    const piv = new H.THREE.Group(); piv.rotation.y = -a; piv.position.set(Math.sin(a) * 1.2, 0, Math.cos(a) * 1.2); g.add(piv);
    cardMesh(H, [rootPts(L), rootPaint], seed + 10 + i, { parent: piv, back: 'kraft', name: 'banyan root', ppu: 48 });
    cardMesh(H, [rootPts(L), rootPaint], seed + 30 + i, { ry: Math.PI / 2, parent: piv, back: 'kraft', name: 'banyan root cross', ppu: 48 });
  }
  // canopy: scalloped leaf-cluster cards in a star of pivots at the crown
  const leafPaint = (col) => (P) => {
    baseB(P, col, P2.shade(col, -0.24));
    // flat printed lighter lobes (P.layer appliqué on these big canvases cost ~1.4 s per card at build)
    P.draw((ctx) => {
      ctx.fillStyle = P2.shade(col, 0.2);
      for (const [lx, ly, lr] of [[-1.4, 0.6, 1.5], [1.2, 0.9, 1.7], [0, -0.7, 1.4], [0.4, 1.6, 1.2]]) { ctx.beginPath(); ctx.ellipse(lx, ly, lr, lr * 0.68, 0.3, 0, 7); ctx.fill(); }
      ctx.fillStyle = P2.shade(col, -0.18);
      for (const [lx, ly, lr] of [[-2.2, -0.8, 1.2], [2.4, -0.4, 1.1], [-0.6, 2.0, 1.0]]) { ctx.beginPath(); ctx.ellipse(lx, ly, lr, lr * 0.62, -0.4, 0, 7); ctx.fill(); }
    });
    P.marks('leaf', { color: P2.shade(col, 0.38), alpha: 0.55, size: 0.16, density: 0.7 });
    P.marks('tick', { color: P2.shade(col, -0.3), alpha: 0.4, size: 0.1, angle: 0.8 });
  };
  const crownY = 10.4;
  const clusterCols = [VC.leafA, VC.leafB, VC.leafC, VC.leafA, VC.leafB];
  for (let i = 0; i < 9; i++) {
    const a = i / 9 * Math.PI * 2 + 0.2;
    const piv = new H.THREE.Group();
    piv.position.set(Math.sin(a) * 2.6, crownY + (i % 3) * 1.15, Math.cos(a) * 2.6);
    piv.rotation.y = a + 0.5; piv.rotation.z = (i % 2 ? 1 : -1) * 0.16;
    g.add(piv); swayPivs.push({ piv, ph: i * 1.3, baseRz: piv.rotation.z });
    const r = 3.4 + (i % 3) * 0.7;
    cardMesh(H, [blobPts(0, 0, r, 6, i * 1.7), leafPaint(clusterCols[i % 5])], seed + 50 + i, { parent: piv, name: 'banyan canopy', ppu: 44 });
    cardMesh(H, [blobPts(0, 0.4, r * 0.82, 7, i * 2.3), leafPaint(clusterCols[(i + 2) % 5])], seed + 70 + i, { z: -0.5, ry: Math.PI / 2, parent: piv, name: 'banyan canopy side', ppu: 44 });
  }
  // top crown card, cropped by frame at close range
  const topPiv = new H.THREE.Group(); topPiv.position.set(0, crownY + 3.4, 0); g.add(topPiv);
  swayPivs.push({ piv: topPiv, ph: 4.2, baseRz: 0 });
  cardMesh(H, [blobPts(0, 0, 5.2, 7, 0.7), leafPaint(VC.leafC)], seed + 90, { parent: topPiv, name: 'banyan crown top', ppu: 44 });
  // aerial roots hanging from the crown toward the ground
  const aerialPaint = (P) => { baseB(P, '#8a6c48', '#66502f'); P.draw((c) => { c.strokeStyle = 'rgba(46,30,16,0.5)'; c.lineWidth = 0.05; c.beginPath(); c.moveTo(0, 0.4); c.lineTo(0.05, 3.6); c.stroke(); }); };
  for (let i = 0; i < 8; i++) {
    const a = i / 8 * Math.PI * 2 + 0.55, rr = 3.6 + (i % 3) * 1.3, L = 2.3 + (i % 3) * 0.7;
    if (Math.cos(a) > 0.35) continue; // no hanging straps on the camera side of the start frame
    const piv = new H.THREE.Group();
    piv.position.set(Math.sin(a) * rr, crownY - 0.6, Math.cos(a) * rr);
    piv.rotation.y = a; piv.rotation.z = (i % 2 ? 0.13 : -0.13);
    g.add(piv); swayPivs.push({ piv, ph: i * 2.0, baseRz: piv.rotation.z });
    cardMesh(H, [trap(0.3, 0.09, -L, 0), aerialPaint], seed + 110 + i, { parent: piv, name: 'aerial root' });
  }
  g.userData.swayPivs = swayPivs;
  return g;
}

// ---- bamboo clump: banded stalks + leaf tufts ----
export function makeBamboo(H, seed = 3) {
  const g = new H.THREE.Group();
  const stalkPaint = (P) => {
    P.gradient(VC.bamboo, '#4c6636', 0.7); P.felt(0.7);
    P.draw((c) => { c.fillStyle = '#c9bd8a'; for (let y = 0.7; y < 5.4; y += 1.05) c.fillRect(-0.15, y, 0.3, 0.09); });
  };
  const leafPaint = (P) => { P.gradient('#5d7d42', '#3c552c', 0.4); P.felt(0.7); P.marks('tick', { color: P2.shade('#5d7d42', 0.35), alpha: 0.5, size: 0.08, angle: 0.7 }); };
  const tuft = [[-1.15, 0], [-0.4, 0.42], [-0.68, 0.72], [0, 1.0], [0.68, 0.72], [0.4, 0.42], [1.15, 0]];
  [[-0.55, 5.2, 0.12, 0], [0.1, 6.1, -0.05, 0.5], [0.65, 4.6, -0.16, 1.0], [-0.15, 5.6, 0.05, 1.35]].forEach(([ox, hh, lean, ry], i) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 0, i * 0.16 - 0.24); piv.rotation.set(0, ry, lean); g.add(piv);
    cardMesh(H, [trap(0.42, 0.24, 0, hh), stalkPaint], seed + i * 3, { parent: piv, back: 'kraft' });
    cardMesh(H, [tuft, leafPaint], seed + 20 + i, { y: hh - 0.3, parent: piv });
    cardMesh(H, [tuft, leafPaint], seed + 30 + i, { y: hh * 0.66, z: 0.1, ry: 0.7, parent: piv });
  });
  return g;
}

// ---- areca palm: ringed leaning trunk cross + drooping fronds ----
export function makePalm(H, seed = 5) {
  const g = new H.THREE.Group();
  const trunkPaint = (P) => {
    P.gradient('#8a7350', '#66522f', 0.7); P.felt(0.8);
    P.draw((c) => { c.fillStyle = '#4c3a20'; for (let y = 0.4; y < 3.6; y += 0.55) c.fillRect(-0.3, y, 0.6, 0.1); });
  };
  const frondPaint = (P) => {
    P.gradient(VC.leafA, VC.leafDark, 0.4); P.felt(0.7);
    P.draw((c) => { c.strokeStyle = '#33491f'; c.lineWidth = 0.07; c.beginPath(); c.moveTo(0, 0.1); c.lineTo(0, 2.6); c.stroke(); });
    P.marks('tick', { color: P2.shade(VC.leafA, 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  const trunk = new H.THREE.Group(); trunk.rotation.z = 0.09; g.add(trunk);
  cardMesh(H, [trap(0.6, 0.32, 0, 3.7), trunkPaint], seed + 1, { parent: trunk, back: 'kraft' });
  cardMesh(H, [trap(0.6, 0.32, 0, 3.7), trunkPaint], seed + 2, { ry: Math.PI / 2, parent: trunk, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.set(-0.3, 3.65, 0); trunk.add(crown);
  const frond = [[0, 0], [0.24, 0.7], [0.15, 1.9], [0, 2.7], [-0.15, 1.9], [-0.24, 0.7]];
  for (let i = 0; i < 7; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 7 * Math.PI * 2 + 0.3; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.85 - (i % 3) * 0.22; piv.add(tilt);
    cardMesh(H, [frond, frondPaint], seed + 10 + i, { parent: tilt });
  }
  for (const [nx, nz] of [[0.22, 0.1], [-0.18, 0.16], [0.02, -0.22]])
    cardMesh(H, [ell(0, 0.17, 0.17, 0.17, 12), (P) => { P.gradient('#7a8a4a', '#556336', 0.4); }], seed + 30, { x: nx, y: -0.18, z: nz, parent: crown });
  return g;
}

// ---- village well: stone ring prism + timber frame, rope bucket ----
export function makeWell(H, seed = 9) {
  const g = new H.THREE.Group();
  const stonePaint = (P) => {
    base(P, '#8d8578', '#665e52');
    P.marks('brick', { color: 'rgba(70,64,54,0.55)', alpha: 0.5, size: 0.11 });
    P.draw((c) => { c.fillStyle = '#3a382e'; c.fillRect(-1.05, 0.82, 2.1, 0.18); });
  };
  const ring = prismFold(P2.shape.ngon(10, 1.05), {
    h: 0.95, roof: 'none', center: true, paper: H.paper, seed,
    thickness: 0.06, edgeWidth: 0.04, paints: { wall: stonePaint }, print: H.cardOpts(0, 0),
  });
  g.add(ring);
  const postPaint = (P) => { base(P, VC.wood, VC.woodDark); P.draw((c) => { c.fillStyle = 'rgba(46,30,16,0.6)'; c.fillRect(-0.09, 0, 0.18, 3.2); }); };
  for (const sx of [-1, 1]) cardMesh(H, [trap(0.3, 0.22, 0, 3.1), postPaint], seed + 3, { x: sx * 1.15, parent: g, back: 'kraft' });
  cardMesh(H, [rectPts(2.9, 0.2, 2.85), postPaint], seed + 4, { parent: g, back: 'kraft' });
  const bucketPiv = new H.THREE.Group(); bucketPiv.position.set(0, 2.95, 0); g.add(bucketPiv);
  const ropePaint = (P) => { P.fill('#a89468'); };
  cardMesh(H, [rectPts(0.09, 1.25, -1.25), ropePaint], seed + 5, { parent: bucketPiv });
  const bucketPaint = (P) => {
    base(P, VC.wood, VC.woodDark);
    P.draw((c) => { c.fillStyle = '#2e4a52'; c.fillRect(-0.34, 1.18, 0.68, 0.1); c.fillStyle = '#3a2814'; c.fillRect(-0.38, 0.92, 0.76, 0.1); c.fillRect(-0.38, 0.25, 0.76, 0.1); });
  };
  cardMesh(H, [trap(0.68, 0.8, -1.9, -0.85), bucketPaint], seed + 6, { z: 0.06, parent: bucketPiv });
  g.userData.bucketPiv = bucketPiv;
  return g;
}

// ---- bamboo fence run ----
export function makeFence(H, seed = 4, len = 5) {
  const g = new H.THREE.Group();
  const slatPaint = (P) => {
    P.gradient('#8a7648', '#5f4c2c', 0.5); P.felt(0.7);
    P.draw((c) => { c.fillStyle = '#c9bd8a'; for (let y = 0.25; y < 1.35; y += 0.55) c.fillRect(-0.09, y, 0.18, 0.06); });
  };
  const n = Math.max(4, Math.round(len / 0.42));
  for (let i = 0; i < n; i++) {
    const x = -len / 2 + len * (i + 0.5) / n;
    cardMesh(H, [trap(0.2, 0.16, 0, 1.32 + (i % 3) * 0.07), slatPaint], seed + i, { x, z: (i % 2) * 0.05, parent: g, back: 'kraft' });
  }
  for (const ry of [0.45, 1.05]) cardMesh(H, [rectPts(len, 0.11, ry), (P) => { P.gradient(VC.wood, VC.woodDark, 0.5); }], seed + 40, { z: 0.1, parent: g, back: 'kraft' });
  return g;
}

// ---- haystack: crossed scalloped cones with straw streaks ----
export function makeHaystack(H, seed = 6) {
  const g = new H.THREE.Group();
  const pts = [[-1.15, 0], [-0.85, 1.3], [-0.45, 2.3], [0, 2.75], [0.45, 2.3], [0.85, 1.3], [1.15, 0]];
  const paint = (P) => {
    base(P, '#b3a06a', '#8a7648');
    P.marks('tick', { color: P2.shade('#b3a06a', -0.35), alpha: 0.55, size: 0.1, angle: 0.2 });
    P.draw((c) => { c.strokeStyle = 'rgba(90,70,34,0.6)'; c.lineWidth = 0.07; for (let y = 0.5; y < 2.4; y += 0.6) { c.beginPath(); c.moveTo(-1.1, y); c.lineTo(1.1, y); c.stroke(); } });
  };
  cardMesh(H, [pts, paint], seed + 1, { parent: g });
  cardMesh(H, [pts, paint], seed + 2, { ry: Math.PI / 2, parent: g });
  return g;
}

// ---- layered shrub ----
export function makeShrub(H, seed = 8, r = 1.1) {
  const g = new H.THREE.Group();
  const paint = (col) => (P) => {
    base(P, col, P2.shade(col, -0.25));
    P.marks('leaf', { color: P2.shade(col, 0.35), alpha: 0.55, size: 0.13, density: 0.8 });
    P.marks('dot', { color: P2.gold || VC.gold, alpha: 0.35, size: 0.035, density: 0.2 });
  };
  cardMesh(H, [blobPts(0, r * 0.62, r, 6, seed), paint(VC.leafB)], seed + 1, { parent: g });
  cardMesh(H, [blobPts(-r * 0.3, r * 0.5, r * 0.72, 7, seed * 2), paint(VC.leafA)], seed + 2, { x: -r * 0.45, z: 0.22, ry: 0.5, parent: g });
  cardMesh(H, [blobPts(r * 0.3, r * 0.55, r * 0.66, 5, seed * 3), paint(VC.leafC)], seed + 3, { x: r * 0.5, z: 0.26, ry: -0.4, parent: g });
  return g;
}

// ---- woven basket ----
export function basketPiece(w = 1.15, h = 0.95) {
  const pts = trap(w, w * 0.78, 0, h);
  const paint = (P) => {
    base(P, '#a8875a', '#7d6238');
    P.draw((c) => {
      c.strokeStyle = 'rgba(70,50,24,0.65)'; c.lineWidth = 0.055;
      for (let y = 0.16; y < h; y += 0.2) { c.beginPath(); c.moveTo(-w / 2, y); c.lineTo(w / 2, y); c.stroke(); }
      for (let x = -w / 2 + 0.14; x < w / 2; x += 0.2) { c.beginPath(); c.moveTo(x, 0.04); c.lineTo(x + 0.1, h); c.stroke(); }
      c.fillStyle = '#5d4426'; c.fillRect(-w * 0.42, h * 0.9, w * 0.84, h * 0.12);
      c.fillStyle = '#4c6636'; c.beginPath(); c.ellipse(-w * 0.12, h * 1.02, 0.3, 0.14, 0.3, 0, 7); c.fill();
      c.fillStyle = '#c9bd8a'; c.beginPath(); c.ellipse(w * 0.16, h * 1.04, 0.26, 0.12, -0.2, 0, 7); c.fill();
    });
  };
  return [pts, paint];
}

// ---- woodpile: stacked log ends ----
export function woodpilePiece(w = 2.2, h = 1.15) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w * 0.46, h], [-w * 0.46, h]];
  const paint = (P) => {
    base(P, '#6d4c2c', '#4c3418');
    P.draw((c) => {
      for (let row = 0; row < 3; row++) for (let i = 0; i < 5; i++) {
        const x = -w * 0.38 + i * w * 0.19 + (row % 2) * w * 0.09, y = 0.18 + row * h * 0.32, r = 0.15;
        c.fillStyle = '#c9a878'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
        c.strokeStyle = '#7a5a34'; c.lineWidth = 0.04; c.beginPath(); c.arc(x, y, r * 0.62, 0, 7); c.stroke();
        c.fillStyle = '#8a6a42'; c.beginPath(); c.arc(x, y, r * 0.3, 0, 7); c.fill();
      }
    });
  };
  return [pts, paint];
}

// ---- turtle shell map (mai rùa): scute dome, three gold coins, banyan glyph ----
export function shellPiece(r = 0.95) {
  const pts = [];
  for (let i = 0; i <= 18; i++) { const a = Math.PI - i / 18 * Math.PI; pts.push([Math.cos(a) * r, Math.sin(a) * r * 0.8]); }
  const paint = (P) => {
    base(P, '#8a7d68', '#665a48');
    P.draw((c) => {
      c.strokeStyle = 'rgba(52,42,28,0.8)'; c.lineWidth = 0.06;
      for (const rr of [0.32, 0.56, 0.8]) { c.beginPath(); c.ellipse(0, 0, r * rr, r * rr * 0.8, 0, Math.PI, 0); c.stroke(); }
      for (const a of [0.5, 1.1, 1.57, 2.05, 2.65]) { c.beginPath(); c.moveTo(Math.cos(a) * r * 0.3, Math.sin(a) * r * 0.24); c.lineTo(Math.cos(a) * r * 0.92, Math.sin(a) * r * 0.74); c.stroke(); }
      c.fillStyle = '#e8c476';
      for (const [cx, cy] of [[0.42, 0.52], [0.62, 0.42], [0.52, 0.28]]) { c.beginPath(); c.arc(cx * r, cy * r, 0.09 * r + 0.03, 0, 7); c.fill(); c.fillStyle = '#8a6a28'; c.beginPath(); c.arc(cx * r, cy * r, 0.045, 0, 7); c.fill(); c.fillStyle = '#e8c476'; }
      // little banyan glyph at left
      c.strokeStyle = '#3c3222'; c.lineWidth = 0.055;
      c.beginPath(); c.moveTo(-0.45 * r, 0.08); c.lineTo(-0.42 * r, 0.42 * r); c.stroke();
      c.fillStyle = '#3c5a2c'; c.beginPath(); c.ellipse(-0.42 * r, 0.52 * r, 0.2 * r, 0.13 * r, 0, 0, 7); c.fill();
    });
    P.marks('dot', { color: '#54462e', alpha: 0.4, size: 0.04, density: 0.4 });
  };
  return [pts, paint];
}

// ---- small stone offering slab at the banyan roots ----
export function offeringSlabPiece(w = 1.7, h = 0.95) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w * 0.42, h], [-w * 0.42, h]];
  const paint = (P) => {
    base(P, VC.stone, VC.stoneDark);
    P.marks('brick', { color: P2.shade(VC.stone, -0.4), alpha: 0.45, size: 0.09 });
    P.draw((c) => {
      c.fillStyle = P2.shade(VC.stone, 0.22); c.fillRect(-w / 2, h * 0.82, w, h * 0.18);
      c.fillStyle = '#e8dcc2'; c.beginPath(); c.ellipse(-w * 0.18, h * 0.95, 0.22, 0.1, 0, 0, 7); c.fill();
      c.fillStyle = VC.gold; c.beginPath(); c.ellipse(w * 0.2, h * 0.95, 0.18, 0.09, 0, 0, 7); c.fill();
    });
  };
  return [pts, paint];
}
