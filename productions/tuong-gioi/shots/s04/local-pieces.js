// Shot 04 local pieces (to be merged into shared/pieces.js later if worth sharing).
// Modern Hanoi home on the ancestral-death anniversary (giỗ): Linh in white tee + jeans +
// black doll shoes, short bob; parents far by the altar. Palette from the row: incense red,
// offering gold, broken porcelain white, lake teal, night-dark shore; dusk mood.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { ell, trap, rectPts, sunStar, bird } from '../../shared/pieces.js';

export const LC = {
  incenseRed: '#b03024', incenseDark: '#7e1f16', goldTray: '#c9973f', goldPale: '#e8c476',
  porcelain: '#f2eee2', porcelainBlue: '#3d5a8a', rice: '#efe3c2', orange: '#e8862a',
  lake: '#2e5f63', lakeDeep: '#173c46', shoreDark: '#2c2f22', woodRed: '#7a3b26',
  wallCream: '#e6d5b8', tileA: '#b9bfae', tileB: '#9aa78f',
};

function base(P, c0, c1 = null) {
  P.gradient(c0, c1 || P2.shade(c0, -0.18), 0.35);
  P.felt(0.65);
  P.innerShade(P2.shade(c0, -0.55), { alpha: 0.3, blurPx: 7 });
}
function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, rx = 0, parent, back = 'mirror', name = '' } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: 84, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.y = ry; if (rx) m.rotation.x = rx; m.name = name; parent.add(m); return m;
}
export { cardMesh };

// ---- modern figure: front + profile cards per part, pivots for arms/head/legs ----
function facePaint(skin, mood, hairCol) {
  return (P) => {
    P.gradient(skin, P2.shade(skin, -0.08), 0.3); P.felt(0.6);
    P.draw((g) => {
      // head card is ell(0,0.42,0.39,0.43): features live at y 0.12..0.66 in shape space
      g.strokeStyle = hairCol; g.lineWidth = 0.09;
      g.beginPath(); g.ellipse(0, 0.64, 0.34, 0.28, 0, Math.PI * 0.12, Math.PI * 0.88); g.stroke(); // fringe line high on the crown
      g.fillStyle = '#241a1e';
      if (mood === 'shock') { // raised brows, wide round eyes, O mouth
        g.strokeStyle = '#241a1e'; g.lineWidth = 0.055;
        g.beginPath(); g.arc(-0.17, 0.55, 0.12, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
        g.beginPath(); g.arc(0.17, 0.55, 0.12, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
        for (const ex of [-0.17, 0.17]) { g.fillStyle = '#fffdf4'; g.beginPath(); g.ellipse(ex, 0.42, 0.09, 0.105, 0, 0, 7); g.fill(); g.fillStyle = '#241a1e'; g.beginPath(); g.arc(ex, 0.43, 0.05, 0, 7); g.fill(); }
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, 0.16, 0.095, 0.12, 0, 0, 7); g.fill();
        g.fillStyle = '#f4ead2'; g.fillRect(-0.06, 0.22, 0.12, 0.045); // teeth under the O
      } else if (mood === 'scold') { // angled-down brows, narrow eyes, open shouting mouth
        g.save(); g.translate(-0.17, 0.56); g.rotate(0.5); g.fillRect(-0.13, -0.04, 0.26, 0.08); g.restore();
        g.save(); g.translate(0.17, 0.56); g.rotate(-0.5); g.fillRect(-0.13, -0.04, 0.26, 0.08); g.restore();
        g.fillRect(-0.25, 0.42, 0.15, 0.055); g.fillRect(0.1, 0.42, 0.15, 0.055);
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, 0.18, 0.14, 0.1, 0, 0, 7); g.fill();
        g.fillStyle = '#f4ead2'; g.fillRect(-0.11, 0.24, 0.22, 0.055);
      } else { // worried: brows up-inward (inner ends raised), wide eyes, small o
        g.save(); g.translate(-0.17, 0.58); g.rotate(0.45); g.fillRect(-0.12, -0.035, 0.24, 0.07); g.restore();
        g.save(); g.translate(0.17, 0.58); g.rotate(-0.45); g.fillRect(-0.12, -0.035, 0.24, 0.07); g.restore();
        for (const ex of [-0.17, 0.17]) { g.beginPath(); g.ellipse(ex, 0.42, 0.065, 0.08, 0, 0, 7); g.fill(); }
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, 0.18, 0.065, 0.08, 0, 0, 7); g.fill();
      }
      g.fillStyle = P2.shade(skin, -0.38); g.fillRect(-0.035, 0.28, 0.07, 0.13); // nose
    });
  };
}
export function makeModernFigure(H, { seed = 1, scaleF = 1, hair = 'bob', top = '#f4efe2', bottom = '#4a5f8a', skin = '#f6dcb4', mood = 'shock', shoe = '#241a20' } = {}) {
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const s = seed * 31 + 11;
  const legPiece = () => {
    const pts = [[-0.24, 0.16], [0.08, 0.16], [0.14, 1.05], [-0.15, 1.05]];
    return [pts, (P) => {
      P.gradient(bottom, P2.shade(bottom, -0.15), 0.3); P.felt(0.6);
      P.draw((ctx) => { // shoe: big black doll-shoe / loafer blob at the foot
        ctx.fillStyle = shoe; ctx.beginPath(); ctx.ellipse(-0.06, 0.12, 0.24, 0.14, 0, 0, 7); ctx.fill();
        ctx.fillStyle = P2.shade(shoe, 0.4); ctx.fillRect(-0.22, 0.18, 0.32, 0.06);
        ctx.fillStyle = P2.shade(bottom, 0.25); ctx.fillRect(-0.15, 0.95, 0.29, 0.1); // cuff print
      });
    }];
  };
  const legs = [];
  for (const sx of [-1, 1]) {
    const hip = new H.THREE.Group(); hip.position.set(sx * 0.2, 0.98, -0.13); body.add(hip);
    cardMesh(H, legPiece(), s + legs.length, { y: -0.98, parent: hip, name: 'leg' });
    cardMesh(H, legPiece(), s + 20 + legs.length, { y: -0.98, z: -0.15, ry: -Math.PI / 2, parent: hip, name: 'leg side' });
    legs.push(hip);
  }
  // torso (tee / polo / blouse), front + profile behind
  const torsoY = 1.32;
  const torsoFront = [trap(0.82, 0.98, 0, 1.22), (P) => {
    P.gradient(top, P2.shade(top, -0.14), 0.35); P.felt(0.65);
    P.draw((ctx) => {
      ctx.fillStyle = P2.shade(top, -0.3); ctx.fillRect(-0.045, 0.12, 0.09, 1.05); // centre seam shadow
      ctx.fillStyle = P2.shade(top, 0.28); // collar V
      ctx.beginPath(); ctx.moveTo(-0.2, 1.2); ctx.lineTo(0.2, 1.2); ctx.lineTo(0, 0.94); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#b03024'; ctx.beginPath(); ctx.arc(0.26, 0.78, 0.07, 0, 7); ctx.fill(); // small red chest print
      ctx.fillStyle = P2.rgba('#ffffff', 0.55);
      for (const [dx, dy] of [[-0.3, 0.6], [-0.18, 0.35], [0.32, 0.5], [0.22, 0.28]]) { ctx.beginPath(); ctx.arc(dx, dy, 0.045, 0, 7); ctx.fill(); }
      ctx.fillStyle = P2.shade(top, -0.35); ctx.fillRect(-0.41, 0.16, 0.82, 0.1); // hem band
    });
    P.marks('dot', { color: P2.shade(top, -0.35), alpha: 0.3, size: 0.04, density: 0.35 });
  }];
  cardMesh(H, torsoFront, s + 2, { y: torsoY, z: 0.1, parent: body, name: 'torso' });
  // waist/hips card bridging torso bottom (1.32) to the leg tops: trousers seat + belt
  const waist = [trap(0.92, 0.84, 0, 0.62), (P) => {
    P.gradient(bottom, P2.shade(bottom, -0.18), 0.3); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = '#33241a'; ctx.fillRect(-0.42, 0.5, 0.84, 0.12); // belt
      ctx.fillStyle = P2.shade(bottom, -0.35); ctx.fillRect(-0.04, 0.05, 0.08, 0.45); // fly seam
      ctx.fillStyle = P2.shade(bottom, 0.2); ctx.fillRect(-0.03, 0.06, 0.06, 0.4);
    });
  }];
  cardMesh(H, waist, s + 33, { y: 0.88, z: 0.06, parent: body, name: 'waist' });
  const waistSide = [trap(0.5, 0.46, 0, 0.6), (P) => { P.gradient(P2.shade(bottom, -0.1), P2.shade(bottom, -0.28), 0.3); P.felt(0.6); }];
  cardMesh(H, waistSide, s + 34, { y: 0.88, z: -0.22, ry: -Math.PI / 2, parent: body, name: 'waist side' });
  const torsoSide = [trap(0.52, 0.55, 0, 1.18), (P) => {
    P.gradient(P2.shade(top, -0.08), P2.shade(top, -0.25), 0.3); P.felt(0.6);
    P.draw((ctx) => { ctx.fillStyle = P2.shade(top, 0.2); ctx.fillRect(0.1, 0.5, 0.12, 0.5); });
  }];
  cardMesh(H, torsoSide, s + 3, { y: torsoY + 0.02, z: -0.26, ry: -Math.PI / 2, parent: body, name: 'torso side' });
  // head group: bob/short hair mass BEHIND the face card, bun card for mother
  const headG = new H.THREE.Group(); headG.position.set(0, 2.52, 0.02); body.add(headG);
  const hairCol = '#241a20';
  const hairPts = hair === 'bob'
    ? [[-0.46, -0.18], [-0.48, 0.55], [-0.34, 0.92], [0, 1.02], [0.34, 0.92], [0.48, 0.55], [0.46, -0.18], [0.3, -0.3], [0.3, 0.18], [-0.3, 0.18], [-0.3, -0.3]]
    : [[-0.42, 0.05], [-0.44, 0.6], [-0.3, 0.94], [0, 1.0], [0.3, 0.94], [0.44, 0.6], [0.42, 0.05], [0.28, 0.2], [-0.28, 0.2]];
  const hairPiece = [hairPts, (P) => { base(P, hairCol, '#120c12'); P.marks('hatch', { color: P2.shade(hairCol, 0.5), alpha: 0.4, size: 0.05, angle: 1.2 }); }];
  cardMesh(H, hairPiece, s + 5, { z: -0.04, parent: headG, name: 'hair back' });
  const headPiece = [ell(0, 0.42, 0.39, 0.43, 26), facePaint(skin, mood, hairCol)];
  cardMesh(H, headPiece, s + 6, { z: 0.12, parent: headG, name: 'head' });
  const headSide = [ell(0, 0.42, 0.25, 0.37, 24), (P) => {
    P.gradient(P2.shade(skin, -0.04), P2.shade(skin, -0.16), 0.3); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = hairCol; ctx.beginPath(); ctx.ellipse(-0.05, 0.68, 0.2, 0.16, 0, Math.PI * 0.9, Math.PI * 2.05); ctx.fill();
      ctx.fillStyle = '#241a1e'; ctx.beginPath(); ctx.ellipse(0.14, 0.44, 0.035, 0.05, 0, 0, 7); ctx.fill(); // profile eye (never blank)
      ctx.strokeStyle = '#7a2e22'; ctx.lineWidth = 0.04; ctx.beginPath(); ctx.ellipse(0.16, 0.24, 0.05, 0.07, 0, 0, 7); ctx.stroke(); // profile mouth
    });
  }];
  cardMesh(H, headSide, s + 7, { z: -0.28, ry: -Math.PI / 2, parent: headG, name: 'head side' });
  if (hair === 'bun') {
    const bun = [ell(0, 0.15, 0.16, 0.14, 16), (P) => { base(P, hairCol, '#120c12'); }];
    cardMesh(H, bun, s + 9, { y: 0.88, z: 0.02, parent: headG, name: 'bun' });
    cardMesh(H, bun, s + 10, { y: 0.88, z: -0.2, ry: -Math.PI / 2, parent: headG, name: 'bun side' });
  }
  // arms: short sleeve (top colour) to elbow, skin forearm + hand
  const armPiece = () => {
    const pts = [[-0.15, 0.14], [0.15, 0.14], [0.13, -0.5], [0.1, -1.02], [0.03, -1.1], [-0.06, -1.02], [-0.13, -0.5]];
    return [pts, (P) => {
      P.gradient(top, P2.shade(top, -0.15), 0.35); P.felt(0.6);
      P.draw((ctx) => {
        ctx.fillStyle = skin; ctx.fillRect(-0.11, -0.98, 0.2, 0.52); // forearm
        ctx.fillRect(-0.13, -0.52, 0.26, 0.08); // sleeve cuff line
        ctx.beginPath(); ctx.ellipse(0, -1.04, 0.11, 0.1, 0, 0, 7); ctx.fill(); // hand
      });
    }];
  };
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new H.THREE.Group(); sh.position.set(sx * 0.53, 2.4, 0.04); body.add(sh);
    cardMesh(H, armPiece(), s + 12 + arms.length, { z: 0.09, parent: sh, name: 'arm' });
    cardMesh(H, armPiece(), s + 22 + arms.length, { z: -0.14, ry: -Math.PI / 2, parent: sh, name: 'arm side' });
    arms.push(sh);
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, headG, armL: arms[0], armR: arms[1], legs };
  return g;
}

// ---- ancestral altar cabinet (bàn thờ): red-brown wood, gold trim, door panels ----
export function altarCabinetPiece(w = 7.4, h = 4.4) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    base(P, LC.woodRed, '#55260f');
    P.draw((g) => {
      g.fillStyle = '#3d1a0c'; g.fillRect(-w / 2 + 0.3, 0.3, w - 0.6, h - 0.6);
      g.fillStyle = '#8a4a2c';
      for (const dx of [-w * 0.24, w * 0.24]) g.fillRect(dx - w * 0.19, 0.55, w * 0.38, h - 1.35);
      g.strokeStyle = LC.goldPale; g.lineWidth = 0.09;
      g.strokeRect(-w / 2 + 0.42, 0.42, w - 0.84, h - 0.84);
      g.fillStyle = LC.goldTray;
      for (const dx of [-w * 0.24, w * 0.24]) { g.beginPath(); g.arc(dx, h * 0.55, 0.34, 0, 7); g.fill(); g.beginPath(); g.arc(dx, h * 0.55, 0.16, 0, 7); g.fillStyle = '#55260f'; g.fill(); g.fillStyle = LC.goldTray; }
      for (let x = -w / 2 + 0.7; x < w / 2 - 0.5; x += 0.62) { g.beginPath(); g.arc(x, h - 0.42, 0.09, 0, 7); g.fill(); } // gold studs on the top rail
      g.fillStyle = LC.goldPale; sunStar(g, 0, h - 0.62, 0.42, 14); // Đông Sơn star on the rail
    });
    P.marks('hatch', { color: P2.shade(LC.woodRed, -0.4), alpha: 0.4, size: 0.05, angle: 0.15 });
  };
  return [pts, paint];
}
// low offering table front card
export function offeringTablePiece(w = 6.4, h = 1.7) {
  const pts = [[-w / 2, 0.7], [-w * 0.34, 0.7], [-w * 0.3, 0], [-w * 0.42, 0], [-w * 0.46, 0.7], [-w / 2, 1.7], [w / 2, 1.7], [w / 2, 0.7], [w * 0.46, 0.7], [w * 0.42, 0], [w * 0.3, 0], [w * 0.34, 0.7]];
  const paint = (P) => {
    base(P, '#8a5a34', '#5f3a1e');
    P.draw((g) => {
      g.fillStyle = '#a87344'; g.fillRect(-w / 2, 1.42, w, 0.28); // tabletop slab
      g.fillStyle = '#4a2c14'; g.fillRect(-w * 0.46, 0.72, w * 0.92, 0.34); // apron shadow band
      g.strokeStyle = LC.goldPale; g.lineWidth = 0.07;
      g.beginPath(); g.moveTo(-w * 0.44, 0.9); g.lineTo(w * 0.44, 0.9); g.stroke();
      g.fillStyle = LC.goldTray;
      for (let x = -w * 0.36; x < w * 0.4; x += 0.85) { g.beginPath(); g.arc(x, 1.5, 0.1, 0, 7); g.fill(); }
      sunStar(g, 0, 0.9, 0.22, 14);
    });
    P.marks('hatch', { color: P2.shade('#8a5a34', -0.4), alpha: 0.35, size: 0.05, angle: 0.1 });
  };
  return [pts, paint];
}
// golden offering tray (mâm đồng) — used lying flat on the table
export function trayPiece(r = 1.9) {
  const pts = ell(0, 0, r, r * 0.42, 36);
  const paint = (P) => {
    base(P, LC.goldTray, '#9a6f28');
    P.draw((g) => {
      g.strokeStyle = '#7c5518'; g.lineWidth = 0.1; g.beginPath(); g.ellipse(0, 0, r * 0.92, r * 0.38, 0, 0, 7); g.stroke();
      g.strokeStyle = LC.goldPale; g.lineWidth = 0.08; g.beginPath(); g.ellipse(0, 0, r * 0.62, r * 0.25, 0, 0, 7); g.stroke();
      g.fillStyle = '#7c5518';
      for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; g.beginPath(); g.ellipse(Math.cos(a) * r * 0.78, Math.sin(a) * r * 0.32, 0.09, 0.07, a, 0, 7); g.fill(); }
      g.fillStyle = LC.goldPale; sunStar(g, 0, 0, r * 0.2, 14);
    });
  };
  return [pts, paint];
}
// small porcelain bowl (blue-white), front card
export function bowlPiece(w = 1.1, h = 0.55) {
  const pts = [[-w / 2, h], [w / 2, h], [w * 0.36, h * 0.55], [w * 0.2, 0.06], [-w * 0.2, 0.06], [-w * 0.36, h * 0.55]];
  const paint = (P) => {
    base(P, LC.porcelain, '#cfc8b2');
    P.draw((g) => {
      g.fillStyle = '#e3d9bd'; g.fillRect(-w / 2, h - 0.1, w, 0.1); // rice surface
      g.fillStyle = LC.porcelainBlue; g.fillRect(-w * 0.44, h * 0.62, w * 0.88, 0.09);
      g.beginPath(); g.moveTo(-w * 0.3, h * 0.3); g.lineTo(0, h * 0.48); g.lineTo(w * 0.3, h * 0.3); g.strokeStyle = LC.porcelainBlue; g.lineWidth = 0.07; g.stroke();
      for (const dx of [-0.16, 0, 0.16]) { g.beginPath(); g.arc(dx * w, h * 0.3, 0.045, 0, 7); g.fill(); }
    });
  };
  return [pts, paint];
}
// orange (quýt/cam fruit on the offering tray) as a round card
export function fruitPiece(r = 0.34) {
  const pts = ell(0, r, r, r * 0.92, 22);
  const paint = (P) => {
    base(P, LC.orange, '#c26214');
    P.draw((g) => {
      g.fillStyle = '#4c6636'; g.beginPath(); g.ellipse(0.08, r * 0.95, 0.16, 0.07, 0.5, 0, 7); g.fill(); // leaf
      g.fillStyle = P2.rgba('#ffd9a0', 0.8);
      for (const [dx, dy] of [[-0.4, 0.3], [0.25, -0.2], [-0.1, -0.45]]) { g.beginPath(); g.arc(dx * r, r + dy * r, 0.05, 0, 7); g.fill(); }
    });
  };
  return [pts, paint];
}
// broken porcelain shard: jagged triangle, white with blue pattern
export function shardPiece(s = 0.55) {
  const pts = [[-s, 0], [s * 0.7, s * 0.15], [s * 0.25, s * 0.85], [-s * 0.55, s * 0.7], [-s * 0.85, s * 0.3]];
  const paint = (P) => {
    base(P, LC.porcelain, '#cfc8b2');
    P.draw((g) => {
      g.strokeStyle = LC.porcelainBlue; g.lineWidth = 0.07;
      g.beginPath(); g.moveTo(-s * 0.6, s * 0.25); g.lineTo(s * 0.4, s * 0.4); g.stroke();
      g.fillStyle = LC.porcelainBlue; g.beginPath(); g.arc(s * 0.1, s * 0.45, 0.1, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}
// spilled rice mound card (pops up on its hinge after the crash)
export function ricePilePiece(w = 1.6, h = 0.55) {
  const pts = [[-w / 2, 0], [-w * 0.2, h * 0.72], [0, h], [w * 0.22, h * 0.7], [w / 2, 0]];
  const paint = (P) => {
    base(P, LC.rice, '#cbbd92');
    P.marks('dot', { color: '#a08e64', alpha: 0.6, size: 0.04, density: 0.7 });
    P.draw((g) => { g.strokeStyle = P2.rgba('#fff6da', 0.9); g.lineWidth = 0.05; for (let i = 0; i < 7; i++) { const x = -w * 0.34 + i * w * 0.11; g.beginPath(); g.moveTo(x, 0.12); g.lineTo(x + 0.14, 0.2); g.stroke(); } });
  };
  return [pts, paint];
}
// incense sticks in their cup (card), red sticks with ember tips
export function incensePiece(w = 1.1, h = 1.5) {
  const pts = [[-w * 0.32, 0], [w * 0.32, 0], [w * 0.42, h * 0.34], [-w * 0.42, h * 0.34]];
  const paint = (P) => {
    base(P, '#6e3a22', '#46230f');
    P.draw((g) => {
      g.strokeStyle = LC.incenseRed; g.lineWidth = 0.09;
      for (const dx of [-0.3, -0.15, 0, 0.15, 0.3]) { g.beginPath(); g.moveTo(dx * w * 0.5, h * 0.3); g.lineTo(dx * w * 0.85, h * 0.98); g.stroke(); }
      g.fillStyle = '#ffb45a';
      for (const dx of [-0.3, -0.15, 0, 0.15, 0.3]) { g.beginPath(); g.arc(dx * w * 0.85, h * 0.98, 0.045, 0, 7); g.fill(); }
      g.fillStyle = LC.goldPale; g.fillRect(-w * 0.42, h * 0.24, w * 0.84, 0.08);
    });
  };
  return [pts, paint];
}
// pale incense smoke curl (mover card)
export function smokeCurlPiece(r = 0.7) {
  const pts = [];
  for (let i = 0; i <= 26; i++) { const a = i / 26 * Math.PI * 1.9, rr = r * (1 - i / 26 * 0.72); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.9 + r]); }
  for (let i = 26; i >= 0; i--) { const a = i / 26 * Math.PI * 1.9, rr = Math.max(0.12, r * (1 - i / 26 * 0.72) - r * 0.34); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.9 + r]); }
  const paint = (P) => {
    P.gradient('#e8e2d2', '#b9b0a0', 0.6); P.felt(0.4);
    P.draw((g) => { g.strokeStyle = P2.rgba('#9a9284', 0.6); g.lineWidth = r * 0.06; g.beginPath(); g.arc(0, r, r * 0.5, 0.4, 5.2); g.stroke(); });
  };
  return [pts, paint];
}
// red paper lantern (card) with gold tassel — foreground layer
export function lanternPiece(r = 0.85) {
  const pts = ell(0, r, r, r * 0.82, 26);
  const paint = (P) => {
    base(P, LC.incenseRed, LC.incenseDark);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#5e150d', 0.7); g.lineWidth = 0.07;
      for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(i * r * 0.28, r * 0.2); g.lineTo(i * r * 0.32, r * 1.8); g.stroke(); }
      g.fillStyle = LC.goldTray; g.fillRect(-r * 0.4, r * 1.72, r * 0.8, 0.12); g.fillRect(-r * 0.4, r * 0.16, r * 0.8, 0.12);
      g.fillStyle = LC.goldPale; sunStar(g, 0, r, r * 0.3, 14);
      g.strokeStyle = LC.goldTray; g.lineWidth = 0.06;
      for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(i * 0.12, r * 0.16); g.lineTo(i * 0.14, -0.12); g.stroke(); }
      g.fillStyle = P2.rgba('#ffe9a8', 0.55); g.beginPath(); g.ellipse(0, r, r * 0.34, r * 0.28, 0, 0, 7); g.fill(); // candlelit centre print, no glow disc
    });
  };
  return [pts, paint];
}
// lotus leaf (flat card): notched disc with radiating veins
export function lotusLeafPiece(r = 1.2) {
  const pts = [];
  for (let i = 0; i <= 24; i++) { const a = Math.PI * 0.12 + i / 24 * Math.PI * 1.76; pts.push([Math.cos(a) * r, Math.sin(a) * r * 0.8]); }
  pts.push([r * 0.2, r * 0.1]);
  const paint = (P) => {
    base(P, '#5d7d42', '#3c552c');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#33491f', 0.8); g.lineWidth = 0.05;
      for (let i = 0; i < 9; i++) { const a = Math.PI * 0.2 + i * Math.PI * 0.2; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(a) * r * 0.9, Math.sin(a) * r * 0.72); g.stroke(); }
      g.fillStyle = P2.rgba('#d9e8bd', 0.85); g.beginPath(); g.ellipse(r * 0.3, r * 0.25, 0.09, 0.06, 0.4, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}
// lotus flower card (pink layered petals)
export function lotusFlowerPiece(s = 0.8) {
  const pts = [[-s * 0.5, 0], [-s * 0.55, s * 0.45], [-s * 0.2, s * 0.3], [0, s * 0.95], [s * 0.2, s * 0.3], [s * 0.55, s * 0.45], [s * 0.5, 0]];
  const paint = (P) => {
    base(P, '#e08ab0', '#b85c84');
    P.layer((g) => { g.beginPath(); g.moveTo(-s * 0.22, 0.02); g.lineTo(0, s * 0.6); g.lineTo(s * 0.22, 0.02); g.closePath(); g.fill(); }, '#f2b8d0', { lip: 0.6 });
    P.draw((g) => { g.fillStyle = '#f7cf5a'; g.beginPath(); g.ellipse(0, s * 0.18, s * 0.12, s * 0.1, 0, 0, 7); g.fill(); });
  };
  return [pts, paint];
}
// reed clump for the lakeshore
export function reedPiece(w = 1.6, h = 3.2) {
  const pts = [[-w / 2, 0], [-w * 0.3, 0], [-w * 0.16, h * 0.9], [0, h], [w * 0.18, h * 0.88], [w * 0.32, 0], [w / 2, 0]];
  const paint = (P) => {
    base(P, '#4f6d3a', '#33491f');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#223316', 0.8); g.lineWidth = 0.06;
      for (const dx of [-0.5, -0.22, 0.05, 0.3]) { g.beginPath(); g.moveTo(dx * w, 0.1); g.lineTo(dx * w * 0.6, h * 0.92); g.stroke(); }
      g.fillStyle = '#7a5636'; g.beginPath(); g.ellipse(-0.12 * w, h * 0.8, 0.09, 0.32, 0.15, 0, 7); g.fill(); // cattail head
      g.fillStyle = '#8aa86a';
      for (const dx of [-0.44, 0.4]) { g.beginPath(); g.ellipse(dx * w, h * 0.35, 0.08, 0.42, dx * 1.6, 0, 7); g.fill(); } // side leaves
    });
    P.marks('tick', { color: P2.shade('#4f6d3a', 0.35), alpha: 0.45, size: 0.08, angle: 0.8 });
  };
  return [pts, paint];
}
// areca/banana palm for the yard and far shore (crossed fronds in scene)
export function palmPiece(h = 5.2) {
  const pts = [[-0.42, 0], [0.42, 0], [0.3, 0.62], [0.42, 0.7], [0.24, h * 0.78], [0.1, h], [-0.12, h], [-0.26, h * 0.76], [-0.42, 0.7], [-0.3, 0.62]];
  const paint = (P) => {
    base(P, '#8a7350', '#66522f');
    P.draw((g) => {
      g.fillStyle = '#4c3a20';
      for (let yy = 0.4; yy < h * 0.92; yy += 0.55) g.fillRect(-0.4, yy, 0.8, 0.1);
      g.fillStyle = P2.rgba('#c9bd8a', 0.8); g.fillRect(-0.08, 0.2, 0.14, h * 0.7);
    });
  };
  return [pts, paint];
}
export function frondPiece(len = 2.7) {
  const pts = [[0, 0], [0.24, len * 0.26], [0.15, len * 0.7], [0, len], [-0.15, len * 0.7], [-0.24, len * 0.26]];
  const paint = (P) => {
    base(P, '#5f7f43', '#3e582c');
    P.draw((g) => { g.strokeStyle = '#33491f'; g.lineWidth = 0.07; g.beginPath(); g.moveTo(0, 0.1); g.lineTo(0, len * 0.95); g.stroke(); });
    P.marks('tick', { color: P2.shade('#5f7f43', 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  return [pts, paint];
}
// splash droplet: round-teardrop (mover)
export function dropPiece(s = 0.3) {
  const pts = [];
  for (let i = 0; i <= 14; i++) { const a = i / 14 * Math.PI * 2; const rr = 1 + 0.35 * Math.max(0, Math.sin(a)); pts.push([Math.cos(a) * s * 0.62 * rr, Math.sin(a) * s * 0.62 * rr * (Math.sin(a) > 0 ? 1.45 : 0.9)]); }
  const paint = (P) => {
    base(P, '#e4f4f6', '#a8ccd4');
    P.draw((g) => { g.fillStyle = P2.rgba('#ffffff', 0.95); g.beginPath(); g.ellipse(-s * 0.12, s * 0.3, s * 0.16, s * 0.3, 0.3, 0, 7); g.fill(); });
  };
  return [pts, paint];
}
// thin annulus splash ring (hairline slit at angle 0) — lying on the lake, grows on the clock
export function splashRingPiece(r = 2.2) {
  const pts = [];
  const N = 30, squash = 0.72, inner = 0.8;
  for (let i = 0; i <= N; i++) { const a = i / N * Math.PI * 2; pts.push([Math.cos(a) * r, Math.sin(a) * r * squash]); }
  for (let i = N; i >= 0; i--) { const a = i / N * Math.PI * 2; pts.push([Math.cos(a) * r * inner, Math.sin(a) * r * squash * inner]); }
  const paint = (P) => {
    P.gradient('#eefcf8', '#9fd0d8', 0.4); P.felt(0.4);
    P.draw((g) => {
      g.fillStyle = P2.rgba('#ffffff', 0.85);
      for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + 0.4; g.beginPath(); g.ellipse(Math.cos(a) * r * 0.9, Math.sin(a) * r * squash * 0.9, 0.13, 0.09, a, 0, 7); g.fill(); }
    });
  };
  return [pts, paint];
}
// plastic stool (modern Vietnamese home) — small blue/red stool front card
export function stoolPiece(w = 1.5, h = 1.35, col = '#3d6ea8') {
  const pts = [[-w / 2, h], [w / 2, h], [w * 0.38, 0], [-w * 0.38, 0]]; // solid tapered body (no goalpost gap)
  const paint = (P) => {
    base(P, col, P2.shade(col, -0.25));
    P.draw((g) => {
      g.fillStyle = P2.shade(col, 0.3); g.fillRect(-w / 2, h * 0.84, w, h * 0.16); // seat slab
      g.fillStyle = P2.rgba('#ffffff', 0.8);
      for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(-w * 0.3 + i * w * 0.15, h * 0.92, 0.05, 0, 7); g.fill(); }
      g.fillStyle = P2.shade(col, -0.45); // dark slot + leg seams
      g.fillRect(-w * 0.07, h * 0.34, w * 0.14, h * 0.42);
      g.fillRect(-w * 0.24, h * 0.08, 0.07, h * 0.6); g.fillRect(w * 0.18, h * 0.08, 0.07, h * 0.6);
      g.fillStyle = P2.shade(col, -0.2); g.fillRect(-w * 0.38, 0, w * 0.76, h * 0.1);
    });
    P.marks('dot', { color: P2.shade(col, 0.2), alpha: 0.4, size: 0.04, density: 0.4 });
  };
  return [pts, paint];
}
// framed ancestral photo card (no text) — small gilt frame with a soft portrait blob
export function photoFramePiece(w = 1.1, h = 1.5) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    base(P, LC.goldTray, '#8a5f1e');
    P.draw((g) => {
      g.fillStyle = '#e8dcc0'; g.fillRect(-w * 0.32, 0.18, w * 0.64, h - 0.36);
      g.fillStyle = '#9a8a72'; g.beginPath(); g.ellipse(0, h * 0.62, w * 0.18, h * 0.16, 0, 0, 7); g.fill(); // head
      g.fillStyle = '#6e5c46'; g.beginPath(); g.ellipse(0, h * 0.3, w * 0.26, h * 0.2, 0, Math.PI, 0); g.fill(); // shoulders
    });
  };
  return [pts, paint];
}
export { bird };
