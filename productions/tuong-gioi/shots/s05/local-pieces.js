// Shot 05 local pieces (candidates for shared/pieces.js later): Thanh Giang turtle clan.
// Elder turtles = T-cross paper models (front + profile cards per part, pivots for head/neck/flippers).
// Linh is NOT built here any more: scene.js imports the canonical makeModernFigure from ../s04/local-pieces.js.
// Plus the glowing shell-map, lotus, clam, bamboo and areca builders for the water hall.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { C, ell, trap, rectPts, sunStar, bird } from '../../shared/pieces.js';

export const LC = {
  jade: '#2e6b63', jadeDeep: '#1f4d4a', jadePale: '#7fae8f',
  stoneJade: '#7d9b8a', stoneJadeDark: '#55705f', stoneJadePale: '#a8c2ae',
  shellA: '#7d7050', shellB: '#554e38', shellRim: '#c9bd8a', moss: '#7d9b52', mossDark: '#4c6636',
  belly: '#d9cba4', skinOld: '#a8b08a', neckSkin: '#93a07a',
  water: '#3d8a7d', foam: '#e8f2e2', sand: '#c2b280',
  goldGlow: '#ffd98a',
};

function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0, parent, back = 'mirror', name = '' } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: 84, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.name = name; if (parent) parent.add(m); return m;
}
export { cardMesh };

// ---------------------------------------------------------------- elder turtle
function domePts(w, baseY, topY, n = 16) {
  // simple (non-self-intersecting) outline: left base -> over the crown -> right base -> close along the foot
  const pts = [];
  for (let i = 0; i <= n; i++) {
    const a = Math.PI * (1 - i / n);
    pts.push([Math.cos(a) * w / 2, baseY + Math.pow(Math.sin(a), 0.72) * (topY - baseY) * (1 + 0.02 * Math.sin(a * 9))]);
  }
  return pts;
}
function shellPaint(w, topY, baseY) {
  return (P) => {
    P.gradient(LC.shellA, LC.shellB, 0.35); P.felt(0.8);
    // concentric scute rings (bold, countable) stepping in value
    P.draw((g) => {
      for (let k = 0; k < 4; k++) {
        const s = 1 - k * 0.19;
        g.strokeStyle = k % 2 ? P2.rgba('#33402a', 0.75) : P2.rgba('#8a9a68', 0.7);
        g.lineWidth = 0.16;
        g.beginPath(); g.ellipse(0, baseY + (topY - baseY) * 0.42 * s, w * 0.42 * s, (topY - baseY) * 0.44 * s, 0, 0, 7); g.stroke();
      }
      // centre plate + radial seams
      g.fillStyle = P2.rgba('#33402a', 0.35);
      g.beginPath(); g.moveTo(0, topY * 0.94); g.lineTo(w * 0.11, baseY + (topY - baseY) * 0.58); g.lineTo(0, baseY + (topY - baseY) * 0.42); g.lineTo(-w * 0.11, baseY + (topY - baseY) * 0.58); g.closePath(); g.fill();
      g.strokeStyle = P2.rgba('#2e3a26', 0.65); g.lineWidth = 0.07;
      for (const a of [0.5, 1.1, 2.0, 2.6]) {
        g.beginPath(); g.moveTo(Math.cos(a) * w * 0.36, baseY + (topY - baseY) * 0.42 + Math.sin(a) * (topY - baseY) * 0.36);
        g.lineTo(Math.cos(a) * w * 0.2, baseY + (topY - baseY) * 0.42 + Math.sin(a) * (topY - baseY) * 0.2); g.stroke();
      }
      // spiral scute curls + moss specks + gold rim studs
      g.fillStyle = '#3c4c30';
      for (const [sx, sy] of [[-0.3, 0.3], [0.32, 0.18], [0.05, 0.55], [-0.18, 0.62]]) {
        g.beginPath(); g.arc(sx * w, baseY + sy * (topY - baseY), 0.16, 0, 7); g.fill();
      }
      g.fillStyle = LC.goldGlow;
      for (let x = -w * 0.42; x <= w * 0.42; x += w * 0.12) { g.beginPath(); g.arc(x, baseY + 0.24, 0.1, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: LC.moss, alpha: 0.5, size: 0.08, density: 0.5, region: { x0: -w * 0.45, y0: topY * 0.55, x1: w * 0.45, y1: topY } });
    // pale belly rim band along the foot (drawn on the shell itself, never a separate plank)
    P.draw((g) => { g.fillStyle = LC.belly; g.fillRect(-w / 2 + 0.15, baseY + 0.02, w - 0.3, 0.34); g.fillStyle = P2.shade(LC.belly, -0.25); g.fillRect(-w / 2 + 0.15, baseY + 0.3, w - 0.3, 0.07); });
  };
}
function turtleHeadFront(skin) {
  return (P) => {
    P.gradient(skin, P2.shade(skin, -0.14), 0.3); P.felt(0.6);
    P.draw((g) => {
      // long droopy white eyebrows (old!)
      g.strokeStyle = '#e6e2d2'; g.lineWidth = 0.13; g.lineCap = 'round';
      g.beginPath(); g.moveTo(-0.62, 0.42); g.quadraticCurveTo(-0.34, 0.55, -0.12, 0.34); g.stroke();
      g.beginPath(); g.moveTo(0.62, 0.42); g.quadraticCurveTo(0.34, 0.55, 0.12, 0.34); g.stroke();
      // heavy-lidded kind eyes
      g.fillStyle = C.ink;
      g.beginPath(); g.ellipse(-0.34, 0.18, 0.11, 0.075, 0, 0, 7); g.fill();
      g.beginPath(); g.ellipse(0.34, 0.18, 0.11, 0.075, 0, 0, 7); g.fill();
      g.fillStyle = '#f4ead2';
      g.beginPath(); g.arc(-0.31, 0.21, 0.035, 0, 7); g.fill(); g.beginPath(); g.arc(0.37, 0.21, 0.035, 0, 7); g.fill();
      g.strokeStyle = P2.shade(skin, -0.45); g.lineWidth = 0.07;
      g.beginPath(); g.ellipse(-0.34, 0.27, 0.16, 0.07, 0, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
      g.beginPath(); g.ellipse(0.34, 0.27, 0.16, 0.07, 0, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
      // nostrils + gentle mouth + chin beard strands
      g.fillStyle = P2.shade(skin, -0.5);
      g.beginPath(); g.ellipse(-0.13, -0.22, 0.055, 0.04, 0, 0, 7); g.fill();
      g.beginPath(); g.ellipse(0.13, -0.22, 0.055, 0.04, 0, 0, 7); g.fill();
      g.strokeStyle = P2.shade(skin, -0.55); g.lineWidth = 0.08;
      g.beginPath(); g.arc(0, -0.28, 0.26, Math.PI * 1.2, Math.PI * 1.8); g.stroke();
      g.strokeStyle = 'rgba(230,226,210,0.9)'; g.lineWidth = 0.06;
      for (const bx of [-0.36, -0.2, 0.2, 0.36]) { g.beginPath(); g.moveTo(bx, -0.6); g.lineTo(bx + (bx > 0 ? 0.05 : -0.05), -0.8); g.stroke(); }
      // cheek/wrinkle arcs
      g.strokeStyle = P2.rgba(P2.shade(skin, -0.4), 0.7); g.lineWidth = 0.06;
      g.beginPath(); g.arc(-0.55, -0.1, 0.18, Math.PI * 0.9, Math.PI * 1.5); g.stroke();
      g.beginPath(); g.arc(0.55, -0.1, 0.18, Math.PI * 1.5, Math.PI * 2.1); g.stroke();
    });
  };
}
function turtleHeadSide(skin) {
  return (P) => {
    P.gradient(P2.shade(skin, -0.05), P2.shade(skin, -0.18), 0.3); P.felt(0.6);
    P.draw((g) => {
      g.strokeStyle = '#e6e2d2'; g.lineWidth = 0.11; g.lineCap = 'round';
      g.beginPath(); g.moveTo(-0.3, 0.4); g.quadraticCurveTo(0.05, 0.52, 0.3, 0.36); g.stroke(); // brow
      g.fillStyle = C.ink; g.beginPath(); g.ellipse(0.12, 0.16, 0.08, 0.1, 0, 0, 7); g.fill(); // one eye
      g.fillStyle = P2.shade(skin, -0.5); g.beginPath(); g.ellipse(0.3, -0.2, 0.05, 0.07, 0.3, 0, 7); g.fill(); // nostril at snout
      g.strokeStyle = P2.shade(skin, -0.55); g.lineWidth = 0.07;
      g.beginPath(); g.moveTo(-0.25, -0.42); g.quadraticCurveTo(0.1, -0.3, 0.32, -0.34); g.stroke(); // mouth line
      g.strokeStyle = 'rgba(230,226,210,0.85)'; g.lineWidth = 0.08;
      g.beginPath(); g.moveTo(0.22, -0.62); g.lineTo(0.3, -0.92); g.stroke(); // beard strand
    });
  };
}
export function makeElderTurtle(H, { seed = 1, scaleF = 1, variant = 0 } = {}) {
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const s = seed * 41 + 7;
  const W = 9, topY = 5.0, baseY = 0.9;
  // shell front + profile behind it
  cardMesh(H, [domePts(W, baseY, topY), shellPaint(W, topY, baseY)], s + 1, { z: -0.35, parent: body, name: 'turtle shell' });
  cardMesh(H, [domePts(W * 0.94, baseY, topY * 0.94), shellPaint(W * 0.94, topY * 0.94, baseY)], s + 2, { z: -1.3, parent: body, name: 'turtle shell back layer' });
  // moss tufts on the crown
  const tuft = [[-0.55, 0], [-0.38, 0.26], [-0.18, 0.04], [0.02, 0.3], [0.22, 0.05], [0.4, 0.24], [0.55, 0]];
  const tuftPaint = (P) => { P.gradient(LC.moss, LC.mossDark, 0.4); P.felt(0.7); };
  for (const [tx, ty, sc] of [[-1.4, 4.42, 0.85], [0.9, 4.62, 1.0], [2.6, 4.02, 0.7]]) {
    const t = cardMesh(H, [tuft, tuftPaint], s + 3, { x: tx, y: ty, scale: 1, parent: body, name: 'shell moss' });
    t.scale.setScalar(sc);
  }
  // tail
  cardMesh(H, [[[0, 1.5], [0.5, 0.5], [-0.5, 0.5]], (P) => { P.gradient(LC.neckSkin, P2.shade(LC.neckSkin, -0.2), 0.3); }], s + 4, { y: 0.25, z: -1.5, parent: body, name: 'turtle tail' });
  // flippers/feet: front pair angled out toward camera, hind pair at sides
  const footPaint = (P) => {
    P.gradient(LC.neckSkin, P2.shade(LC.neckSkin, -0.22), 0.35); P.felt(0.7);
    P.draw((ctx) => {
      ctx.fillStyle = LC.belly;
      for (const nx of [-0.42, -0.14, 0.14, 0.42]) { ctx.beginPath(); ctx.ellipse(nx, 0.18, 0.09, 0.14, 0, 0, 7); ctx.fill(); } // toenails
      ctx.strokeStyle = P2.shade(LC.neckSkin, -0.45); ctx.lineWidth = 0.06;
      for (const tx of [-0.42, -0.14, 0.14, 0.42]) { ctx.beginPath(); ctx.moveTo(tx * 0.45, 0.62); ctx.lineTo(tx, 0.14); ctx.stroke(); }
    });
  };
  const footPts = [[-0.74, 0], [0.74, 0], [0.54, 1.55], [-0.54, 1.55]];
  const feet = [];
  for (const [fx, fz, fry, frz] of [[-2.5, 0.2, 0.3, 0.18], [2.5, 0.2, -0.3, -0.18], [-3.9, -0.35, 1.25, 0.1], [3.9, -0.35, -1.25, -0.1]]) {
    const piv = new H.THREE.Group(); piv.position.set(fx, 0, fz); piv.rotation.set(0, fry, frz); body.add(piv);
    cardMesh(H, [footPts, footPaint], s + 5 + feet.length, { parent: piv, name: 'turtle foot' });
    feet.push(piv);
  }
  // neck + head on pivots (nod toward Linh)
  const neckG = new H.THREE.Group(); neckG.position.set(0, 1.55, 1.1); neckG.rotation.x = 0.5; body.add(neckG);
  const neckPaint = (P) => {
    P.gradient(LC.neckSkin, P2.shade(LC.neckSkin, -0.16), 0.3); P.felt(0.7);
    P.draw((ctx) => {
      ctx.strokeStyle = P2.shade(LC.neckSkin, -0.4); ctx.lineWidth = 0.07;
      for (let yy = 0.5; yy < 2.1; yy += 0.45) { ctx.beginPath(); ctx.moveTo(-0.62, yy); ctx.quadraticCurveTo(0, yy - 0.18, 0.62, yy); ctx.stroke(); } // neck folds
      ctx.fillStyle = P2.rgba('#f0ead6', 0.8);
      for (let yy = 0.55; yy < 2.0; yy += 0.45) { ctx.beginPath(); ctx.arc(0, yy - 0.09, 0.07, 0, 7); ctx.fill(); }
    });
  };
  cardMesh(H, [trap(1.75, 1.35, 0, 2.6), neckPaint], s + 20, { z: 0.12, parent: neckG, name: 'turtle neck' });
  const headG = new H.THREE.Group(); headG.position.set(0, 2.62, 0.15); headG.rotation.x = -0.65; headG.scale.setScalar(1.08); neckG.add(headG);
  cardMesh(H, [ell(0, 0, 0.95, 0.82, 26), turtleHeadFront(LC.skinOld)], s + 22, { z: 0.35, parent: headG, name: 'turtle elder head' });
  cardMesh(H, [ell(0, 0, 0.78, 0.68, 24), turtleHeadSide(LC.skinOld)], s + 23, { z: -0.3, ry: -Math.PI / 2, parent: headG, name: 'turtle elder head side' });
  cardMesh(H, [tuft, tuftPaint], s + 24, { y: 0.72, z: 0.1, parent: headG, name: 'head moss' });
  if (variant === 1) { // matriarch: a pearl held under the chin
    cardMesh(H, [ell(0, 0.34, 0.34, 0.34, 20), (P) => { P.gradient('#f2ede0', '#b9c4bb', 0.3); P.felt(0.3); P.glow((gg) => { gg.beginPath(); gg.arc(0, 0.34, 0.2, 0, 7); gg.fill(); }); }], s + 25, { y: -1.05, z: 0.25, parent: headG, name: 'chin pearl' });
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, neckG, headG, feet };
  return g;
}

// ---------------------------------------------------------------- glowing shell-map (mai rùa)
export function shellMapPiece(r = 1.35) {
  const pts = ell(0, 0, r, r * 0.82, 34);
  const paint = (P) => {
    P.gradient('#8a7f66', '#5d5340', 0.35); P.felt(0.7);
    P.draw((g) => {
      // thick ancient grain arcs
      for (let k = 0; k < 5; k++) {
        g.strokeStyle = P2.rgba(k % 2 ? '#3d3424' : '#a99a78', 0.65); g.lineWidth = 0.09;
        g.beginPath(); g.ellipse(0, 0, r * (0.85 - k * 0.13), r * 0.82 * (0.85 - k * 0.13), 0.08 * k, 0.4, 5.6); g.stroke();
      }
      // engraved glyph-like marks around the rim
      g.fillStyle = '#33291a';
      for (let i = 0; i < 14; i++) {
        const a = i / 14 * Math.PI * 2 + 0.2, x = Math.cos(a) * r * 0.78, y = Math.sin(a) * r * 0.64;
        g.save(); g.translate(x, y); g.rotate(a + 1.4); g.fillRect(-0.07, -0.02, 0.14, 0.045); g.fillRect(-0.02, -0.09, 0.045, 0.18); g.restore();
      }
      // glowing route: three gold coins -> winding path -> banyan at top right
      g.strokeStyle = LC.goldGlow; g.lineWidth = 0.11; g.lineCap = 'round';
      g.beginPath(); g.moveTo(-r * 0.55, -r * 0.3); g.quadraticCurveTo(-r * 0.2, r * 0.05, r * 0.12, -r * 0.15); g.quadraticCurveTo(r * 0.4, -r * 0.35, r * 0.5, r * 0.08); g.stroke();
      g.fillStyle = LC.goldGlow;
      for (const [cx, cy] of [[-r * 0.55, -r * 0.3], [-r * 0.45, -r * 0.38], [-r * 0.65, -r * 0.2]]) { g.beginPath(); g.arc(cx, cy, 0.13, 0, 7); g.fill(); } // three coins = Kim Tiền
      g.fillStyle = '#33291a';
      for (const [cx, cy] of [[-r * 0.55, -r * 0.3], [-r * 0.45, -r * 0.38], [-r * 0.65, -r * 0.2]]) { g.beginPath(); g.arc(cx, cy, 0.055, 0, 7); g.fill(); }
      // banyan pictogram (trunk, aerial roots, canopy) at route end
      g.strokeStyle = '#efe3c2'; g.lineWidth = 0.13;
      const bx = r * 0.5, by = r * 0.1;
      g.beginPath(); g.moveTo(bx, by - r * 0.22); g.lineTo(bx, by + r * 0.18); g.stroke();
      for (const dx of [-0.16, -0.08, 0.08, 0.16]) { g.beginPath(); g.moveTo(bx + dx * r, by - r * 0.2); g.quadraticCurveTo(bx + dx * r * 1.2, by, bx + dx * r * 1.5, by + r * 0.2); g.stroke(); }
      g.fillStyle = '#efe3c2';
      for (const [cx, cy, cr] of [[bx, by + r * 0.24, 0.11], [bx - r * 0.14, by + r * 0.19, 0.085], [bx + r * 0.14, by + r * 0.19, 0.085]]) { g.beginPath(); g.arc(cx, cy, cr * r, 0, 7); g.fill(); }
      // sun-star seal at centre-left of the map
      g.fillStyle = LC.goldGlow; sunStar(g, -r * 0.18, r * 0.32, r * 0.16, 12);
    });
    P.glow((g) => {
      g.strokeStyle = LC.goldGlow; g.lineWidth = 0.16;
      g.beginPath(); g.moveTo(-r * 0.55, -r * 0.3); g.quadraticCurveTo(-r * 0.2, r * 0.05, r * 0.12, -r * 0.15); g.quadraticCurveTo(r * 0.4, -r * 0.35, r * 0.5, r * 0.08); g.stroke();
      g.fillStyle = LC.goldGlow; sunStar(g, -r * 0.18, r * 0.32, r * 0.16, 12);
    });
  };
  return [pts, paint];
}

// ---------------------------------------------------------------- water-hall dressing pieces
export function lotusLeafPiece(r = 1) {
  const pts = ell(0, r * 0.55, r, r * 0.78, 22);
  const paint = (P) => {
    P.gradient('#4d7d4a', '#2e5230', 0.4); P.felt(0.7);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#9fc48a', 0.7); g.lineWidth = 0.06;
      for (let a = 0; a < Math.PI * 2; a += 0.55) { g.beginPath(); g.moveTo(0, r * 0.55); g.lineTo(Math.cos(a) * r * 0.92, r * 0.55 + Math.sin(a) * r * 0.7); g.stroke(); }
    });
    P.marks('dot', { color: '#6d9a58', alpha: 0.4, size: 0.06, density: 0.4 });
  };
  return [pts, paint];
}
export function lotusFlowerPiece(s = 1) {
  const pts = [[-0.9 * s, 0], [-0.95 * s, 0.7 * s], [-0.45 * s, 0.45 * s], [-0.4 * s, 1.15 * s], [0, 0.62 * s], [0.4 * s, 1.15 * s], [0.45 * s, 0.45 * s], [0.95 * s, 0.7 * s], [0.9 * s, 0]];
  const paint = (P) => {
    P.gradient('#e88aa8', '#c4527e', 0.35); P.felt(0.6);
    P.draw((g) => {
      g.fillStyle = '#f7cf5a';
      for (const dx of [-0.3, -0.1, 0.1, 0.3]) { g.beginPath(); g.ellipse(dx * s, 0.42 * s, 0.09 * s, 0.16 * s, 0, 0, 7); g.fill(); }
      g.strokeStyle = P2.rgba('#a83a5e', 0.6); g.lineWidth = 0.06;
      g.beginPath(); g.moveTo(-0.45 * s, 0.45 * s); g.lineTo(-0.4 * s, 1.1 * s); g.moveTo(0.45 * s, 0.45 * s); g.lineTo(0.4 * s, 1.1 * s); g.stroke();
    });
  };
  return [pts, paint];
}
export function clamPiece(w = 2.2) {
  const pts = [];
  for (let i = 0; i <= 14; i++) { const a = Math.PI * (1 - i / 14); pts.push([Math.cos(a) * w / 2, Math.sin(a) * w * 0.42]); }
  pts.push([w / 2, 0], [-w / 2, 0]);
  const paint = (P) => {
    P.gradient('#c9b8ce', '#8f7f9e', 0.35); P.felt(0.6);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#5d4a6e', 0.65); g.lineWidth = 0.08;
      for (let k = 1; k < 5; k++) { g.beginPath(); g.arc(0, 0, w * 0.5 * k / 5, Math.PI * 0.08, Math.PI * 0.92); g.stroke(); }
      g.fillStyle = '#f2ede0'; g.beginPath(); g.arc(0, w * 0.16, w * 0.17, 0, 7); g.fill(); // pearl
      g.fillStyle = P2.rgba('#ffffff', 0.8); g.beginPath(); g.arc(-w * 0.04, w * 0.21, w * 0.05, 0, 7); g.fill();
    });
    P.glow((g) => { g.beginPath(); g.arc(0, w * 0.16, w * 0.12, 0, 7); g.fill(); });
  };
  return [pts, paint];
}
export function reedTuftPiece(h = 3) {
  const pts = [[-0.55, 0], [-0.34, h * 0.55], [-0.5, h * 0.92], [-0.16, h], [0.02, h * 0.6], [0.2, h * 0.95], [0.34, h * 0.55], [0.55, h * 0.9], [0.5, 0]];
  const paint = (P) => {
    P.gradient('#5d8a52', '#38562e', 0.4); P.felt(0.7);
    P.draw((g) => {
      g.strokeStyle = '#223a1c'; g.lineWidth = 0.06;
      for (const dx of [-0.38, -0.14, 0.12, 0.36]) { g.beginPath(); g.moveTo(dx, 0.05); g.lineTo(dx * 1.15, h * 0.88); g.stroke(); }
      g.fillStyle = '#7a5c34'; g.fillRect(-0.08, h * 0.78, 0.16, h * 0.18); // cattail head on centre blade
    });
  };
  return [pts, paint];
}
export function fishPiece(len = 1.4) {
  const pts = [[-len * 0.5, 0], [-len * 0.15, len * 0.2], [len * 0.3, len * 0.16], [len * 0.5, 0], [len * 0.3, -len * 0.16], [-len * 0.15, -len * 0.2], [-len * 0.62, -len * 0.3], [-len * 0.66, 0], [-len * 0.62, len * 0.3]];
  const paint = (P) => {
    P.gradient('#d98a3a', '#b45a2e', 0.4); P.felt(0.5);
    P.draw((g) => {
      g.fillStyle = '#f2c98a';
      for (let x = -len * 0.3; x < len * 0.35; x += len * 0.16) { g.beginPath(); g.arc(x, 0, len * 0.07, 0, 7); g.fill(); } // koi spots
      g.fillStyle = C.ink; g.beginPath(); g.arc(len * 0.38, len * 0.04, len * 0.045, 0, 7); g.fill(); // eye
      g.strokeStyle = P2.rgba('#7a3a1c', 0.7); g.lineWidth = 0.05;
      g.beginPath(); g.moveTo(len * 0.1, -len * 0.12); g.lineTo(len * 0.2, 0); g.lineTo(len * 0.1, len * 0.12); g.stroke(); // gill
    });
  };
  return [pts, paint];
}
// bamboo clump + areca palm groups (scene wraps them on hinges)
export function makeBambooClump(H, seed = 1) {
  const g = new H.THREE.Group();
  const stalkPaint = (P) => { P.gradient('#6d8a4e', '#4c6636', 0.7); P.felt(0.7); P.draw((ctx) => { ctx.fillStyle = '#c9bd8a'; for (let yy = 0.7; yy < 5.4; yy += 1.05) ctx.fillRect(-0.16, yy, 0.32, 0.09); }); };
  const leafPaint = (P) => { P.gradient('#5d7d42', '#3c552c', 0.4); P.felt(0.7); P.marks('tick', { color: P2.shade('#5d7d42', 0.4), alpha: 0.5, size: 0.08, angle: 0.7 }); };
  const leafTuft = [[-1.15, 0], [-0.4, 0.42], [-0.68, 0.72], [0, 1.0], [0.68, 0.72], [0.4, 0.42], [1.15, 0]];
  let sd = seed * 13;
  [[-0.55, 5.2, 0.12, 0], [0.1, 6.1, -0.05, 0.5], [0.65, 4.6, -0.16, 1.0], [-0.15, 5.6, 0.05, 1.35]].forEach(([ox, hh, lean, ry], i) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 0, i * 0.16 - 0.24); piv.rotation.set(0, ry, lean); g.add(piv);
    cardMesh(H, [trap(0.44, 0.26, 0, hh), stalkPaint], (sd += 7), { parent: piv, back: 'kraft' });
    cardMesh(H, [leafTuft, leafPaint], (sd += 7), { y: hh - 0.3, parent: piv });
    cardMesh(H, [leafTuft, leafPaint], (sd += 7), { y: hh * 0.66, z: 0.1, ry: 0.7, parent: piv });
    cardMesh(H, [leafTuft, leafPaint], (sd += 7), { y: hh * 0.4, z: -0.08, ry: -0.5, parent: piv });
  });
  return g;
}
export function makeArecaPalm(H, seed = 1) {
  const g = new H.THREE.Group();
  const trunkPaint = (P) => { P.gradient('#8a7350', '#66522f', 0.7); P.felt(0.8); P.draw((ctx) => { ctx.fillStyle = '#4c3a20'; for (let yy = 0.4; yy < 3.6; yy += 0.55) ctx.fillRect(-0.3, yy, 0.6, 0.1); }); };
  const trunk = new H.THREE.Group(); trunk.rotation.z = 0.09; g.add(trunk);
  cardMesh(H, [trap(0.62, 0.34, 0, 3.7), trunkPaint], seed * 17, { parent: trunk, back: 'kraft' });
  const crown = new H.THREE.Group(); crown.position.set(-0.3, 3.65, 0); trunk.add(crown);
  const frond = [[0, 0], [0.24, 0.7], [0.15, 1.9], [0, 2.7], [-0.15, 1.9], [-0.24, 0.7]];
  const frondPaint = (P) => {
    P.gradient('#5f7f43', '#3e582c', 0.4); P.felt(0.7);
    P.draw((ctx) => { ctx.strokeStyle = '#33491f'; ctx.lineWidth = 0.07; ctx.beginPath(); ctx.moveTo(0, 0.1); ctx.lineTo(0, 2.6); ctx.stroke(); });
    P.marks('tick', { color: P2.shade('#5f7f43', 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  let sd = seed * 19;
  for (let i = 0; i < 7; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 7 * Math.PI * 2 + 0.3; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.85 - (i % 3) * 0.22; piv.add(tilt);
    cardMesh(H, [frond, frondPaint], (sd += 7), { parent: tilt });
  }
  for (const [nx, nz] of [[0.22, 0.1], [-0.18, 0.16], [0.02, -0.22]]) cardMesh(H, [ell(0, 0.17, 0.17, 0.17, 12), (P) => { P.gradient('#7a8a4a', '#556336', 0.4); }], (sd += 7), { x: nx, y: -0.18, z: nz, parent: crown });
  return g;
}
