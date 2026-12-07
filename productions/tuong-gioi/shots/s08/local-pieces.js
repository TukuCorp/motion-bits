// Shot 08 local pieces (to be merged into shared/pieces.js later if worth sharing).
// "Mo Cui Tren Xe Tien / Opening the Cage on the Money Cart": forest road at night beside the
// royal money cart — Linh (canonical from s04) works the cage lock, a bound topknot boy sits
// by the wheel, a bearded man grips the cage bars; soldiers and the Vang Den bandits fight
// behind the cart. Palette (research row 8): cage wood brown, iron-chain grey, money-sack
// gold, torch red, forest green. New pieces worth sharing: makeAncientFigure (parameterised
// ancient T-cross figure with printed front+profile faces, beard, scarf/topknot/loose hair),
// wheelPiece (spoked cart wheel), sackPiece/bundlePiece/ingotPiece (money load),
// plankPanelPiece (Dong Son medallion cart side), lockPlatePiece/padlockPiece/keyPiece/
// keyBunchPiece/chainPiece (the cage-lock story props), ropeCoilPiece, tarpPiece,
// bushPiece/bananaLeafPiece/treeTrunkPiece (forest dressing), knifePiece.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { C, ell, trap, rectPts, sunStar, bird, drumMedallion } from '../../shared/pieces.js';

export const LC = {
  cageWood: '#7a5230', cageDark: '#4e3319', cagePale: '#9a7040',
  iron: '#707782', ironDark: '#3f444c', ironPale: '#a6aeb8',
  brass: '#c9973f', brassPale: '#e8c476',
  sack: '#96754e', sackDark: '#6d5436',
  moneyGold: '#dcab3f', moneyPaper: '#eed488',
  tarp: '#6d6a4f', tarpDark: '#4c4936',
  leafDark: '#2c3d24', leaf: '#42582e', leafPale: '#6d8a4a',
  rope: '#a8895a', ropeDark: '#7a5f3a',
  scarfRed: '#a83a2e', banditTunic: '#4a4038', banditDark: '#33291f',
  boyTunic: '#c9b88f', manTunic: '#8a7a5e', manSkin: '#eec39a',
  forestGround: '#46523e',
};

function base(P, c0, c1 = null) {
  P.gradient(c0, c1 || P2.shade(c0, -0.18), 0.35);
  P.felt(0.65);
  P.innerShade(P2.shade(c0, -0.55), { alpha: 0.3, blurPx: 7 });
}
export function addCard(H, parent, piece, seed, o = {}) {
  const m = makeCard(piece[0], {
    paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035,
    pxPerUnit: o.pxPerUnit || 64, seed, back: o.back || 'mirror', folds: [],
  });
  if (o.x !== undefined || o.y !== undefined || o.z !== undefined) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  if (o.rx) m.rotation.x = o.rx;
  if (o.ry) m.rotation.y = o.ry;
  if (o.rz) m.rotation.z = o.rz;
  if (parent) parent.add(m);
  return m;
}
function cardMesh(H, piece, seed, o = {}) { return addCard(H, o.parent, piece, seed, { ...o, pxPerUnit: 84 }); }

// ============================================================================
// ANCIENT FIGURE — parameterised T-cross paper model (front + profile cards,
// printed faces both ways). Moods: plain | fierce | pain | worried | grim.
// Hair: topknot | scarf | loose. Optional ragged beard card.
// ============================================================================
function ancientFacePaint(skin, mood, hairCol) {
  return (P) => {
    P.gradient(skin, P2.shade(skin, -0.08), 0.3); P.felt(0.6);
    P.draw((g) => {
      g.strokeStyle = hairCol; g.lineWidth = 0.17;
      g.beginPath(); g.ellipse(0, 0.42, 0.32, 0.36, 0, Math.PI * 0.14, Math.PI * 0.86); g.stroke(); // crown hair line
      const ink = '#241a1e';
      g.fillStyle = ink;
      const brow = (x, y, rot, w = 0.22, hgt = 0.06) => { g.save(); g.translate(x, y); g.rotate(rot); g.fillRect(-w / 2, -hgt / 2, w, hgt); g.restore(); };
      if (mood === 'fierce') { // bandit: brows slashed down-inward, narrow eyes, gritted teeth
        brow(-0.17, 0.34, 0.5, 0.26, 0.08); brow(0.17, 0.34, -0.5, 0.26, 0.08);
        g.fillRect(-0.24, 0.2, 0.14, 0.045); g.fillRect(0.1, 0.2, 0.14, 0.045);
        g.fillStyle = '#f4ead2'; g.fillRect(-0.13, -0.13, 0.26, 0.09);
        g.strokeStyle = '#7a2e22'; g.lineWidth = 0.03; g.beginPath(); g.moveTo(-0.13, -0.085); g.lineTo(0.13, -0.085); g.stroke();
      } else if (mood === 'pain') { // wrenched up-inward brows, squeezed eyes, grimace
        brow(-0.17, 0.37, -0.55); brow(0.17, 0.37, 0.55);
        g.save(); g.translate(-0.17, 0.2); g.rotate(-0.3); g.fillRect(-0.1, -0.03, 0.2, 0.055); g.restore();
        g.save(); g.translate(0.17, 0.2); g.rotate(0.3); g.fillRect(-0.1, -0.03, 0.2, 0.055); g.restore();
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, -0.13, 0.11, 0.075, 0, 0, 7); g.fill();
        g.fillStyle = '#f4ead2'; g.fillRect(-0.085, -0.09, 0.17, 0.05);
      } else if (mood === 'worried') { // brows up-inward, wide eyes
        brow(-0.17, 0.38, -0.45); brow(0.17, 0.38, 0.45);
        for (const ex of [-0.17, 0.17]) {
          g.fillStyle = '#fffdf4'; g.beginPath(); g.ellipse(ex, 0.2, 0.07, 0.085, 0, 0, 7); g.fill();
          g.fillStyle = ink; g.beginPath(); g.arc(ex, 0.21, 0.038, 0, 7); g.fill();
        }
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, -0.12, 0.07, 0.09, 0, 0, 7); g.fill();
      } else if (mood === 'grim') { // the caged man: heavy brows, half-lidded eyes, flat mouth high above the beard
        brow(-0.17, 0.35, 0.28, 0.24, 0.075); brow(0.17, 0.35, -0.28, 0.24, 0.075);
        for (const ex of [-0.17, 0.17]) { g.beginPath(); g.ellipse(ex, 0.2, 0.055, 0.065, 0, 0, 7); g.fill(); }
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, 0.0, 0.1, 0.032, 0, 0, 7); g.fill();
      } else { // plain: even brows, round eyes, small mouth
        g.fillRect(-0.26, 0.33, 0.18, 0.045); g.fillRect(0.08, 0.33, 0.18, 0.045);
        g.beginPath(); g.ellipse(-0.17, 0.2, 0.045, 0.06, 0, 0, 7); g.fill();
        g.beginPath(); g.ellipse(0.17, 0.2, 0.045, 0.06, 0, 0, 7); g.fill();
        g.fillStyle = '#7a2e22'; g.fillRect(-0.09, -0.13, 0.18, 0.035);
      }
      g.fillStyle = P2.shade(skin, -0.38); g.fillRect(-0.03, 0.03, 0.06, 0.12); // nose
      if (mood === 'grim') { // gaunt cheek hollows
        g.fillStyle = P2.rgba(P2.shade(skin, -0.3), 0.55);
        for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 0.27, 0.02, 0.08, 0.12, 0.2 * sx, 0, 7); g.fill(); }
      }
    });
  };
}
export function beardPiece(col = '#5d4a3a') {
  const pts = [[-0.35, 0.06], [-0.37, -0.12], [-0.28, -0.32], [-0.18, -0.2], [-0.08, -0.38], [0.02, -0.24], [0.11, -0.36], [0.2, -0.2], [0.29, -0.31], [0.36, -0.1], [0.34, 0.06], [0.16, -0.02], [0, 0.02], [-0.16, -0.02]];
  const paint = (P) => {
    base(P, col, P2.shade(col, -0.3));
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#8a7a68', 0.7); g.lineWidth = 0.035;
      for (const dx of [-0.22, -0.1, 0.03, 0.15, 0.26]) { g.beginPath(); g.moveTo(dx, -0.02); g.lineTo(dx * 1.15, -0.26); g.stroke(); }
    });
    P.marks('hatch', { color: P2.shade(col, 0.35), alpha: 0.45, size: 0.045, angle: 1.35 });
  };
  return [pts, paint];
}
export function makeAncientFigure(H, { seed = 1, scaleF = 1, tunic = '#b3a37e', trim = '#9c7a3a', legCol = '#7d7260', skin = C.skin, mood = 'plain', hair = 'topknot', beard = false } = {}) {
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const s = seed * 31 + 7;
  const legPiece = () => [[[-0.21, 0.16], [0.04, 0.16], [0.13, 0.95], [-0.13, 0.95]], (P) => {
    P.gradient(legCol, P2.shade(legCol, -0.18), 0.3); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = '#33241a'; ctx.beginPath(); ctx.ellipse(-0.05, 0.1, 0.2, 0.11, 0, 0, 7); ctx.fill(); // shoe blob
      ctx.fillStyle = P2.shade(legCol, 0.3); ctx.fillRect(-0.16, 0.92, 0.3, 0.07); // cuff print
    });
  }];
  const legs = [];
  for (const sx of [-1, 1]) {
    const hip = new H.THREE.Group(); hip.position.set(sx * 0.21, 0.98, -0.14); body.add(hip);
    cardMesh(H, legPiece(), s + legs.length, { y: -0.98, parent: hip, name: 'leg' });
    cardMesh(H, legPiece(), s + 20 + legs.length, { y: -0.98, z: -0.16, ry: -Math.PI / 2, parent: hip, name: 'leg side' });
    legs.push(hip);
  }
  const torsoY = 1.32;
  const torsoFront = [trap(0.82, 0.98, 0, 1.22), (P) => {
    P.gradient(tunic, P2.shade(tunic, -0.2), 0.35); P.felt(0.7);
    P.draw((ctx) => {
      ctx.strokeStyle = P2.shade(tunic, -0.42); ctx.lineWidth = 0.06; // cross collar (Vietnamese tunic V)
      ctx.beginPath(); ctx.moveTo(-0.32, 1.2); ctx.lineTo(0, 0.8); ctx.lineTo(0.32, 1.2); ctx.stroke();
      ctx.fillStyle = skin; ctx.beginPath(); ctx.moveTo(-0.12, 1.2); ctx.lineTo(0, 1.0); ctx.lineTo(0.12, 1.2); ctx.closePath(); ctx.fill();
      ctx.fillStyle = trim; ctx.fillRect(-0.41, 0.14, 0.82, 0.13); // belt band
      ctx.fillStyle = P2.shade(tunic, -0.35); ctx.fillRect(-0.035, 0.28, 0.07, 0.85); // centre seam below belt
      ctx.fillStyle = P2.rgba('#f2e6c8', 0.75);
      for (const bx of [-0.3, 0.3]) { ctx.beginPath(); ctx.arc(bx, 0.22, 0.04, 0, 7); ctx.fill(); }
    });
    P.marks('dot', { color: P2.shade(tunic, -0.4), alpha: 0.3, size: 0.04, density: 0.35 });
  }];
  cardMesh(H, torsoFront, s + 2, { y: torsoY, z: 0.1, parent: body, name: 'torso' });
  const skirt = [trap(0.98, 0.84, 0, 0.55), (P) => {
    P.gradient(tunic, P2.shade(tunic, -0.24), 0.4); P.felt(0.6);
    P.draw((ctx) => { ctx.fillStyle = trim; ctx.fillRect(-0.49, 0.02, 0.98, 0.09); ctx.fillStyle = P2.shade(tunic, -0.38); ctx.fillRect(-0.03, 0.08, 0.06, 0.42); });
  }];
  cardMesh(H, skirt, s + 34, { y: 0.92, z: 0.07, parent: body, name: 'skirt' });
  const torsoSide = [trap(0.52, 0.55, 0, 1.18), (P) => { P.gradient(P2.shade(tunic, -0.1), P2.shade(tunic, -0.28), 0.3); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = trim; ctx.fillRect(0.08, 0.14, 0.12, 0.13); }); }];
  cardMesh(H, torsoSide, s + 3, { y: torsoY + 0.02, z: -0.26, ry: -Math.PI / 2, parent: body, name: 'torso side' });
  // head
  const headG = new H.THREE.Group(); headG.position.set(0, 2.5, 0.02); body.add(headG);
  const hairCol = '#241a20';
  cardMesh(H, [ell(0, 0.42, 0.4, 0.44, 26), ancientFacePaint(skin, mood, hairCol)], s + 6, { z: 0.1, parent: headG, name: 'head' });
  const headSide = [ell(0, 0.42, 0.26, 0.38, 24), (P) => {
    P.gradient(P2.shade(skin, -0.04), P2.shade(skin, -0.18), 0.3); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = hairCol; ctx.beginPath(); ctx.ellipse(-0.06, 0.68, 0.19, 0.15, 0, Math.PI * 0.85, Math.PI * 2.05); ctx.fill(); // hair mass
      ctx.strokeStyle = '#241a1e'; ctx.lineWidth = 0.05;
      ctx.beginPath(); ctx.moveTo(0.08, 0.54); ctx.lineTo(0.24, 0.5); ctx.stroke(); // brow
      ctx.fillStyle = '#241a1e'; ctx.beginPath(); ctx.ellipse(0.15, 0.42, 0.038, 0.052, 0, 0, 7); ctx.fill(); // profile eye
      ctx.fillStyle = P2.shade(skin, -0.32); ctx.beginPath(); ctx.ellipse(-0.12, 0.36, 0.06, 0.085, 0, 0, 7); ctx.fill(); // ear
      ctx.strokeStyle = '#7a2e22'; ctx.lineWidth = 0.04; ctx.beginPath(); ctx.ellipse(0.17, 0.2, 0.05, 0.07, 0, 0, 7); ctx.stroke(); // mouth
    });
  }];
  cardMesh(H, headSide, s + 7, { z: -0.3, ry: -Math.PI / 2, parent: headG, name: 'head side' });
  if (beard) cardMesh(H, beardPiece(), s + 15, { y: 0.08, z: 0.21, parent: headG, name: 'beard' });
  if (hair === 'topknot') {
    const hairCap = [ell(0, 0.8, 0.4, 0.17, 22), (P) => { base(P, hairCol, '#171016'); }];
    cardMesh(H, hairCap, s + 8, { z: 0.15, parent: headG, name: 'hair cap' });
    const knot = [ell(0, 0.14, 0.15, 0.13, 16), (P) => { base(P, '#171016'); }];
    cardMesh(H, knot, s + 9, { y: 0.86, z: 0.12, parent: headG, name: 'topknot' });
    cardMesh(H, knot, s + 10, { y: 0.86, z: -0.18, ry: -Math.PI / 2, parent: headG, name: 'topknot side' });
  } else if (hair === 'scarf') {
    const scarfPts = [[-0.46, 0.6], [-0.36, 0.92], [0, 1.05], [0.36, 0.92], [0.46, 0.6], [0.3, 0.56], [0, 0.78], [-0.3, 0.56]];
    const scarfPaint = (P) => {
      base(P, LC.scarfRed, '#7e1f16');
      P.draw((ctx) => {
        ctx.fillStyle = '#e8c476';
        for (let x = -0.3; x <= 0.3; x += 0.2) { ctx.beginPath(); ctx.arc(x, 0.82, 0.04, 0, 7); ctx.fill(); }
        ctx.fillStyle = P2.rgba('#5e150d', 0.8); ctx.fillRect(-0.46, 0.58, 0.92, 0.07);
      });
    };
    cardMesh(H, [scarfPts, scarfPaint], s + 8, { z: 0.16, parent: headG, name: 'headscarf' });
    const tail = [[-0.12, 0], [0.12, 0], [0.16, -0.42], [0, -0.5], [-0.16, -0.42]];
    cardMesh(H, [tail, scarfPaint], s + 9, { x: 0.46, y: 0.68, z: 0.14, rz: -0.22, parent: headG, name: 'scarf tail' });
    cardMesh(H, [tail, scarfPaint], s + 10, { x: -0.44, y: 0.66, z: 0.1, rz: 0.3, parent: headG, name: 'scarf tail L' });
  } else { // loose wild hair (the caged man)
    const wild = [[-0.42, -0.05], [-0.44, 0.5], [-0.34, 0.78], [-0.22, 0.66], [-0.08, 0.88], [0.06, 0.68], [0.18, 0.9], [0.3, 0.68], [0.42, 0.76], [0.4, 0.1], [0.34, -0.06], [0.24, -0.02], [-0.24, -0.02]];
    cardMesh(H, [wild, (P) => { base(P, '#2c2018', '#17100a'); P.marks('hatch', { color: '#5a4632', alpha: 0.5, size: 0.05, angle: 1.2 }); }], s + 8, { z: -0.05, parent: headG, name: 'wild hair' });
  }
  // arms: tunic sleeve, skin forearm + hand
  const armPiece = () => [[[-0.15, 0.14], [0.15, 0.14], [0.13, -0.52], [0.11, -1.02], [0.03, -1.12], [-0.07, -1.02], [-0.13, -0.52]], (P) => {
    P.gradient(tunic, P2.shade(tunic, -0.2), 0.35); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = skin; ctx.fillRect(-0.11, -1.0, 0.2, 0.52); // forearm
      ctx.beginPath(); ctx.ellipse(0, -1.05, 0.11, 0.1, 0, 0, 7); ctx.fill(); // hand
      ctx.fillStyle = trim; ctx.fillRect(-0.14, -0.54, 0.27, 0.08); // cuff band
    });
  }];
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

// ---- bound boy dressing: rope wraps + mouth gag (parented in scene) ----
export function ropeWrapPiece(w = 1.0) {
  const pts = rectPts(w, 0.34);
  const paint = (P) => {
    base(P, LC.rope, LC.ropeDark);
    P.draw((g) => {
      g.strokeStyle = P2.shade(LC.rope, -0.4); g.lineWidth = 0.045;
      for (let x = -w / 2 + 0.08; x < w / 2; x += 0.16) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 0.1, 0.34); g.stroke(); }
    });
  };
  return [pts, paint];
}
export function gagPiece(w = 0.4) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w * 0.42, 0.16], [0, 0.2], [-w * 0.42, 0.16]];
  const paint = (P) => {
    base(P, '#8a6a5a', '#63483a');
    P.draw((g) => { g.strokeStyle = P2.rgba('#3f2a20', 0.8); g.lineWidth = 0.03; g.beginPath(); g.moveTo(-w / 2, 0.08); g.lineTo(w / 2, 0.08); g.stroke(); });
  };
  return [pts, paint];
}

// ---- cage-lock story props ----
export function keyPiece(len = 1.15) {
  // bow ring at the origin (hand end), shaft + bit teeth at the far end (+y): with the scene's
  // keyPivot rz=PI the bit lands in the lock while the bow stays in Linh's hand.
  const pts = [];
  for (let i = 0; i <= 10; i++) { const a = Math.PI * (1.02 - i / 10 * 1.24); pts.push([Math.cos(a) * len * 0.18, len * 0.17 + Math.sin(a) * len * 0.18]); }
  pts.push([0.055, len * 0.32], [0.055, len * 0.62], [0.28, len * 0.66], [0.28, len * 0.82], [0.055, len * 0.86], [0.055, len]);
  pts.push([-0.055, len], [-0.055, len * 0.62], [-0.055, len * 0.32]);
  const paint = (P) => {
    base(P, LC.brass, '#9a6f28');
    P.draw((g) => {
      g.fillStyle = '#4a3410'; g.beginPath(); g.ellipse(0, len * 0.17, len * 0.095, len * 0.105, 0, 0, 7); g.fill(); // bow hole (printed dark)
      g.strokeStyle = '#7c5518'; g.lineWidth = 0.035; g.beginPath(); g.moveTo(-0.03, len * 0.35); g.lineTo(-0.03, len * 0.9); g.stroke();
      g.fillStyle = LC.brassPale; g.fillRect(0.02, len * 0.4, 0.035, len * 0.5);
    });
  };
  return [pts, paint];
}
export function keyBunchPiece(r = 0.34) {
  const pts = ell(0, r, r, r, 24);
  const paint = (P) => {
    P.gradient(LC.iron, LC.ironDark, 0.4); P.felt(0.5);
    P.draw((g) => {
      g.strokeStyle = LC.brass; g.lineWidth = r * 0.22;
      g.beginPath(); g.arc(0, r * 1.15, r * 0.42, 0, 7); g.stroke(); // hanging ring
      g.strokeStyle = LC.brassPale; g.lineWidth = r * 0.16;
      for (const [dx, a] of [[-0.4, 0.5], [0.05, 0.15], [0.45, -0.25]]) { // three dangling keys (lines + bit ticks)
        g.save(); g.translate(dx * r, r * 0.95); g.rotate(a);
        g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -r * 1.1); g.stroke();
        g.beginPath(); g.moveTo(0, -r * 0.95); g.lineTo(r * 0.35, -r * 0.95); g.stroke();
        g.beginPath(); g.arc(0, r * 0.12, r * 0.17, 0, 7); g.stroke();
        g.restore();
      }
    });
  };
  return [pts, paint];
}
export function lockPlatePiece(w = 0.72, h = 0.95) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    base(P, LC.iron, LC.ironDark);
    P.draw((g) => {
      g.fillStyle = LC.ironPale;
      for (const [dx, dy] of [[-w / 2 + 0.12, 0.12], [w / 2 - 0.12, 0.12], [-w / 2 + 0.12, h - 0.12], [w / 2 - 0.12, h - 0.12]]) { g.beginPath(); g.arc(dx, dy, 0.055, 0, 7); g.fill(); }
      g.fillStyle = '#171a1e'; g.beginPath(); g.ellipse(0, h * 0.58, 0.11, 0.14, 0, 0, 7); g.fill(); // keyhole
      g.fillRect(-0.045, h * 0.2, 0.09, h * 0.28);
      g.fillStyle = LC.brass; g.beginPath(); g.arc(0, h * 0.58, 0.045, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}
export function padlockBodyPiece(w = 0.52, h = 0.46) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w / 2, h * 0.8], [w * 0.3, h], [-w * 0.3, h], [-w / 2, h * 0.8]];
  const paint = (P) => {
    base(P, LC.brass, '#8a5f1e');
    P.draw((g) => {
      g.fillStyle = '#4a3410'; g.beginPath(); g.ellipse(0, h * 0.52, 0.07, 0.09, 0, 0, 7); g.fill();
      g.fillRect(-0.03, h * 0.22, 0.06, h * 0.24);
      g.fillStyle = LC.brassPale; g.fillRect(-w / 2 + 0.06, h * 0.86, w - 0.12, 0.05);
    });
  };
  return [pts, paint];
}
export function shacklePiece(r = 0.3) {
  const pts = [];
  for (let i = 0; i <= 12; i++) { const a = Math.PI * (1 - i / 12); pts.push([Math.cos(a) * r, Math.sin(a) * r]); }
  for (let i = 12; i >= 0; i--) { const a = Math.PI * (1 - i / 12); pts.push([Math.cos(a) * r * 0.55, Math.sin(a) * r * 0.55]); }
  const paint = (P) => { base(P, LC.iron, LC.ironDark); };
  return [pts, paint];
}
export function chainPiece(len = 2.4, w = 0.17) {
  const pts = rectPts(w, len);
  const paint = (P) => {
    base(P, LC.ironDark, '#2c3036');
    P.draw((g) => {
      g.strokeStyle = LC.ironPale; g.lineWidth = 0.045;
      for (let y = 0.14; y < len; y += 0.3) { g.beginPath(); g.ellipse(0, y, w * 0.34, 0.11, (Math.floor(y / 0.3) % 2 ? 0.4 : -0.4), 0, 7); g.stroke(); }
    });
  };
  return [pts, paint];
}
export function knifePiece(len = 1.3) {
  const pts = [[-0.06, 0], [0.06, 0], [0.05, len * 0.55], [0.16, len * 0.78], [0, len], [-0.13, len * 0.8], [-0.05, len * 0.55]];
  const paint = (P) => {
    base(P, '#cfd6e2', '#8d99ad');
    P.draw((g) => {
      g.fillStyle = '#5a3a1e'; g.fillRect(-0.09, -len * 0.22, 0.18, len * 0.26); // grip below blade base
      g.fillStyle = LC.brass; g.fillRect(-0.12, len * 0.5, 0.24, 0.06); // guard
      g.fillStyle = '#7d8898'; g.fillRect(0.015, len * 0.55, 0.045, len * 0.4); // blade spine shade
    });
  };
  return [pts, paint];
}

// ---- cart pieces ----
export function wheelPiece(r = 1.5) {
  const pts = ell(0, r, r, r, 30);
  const paint = (P) => {
    base(P, '#7a5636', '#54381f');
    P.draw((g) => {
      g.strokeStyle = '#2e1f10'; g.lineWidth = r * 0.17; g.beginPath(); g.arc(0, r, r * 0.9, 0, 7); g.stroke(); // iron-shod rim
      g.strokeStyle = '#c9b98f'; g.lineWidth = r * 0.05; g.beginPath(); g.arc(0, r, r * 0.97, 0, 7); g.stroke();
      g.strokeStyle = '#8a6238'; g.lineWidth = r * 0.13;
      for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; g.beginPath(); g.moveTo(0, r); g.lineTo(Math.cos(a) * r * 0.82, r + Math.sin(a) * r * 0.82); g.stroke(); }
      g.fillStyle = LC.brass; g.beginPath(); g.arc(0, r, r * 0.2, 0, 7); g.fill();
      g.fillStyle = '#3a2814'; g.beginPath(); g.arc(0, r, r * 0.09, 0, 7); g.fill();
      g.fillStyle = '#d9c9a0';
      for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; g.beginPath(); g.arc(Math.cos(a) * r * 0.9, r + Math.sin(a) * r * 0.9, r * 0.045, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: P2.shade('#7a5636', -0.4), alpha: 0.35, size: 0.05, density: 0.4 });
  };
  return [pts, paint];
}
export function plankPanelPiece(w = 6, h = 1.7) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    base(P, '#8a6238', '#5f3f20');
    P.draw((g) => {
      g.fillStyle = '#3a2412';
      for (let y = h * 0.25; y < h; y += h * 0.25) g.fillRect(-w / 2, y, w, 0.06); // plank seams
      g.fillStyle = P2.rgba('#e8d9b0', 0.5); g.fillRect(-w / 2, h - 0.08, w, 0.05);
      g.fillStyle = '#2e1c0c';
      for (const bx of [-w * 0.44, -w * 0.15, w * 0.15, w * 0.44]) for (const by of [h * 0.2, h * 0.8]) { g.beginPath(); g.arc(bx, by, 0.07, 0, 7); g.fill(); }
    });
    drumMedallion(P, 0, h * 0.52, Math.min(0.62, w * 0.1)); // Dong Son sun-star + bird ring on the cart side
  };
  return [pts, paint];
}
export function barPiece(h = 4) {
  const pts = rectPts(0.17, h);
  const paint = (P) => {
    base(P, LC.cageWood, LC.cageDark);
    P.draw((g) => {
      g.strokeStyle = P2.shade(LC.cageWood, -0.35); g.lineWidth = 0.04;
      g.beginPath(); g.moveTo(-0.03, 0.1); g.lineTo(-0.03, h - 0.1); g.stroke();
      g.fillStyle = '#c9b98f'; g.fillRect(-0.085, h * 0.3, 0.17, 0.09); g.fillRect(-0.085, h * 0.72, 0.17, 0.09); // lashing bands
    });
  };
  return [pts, paint];
}
export function tarpPiece(w = 5.6, h = 1.5) {
  const pts = [[-w / 2, h], [w / 2, h], [w / 2, 0]];
  const n = 7;
  for (let i = n; i >= 0; i--) pts.push([-w / 2 + i * w / n, (i % 2 ? 0.16 : 0) ]);
  const paint = (P) => {
    base(P, LC.tarp, LC.tarpDark);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#37341f', 0.75); g.lineWidth = 0.06;
      for (let x = -w / 2 + w / n / 2; x < w / 2; x += w / n) { g.beginPath(); g.moveTo(x, 0.1); g.lineTo(x + 0.15, h); g.stroke(); } // fold creases
      g.fillStyle = P2.rgba('#8a855f', 0.7); g.fillRect(-w * 0.32, h * 0.35, 0.9, 0.6); g.fillRect(w * 0.18, h * 0.55, 0.7, 0.5); // patches
      g.strokeStyle = '#2e2b18'; g.lineWidth = 0.05;
      for (let x = -w / 2 + 0.3; x < w / 2; x += 0.55) { g.beginPath(); g.arc(x, 0.12, 0.07, 0, 7); g.stroke(); } // rope eyelets
    });
    P.marks('hatch', { color: P2.shade(LC.tarp, -0.35), alpha: 0.35, size: 0.06, angle: 0.2 });
  };
  return [pts, paint];
}
// ---- money load ----
export function sackPiece(w = 1.6, h = 2.0) {
  const pts = [[-w * 0.32, 0], [w * 0.32, 0], [w * 0.5, h * 0.28], [w * 0.48, h * 0.6], [w * 0.3, h * 0.8], [w * 0.34, h * 0.9], [w * 0.13, h], [-w * 0.13, h], [-w * 0.34, h * 0.9], [-w * 0.3, h * 0.8], [-w * 0.48, h * 0.6], [-w * 0.5, h * 0.28]];
  const paint = (P) => {
    base(P, LC.sack, LC.sackDark);
    P.marks('hatch', { color: P2.shade(LC.sack, -0.4), alpha: 0.4, size: 0.05, angle: 0.3 });
    P.draw((g) => {
      g.fillStyle = '#4a3418'; g.fillRect(-w * 0.32, h * 0.82, w * 0.64, h * 0.07); // tied neck
      g.fillStyle = P2.rgba('#e8dcc2', 0.3); g.fillRect(-w * 0.24, h * 0.32, w * 0.48, h * 0.3); // soft pale patch
      g.fillStyle = C.bronzeDark; sunStar(g, 0, h * 0.47, w * 0.16, 14); // Dong Son stamp
      g.strokeStyle = C.bronzeDark; g.lineWidth = 0.04; g.beginPath(); g.arc(0, h * 0.47, w * 0.24, 0, 7); g.stroke();
      g.fillStyle = LC.moneyGold; // spilling coins print at the base
      for (let i = 0; i < 7; i++) { g.beginPath(); g.arc(-w * 0.3 + i * w * 0.1, h * 0.12 + (i % 2) * 0.06, 0.07, 0, 7); g.fill(); }
    });
  };
  return [pts, paint];
}
export function bundlePiece(w = 1.9, h = 0.95) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w / 2 - 0.08, h], [-w / 2 + 0.08, h]];
  const paint = (P) => {
    base(P, LC.moneyPaper, '#c9ae62');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#8a6d2a', 0.8); g.lineWidth = 0.045;
      for (let y = h * 0.2; y < h; y += h * 0.2) { g.beginPath(); g.moveTo(-w / 2, y); g.lineTo(w / 2, y); g.stroke(); } // stacked bills
      g.fillStyle = '#a83a2e'; g.fillRect(-0.14, 0, 0.28, h); // red binding band
      g.beginPath(); g.arc(w * 0.28, h * 0.55, 0.13, 0, 7); g.fill(); // seal stamp
      g.fillStyle = '#f2e7b2'; g.beginPath(); g.arc(w * 0.28, h * 0.55, 0.07, 0, 7); g.fill();
      g.fillStyle = '#6e5518'; sunStar(g, -w * 0.3, h * 0.5, 0.11, 14);
    });
  };
  return [pts, paint];
}
export function ingotPiece(s = 0.85) {
  const pts = [[-s, s * 0.42], [-s * 0.32, s * 0.88], [s * 0.32, s * 0.88], [s, s * 0.42], [s * 0.72, 0], [-s * 0.72, 0]];
  const paint = (P) => {
    base(P, LC.moneyGold, '#a87c24');
    P.draw((g) => {
      g.fillStyle = LC.moneyGold; g.beginPath(); g.ellipse(0, s * 0.78, s * 0.34, s * 0.16, 0, 0, 7); g.fill();
      g.strokeStyle = '#7c5518'; g.lineWidth = 0.05; g.beginPath(); g.ellipse(0, s * 0.78, s * 0.34, s * 0.16, 0, 0, 7); g.stroke();
      g.fillStyle = '#f2d98c'; g.beginPath(); g.ellipse(-s * 0.1, s * 0.82, s * 0.16, s * 0.07, -0.3, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}
export function ropeCoilPiece(r = 0.85) {
  const pts = [];
  for (let i = 0; i <= 26; i++) { const a = i / 26 * Math.PI * 2; pts.push([Math.cos(a) * r, Math.sin(a) * r]); }
  for (let i = 26; i >= 0; i--) { const a = i / 26 * Math.PI * 2, rr = Math.max(0.1, r * 0.55); pts.push([Math.cos(a) * rr, Math.sin(a) * rr]); }
  const paint = (P) => {
    base(P, LC.rope, LC.ropeDark);
    P.draw((g) => {
      g.strokeStyle = P2.shade(LC.rope, -0.42); g.lineWidth = 0.07;
      for (const rr of [0.95, 0.78, 0.62]) { g.beginPath(); g.arc(0, 0, r * rr, 0, 7); g.stroke(); }
    });
  };
  return [pts, paint];
}
// ---- forest dressing ----
export function bushPiece(w = 2.6, h = 1.5) {
  const pts = [[-w / 2, 0]];
  const n = 36;
  for (let i = 0; i <= n; i++) {
    const u = i / n, x = -w / 2 + u * w;
    const env = 0.1 + 0.9 * Math.pow(Math.max(0, Math.sin(Math.min(1, Math.max(0, u)) * Math.PI)), 0.75); // domed silhouette, sides taper to the ground
    const bump = 0.82 + 0.18 * Math.sin(u * Math.PI * 9 + 0.7) + 0.07 * Math.sin(u * Math.PI * 23);
    pts.push([x, h * env * bump]);
  }
  pts.push([w / 2, 0]);
  const paint = (P) => {
    base(P, '#65784c', '#3c552c');
    P.marks('tick', { color: P2.shade(LC.leaf, 0.4), alpha: 0.5, size: 0.09, angle: 0.8 });
    P.draw((g) => {
      g.strokeStyle = P2.rgba(LC.leafPale, 0.8); g.lineWidth = 0.06;
      for (let i = 0; i < 6; i++) { const bx = -w * 0.36 + i * w * 0.14, by = h * (0.45 + (i % 3) * 0.12); g.beginPath(); g.arc(bx, by, w * 0.07, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); } // leaf scallops
      g.fillStyle = '#e8d98a';
      for (const [dx, dy] of [[-0.3, 0.55], [0.05, 0.7], [0.32, 0.5], [-0.12, 0.38]]) { g.beginPath(); g.arc(dx * w, dy * h, 0.055, 0, 7); g.fill(); } // pale buds
    });
  };
  return [pts, paint];
}
export function bananaLeafPiece(len = 3.2, wid = 0.62) {
  const pts = [[0, 0], [wid * 0.55, len * 0.18], [wid * 0.5, len * 0.55], [wid * 0.18, len * 0.88], [0, len], [-wid * 0.18, len * 0.88], [-wid * 0.5, len * 0.55], [-wid * 0.55, len * 0.18]];
  const paint = (P) => {
    base(P, '#55763a', LC.leafDark);
    P.draw((g) => {
      g.strokeStyle = '#2c4420'; g.lineWidth = 0.06;
      g.beginPath(); g.moveTo(0, 0.06); g.lineTo(0, len * 0.96); g.stroke();
      g.lineWidth = 0.04;
      for (let y = len * 0.16; y < len * 0.9; y += len * 0.13) { g.beginPath(); g.moveTo(0, y); g.lineTo(wid * 0.42, y + len * 0.1); g.stroke(); g.beginPath(); g.moveTo(0, y); g.lineTo(-wid * 0.42, y + len * 0.1); g.stroke(); }
    });
  };
  return [pts, paint];
}
export function treeTrunkPiece(h = 7.5, w = 1.0) {
  const pts = trap(w, w * 0.45, 0, h);
  const paint = (P) => {
    base(P, '#5d4a34', '#3a2c1c');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#2c2012', 0.85); g.lineWidth = 0.08;
      for (const dx of [-0.28, -0.08, 0.14, 0.3]) { g.beginPath(); g.moveTo(dx * w, 0.1); g.quadraticCurveTo(dx * w * 1.3, h * 0.5, dx * w * 0.4, h * 0.95); g.stroke(); }
      g.fillStyle = P2.rgba(LC.leafPale, 0.55); // moss at the base
      for (const [dx, dy] of [[-0.3, 0.35], [0.18, 0.6], [-0.1, 0.9]]) { g.beginPath(); g.ellipse(dx * w, dy, 0.16, 0.1, 0.4, 0, 7); g.fill(); }
    });
    P.marks('hatch', { color: P2.shade('#5d4a34', -0.4), alpha: 0.4, size: 0.06, angle: 1.45 });
  };
  return [pts, paint];
}
export { bird };
