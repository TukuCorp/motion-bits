// Shot 09 local pieces (to be merged into shared/pieces.js later if worth sharing).
// Meeting Cuội under the moon: seated Cuội (new), Chị Hằng moon silhouette, paper
// lanterns, Làng Đa village house + Great Banyan canopy, bamboo/palm/bush dressing.
// Linh is NOT built here: scene.js imports canonical makeModernFigure from ../s04.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { ell, trap, rectPts, sunStar, bird } from '../../shared/pieces.js';

export const LC = {
  indigoNight: '#2a2f55', leafDeep: '#33491f', leafMid: '#4f6d3a', leafPale: '#7d9a5c',
  lanternGold: '#e8a83a', lanternPale: '#f7cf6a', lanternRed: '#b03024',
  cuoiTop: '#9c6f3e', cuoiBottom: '#664e34', sash: '#4a5fa8',
  thatch: '#8a6f42', houseWall: '#cbb086', houseWood: '#7a5636',
  silhouette: '#23234d', silhouetteLit: '#7d86c4', matGold: '#b9974e',
};
function base(P, c0, c1 = null) {
  P.gradient(c0, c1 || P2.shade(c0, -0.18), 0.35);
  P.felt(0.65);
  P.innerShade(P2.shade(c0, -0.55), { alpha: 0.3, blurPx: 7 });
}
function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0, px = 36, parent, back = 'mirror', name = '' } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: px, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.name = name; parent.add(m); return m;
}
export { cardMesh };

// ---- seated crossed-leg base (trouser shins crossing + feet), front card ----
export function crossedLegsPiece(col = '#4a5f8a', shoe = '#241a20', bare = false) {
  const pts = [[-1.02, 0], [-0.92, 0.3], [-0.55, 0.52], [-0.2, 0.62], [0.2, 0.62], [0.55, 0.52], [0.92, 0.3], [1.02, 0]];
  const paint = (P) => {
    base(P, col, P2.shade(col, -0.22));
    P.draw((g) => {
      // crossing shin bands
      g.fillStyle = P2.shade(col, 0.16);
      g.save(); g.beginPath(); g.moveTo(-1.0, 0.06); g.lineTo(-0.3, 0.58); g.lineTo(-0.05, 0.5); g.lineTo(-0.72, 0.02); g.closePath(); g.fill(); g.restore();
      g.fillStyle = P2.shade(col, -0.12);
      g.beginPath(); g.moveTo(1.0, 0.06); g.lineTo(0.3, 0.58); g.lineTo(0.05, 0.5); g.lineTo(0.72, 0.02); g.closePath(); g.fill();
      g.strokeStyle = P2.rgba('#1c1610', 0.55); g.lineWidth = 0.05;
      g.beginPath(); g.moveTo(-0.85, 0.2); g.lineTo(0.0, 0.52); g.moveTo(0.85, 0.2); g.lineTo(0.0, 0.52); g.stroke();
      // rolled trouser cuffs (pale turned-up bands) + bare shins to the feet
      for (const sx of [-1, 1]) {
        g.save(); g.translate(sx * 0.6, 0.24); g.rotate(sx * -0.55);
        g.fillStyle = '#e8dcc2'; g.fillRect(-0.24, -0.07, 0.48, 0.14);
        g.fillStyle = bare ? '#eec898' : P2.shade(col, 0.3); g.fillRect(-0.14, -0.3, 0.28, 0.24);
        g.restore();
      }
      // feet / shoes peeking at both ends
      for (const sx of [-1, 1]) {
        g.fillStyle = bare ? '#eec898' : shoe;
        g.beginPath(); g.ellipse(sx * 0.88, 0.1, 0.26, 0.11, sx * 0.35, 0, 7); g.fill();
        if (!bare) { g.fillStyle = P2.shade(shoe, 0.45); g.beginPath(); g.ellipse(sx * 0.8, 0.16, 0.12, 0.045, sx * 0.3, 0, 7); g.fill(); }
      }
      g.fillStyle = P2.rgba('#ffffff', 0.5);
      for (const dx of [-0.5, 0, 0.5]) { g.beginPath(); g.arc(dx, 0.3, 0.04, 0, 7); g.fill(); }
    });
    P.marks('tick', { color: P2.shade(col, -0.4), alpha: 0.4, size: 0.05, angle: 0.7 });
  };
  return [pts, paint];
}

// ---- Cuội: seated fairy-tale uncle, brown tunic + indigo sash, bun with headwrap ----
// Face printed on BOTH front and profile cards (never blank). Arms/head on pivots.
function cuoiFacePaint(skin) {
  return (P) => {
    P.gradient(skin, P2.shade(skin, -0.08), 0.3); P.felt(0.6);
    P.draw((g) => {
      g.strokeStyle = '#241a20'; g.lineWidth = 0.095;
      g.beginPath(); g.arc(-0.17, 0.57, 0.14, Math.PI * 1.12, Math.PI * 1.8); g.stroke(); // bold kind brows
      g.beginPath(); g.arc(0.17, 0.57, 0.14, Math.PI * 1.2, Math.PI * 1.88); g.stroke();
      for (const ex of [-0.17, 0.17]) { // big round eyes, pupils tipped toward his right (the pointing side)
        g.fillStyle = '#fffdf4'; g.beginPath(); g.ellipse(ex, 0.42, 0.1, 0.115, 0, 0, 7); g.fill();
        g.fillStyle = '#241a1e'; g.beginPath(); g.arc(ex + 0.03, 0.425, 0.05, 0, 7); g.fill();
        g.fillStyle = '#fffdf4'; g.beginPath(); g.arc(ex + 0.045, 0.45, 0.017, 0, 7); g.fill();
      }
      g.fillStyle = P2.shade(skin, -0.38); g.fillRect(-0.035, 0.28, 0.07, 0.13); // nose
      // wide kind grin: open smile shape with a teeth band
      g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, 0.19, 0.17, 0.11, 0, Math.PI * 0.08, Math.PI * 0.92); g.closePath(); g.fill();
      g.fillStyle = '#f4ead2'; g.fillRect(-0.14, 0.22, 0.28, 0.055);
      g.strokeStyle = '#7a2e22'; g.lineWidth = 0.055;
      g.beginPath(); g.arc(0, 0.26, 0.18, Math.PI * 1.12, Math.PI * 1.88); g.stroke();
      g.fillStyle = P2.rgba('#c47a52', 0.5);
      g.beginPath(); g.ellipse(-0.27, 0.26, 0.06, 0.045, 0.3, 0, 7); g.fill();
      g.beginPath(); g.ellipse(0.27, 0.26, 0.06, 0.045, -0.3, 0, 7); g.fill();
    });
  };
}
function cuoiProfileFacePaint(skin) {
  return (P) => {
    P.gradient(P2.shade(skin, -0.04), P2.shade(skin, -0.16), 0.3); P.felt(0.6);
    P.draw((g) => {
      g.fillStyle = '#241a20';
      g.beginPath(); g.ellipse(0.09, 0.5, 0.045, 0.06, 0, 0, 7); g.fill(); // profile eye
      g.strokeStyle = '#241a20'; g.lineWidth = 0.06;
      g.beginPath(); g.arc(0.09, 0.58, 0.1, Math.PI * 1.1, Math.PI * 1.8); g.stroke(); // brow
      g.strokeStyle = '#7a2e22';
      g.beginPath(); g.arc(0.1, 0.2, 0.08, Math.PI * 1.1, Math.PI * 1.8); g.stroke(); // smile
      g.fillStyle = '#241a20'; // long hair down the back of the profile card
      g.beginPath(); g.ellipse(-0.14, 0.42, 0.1, 0.34, 0.15, 0, 7); g.fill();
    });
  };
}
export function makeCuoiFigure(H, { seed = 1, scaleF = 1.2 } = {}) {
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const s = seed * 31 + 7;
  const skin = '#eec898', top = LC.cuoiTop, bottom = LC.cuoiBottom;
  // crossed-leg seated base (front + profile behind) at ground level
  cardMesh(H, crossedLegsPiece(bottom, '#33241a', true), s + 40, { z: 0.16, parent: body, name: 'cuoi crossed legs' });
  // hip-leg stubs angled back under the base (mostly hidden; shoes peek at back sides)
  const legs = [];
  for (const sx of [-1, 1]) {
    const hip = new H.THREE.Group(); hip.position.set(sx * 0.2, 0.62, -0.1); hip.rotation.x = 1.5; hip.rotation.z = sx * 0.04; body.add(hip);
    const legP = [trap(0.3, 0.36, 0, 0.62), (P) => { P.gradient(bottom, P2.shade(bottom, -0.15), 0.3); P.felt(0.6); }];
    cardMesh(H, legP, s + legs.length, { y: -0.62, parent: hip, name: 'cuoi leg stub' });
    legs.push(hip);
  }
  // hips / waist card
  const waist = [trap(0.94, 0.86, 0, 0.55), (P) => {
    P.gradient(bottom, P2.shade(bottom, -0.18), 0.3); P.felt(0.6);
    P.draw((ctx) => { ctx.fillStyle = LC.sash; ctx.fillRect(-0.44, 0.42, 0.88, 0.14); ctx.fillStyle = P2.shade(bottom, -0.35); ctx.fillRect(-0.04, 0.02, 0.08, 0.4); });
  }];
  cardMesh(H, waist, s + 33, { y: 0.48, z: 0.08, parent: body, name: 'cuoi waist' });
  // long tunic skirt (áo nâu hem) over the crossed legs
  const skirt = [trap(1.18, 0.96, 0, 0.66), (P) => {
    P.gradient(top, P2.shade(top, -0.22), 0.4); P.felt(0.65);
    P.draw((ctx) => {
      ctx.fillStyle = P2.shade(top, -0.32); ctx.fillRect(-0.56, 0.02, 1.12, 0.11); // hem band
      ctx.fillStyle = P2.shade(top, -0.38); ctx.fillRect(-0.04, 0.1, 0.08, 0.54); // centre seam
      ctx.fillStyle = LC.sash; ctx.fillRect(-0.3, 0.34, 0.6, 0.07);
    });
    P.marks('tick', { color: P2.shade(top, -0.35), alpha: 0.4, size: 0.05, angle: 1.2 });
  }];
  cardMesh(H, skirt, s + 35, { y: 0.34, z: 0.2, parent: body, name: 'cuoi tunic skirt' });
  // torso: brown tunic front + profile behind
  const torsoY = 0.95;
  const torsoFront = [trap(0.88, 1.0, 0, 1.22), (P) => {
    P.gradient(top, P2.shade(top, -0.2), 0.35); P.felt(0.65);
    P.draw((ctx) => {
      ctx.fillStyle = P2.shade(top, 0.3); // collar V
      ctx.beginPath(); ctx.moveTo(-0.22, 1.22); ctx.lineTo(0.22, 1.22); ctx.lineTo(0, 0.92); ctx.closePath(); ctx.fill();
      ctx.fillStyle = P2.shade(top, -0.35); ctx.fillRect(-0.045, 0.1, 0.09, 1.05); // seam
      ctx.fillStyle = LC.sash; ctx.fillRect(-0.46, 0.14, 0.92, 0.13); // sash band
      ctx.fillStyle = '#c9a45c'; ctx.fillRect(0.1, 0.14, 0.2, 0.13); // sash knot block
      ctx.fillStyle = P2.rgba('#f2e6c8', 0.85);
      for (const [dx, dy] of [[-0.28, 0.62], [0.3, 0.5], [-0.2, 0.34]]) { ctx.beginPath(); g_arc(ctx, dx, dy, 0.045); ctx.fill(); }
      function g_arc(c, x, y, r) { c.arc(x, y, r, 0, 7); }
    });
    P.marks('dot', { color: P2.shade(top, -0.4), alpha: 0.3, size: 0.04, density: 0.35 });
  }];
  cardMesh(H, torsoFront, s + 2, { y: torsoY, z: 0.1, parent: body, name: 'cuoi torso' });
  const torsoSide = [trap(0.54, 0.56, 0, 1.18), (P) => {
    P.gradient(P2.shade(top, -0.08), P2.shade(top, -0.25), 0.3); P.felt(0.6);
    P.draw((ctx) => { ctx.fillStyle = P2.shade(top, 0.22); ctx.fillRect(0.1, 0.5, 0.12, 0.5); ctx.fillStyle = LC.sash; ctx.fillRect(-0.27, 0.14, 0.54, 0.13); });
  }];
  cardMesh(H, torsoSide, s + 3, { y: torsoY + 0.02, z: -0.24, ry: -Math.PI / 2, parent: body, name: 'cuoi torso side' });
  // axe resting on his left shoulder (handle up behind the head, blade catching the light)
  {
    const axeG = new H.THREE.Group(); axeG.position.set(-0.46, 1.98, -0.3); axeG.rotation.set(-0.22, 0, 0.52); body.add(axeG);
    const handle = [ [[-0.065, 0], [0.065, 0], [0.05, 1.55], [-0.05, 1.55]], (P) => { P.gradient('#8a6238', '#5f3f20', 0.5); P.felt(0.6); P.draw((c) => { c.fillStyle = '#3a2814'; c.fillRect(-0.02, 0.15, 0.04, 1.25); }); } ];
    cardMesh(H, handle, s + 51, { parent: axeG, back: 'kraft', name: 'cuoi axe handle' });
    const blade = [ [[-0.06, 0], [0.52, -0.1], [0.64, 0.14], [0.5, 0.46], [-0.06, 0.4]], (P) => {
      P.gradient('#b9c2d4', '#7d8aa0', 0.5); P.felt(0.4);
      P.draw((c) => { c.fillStyle = '#eef2f8'; c.beginPath(); c.moveTo(0.52, -0.1); c.lineTo(0.64, 0.14); c.lineTo(0.5, 0.46); c.lineTo(0.42, 0.18); c.closePath(); c.fill(); c.fillStyle = '#54606e'; c.fillRect(-0.06, 0.1, 0.2, 0.18); });
    } ];
    cardMesh(H, blade, s + 52, { y: 1.12, parent: axeG, name: 'cuoi axe blade' });
  }
  // head group at neck (seated height: torso top ~2.17)
  const headG = new H.THREE.Group(); headG.position.set(0, 2.18, 0.02); body.add(headG);
  const hairPts = [[-0.46, -0.02], [-0.48, 0.5], [-0.34, 0.9], [0, 1.0], [0.34, 0.9], [0.48, 0.5], [0.46, -0.02], [0.3, -0.14], [0.3, 0.2], [-0.3, 0.2], [-0.3, -0.14]];
  const hairPiece = [hairPts, (P) => {
    base(P, '#241a20', '#120c12');
    P.draw((ctx) => { ctx.fillStyle = LC.sash; ctx.fillRect(-0.47, 0.62, 0.94, 0.17); ctx.fillStyle = '#c9a45c'; ctx.fillRect(-0.06, 0.62, 0.12, 0.17); }); // indigo headwrap band
    P.marks('hatch', { color: P2.shade('#241a20', 0.5), alpha: 0.4, size: 0.05, angle: 1.2 });
  }];
  cardMesh(H, hairPiece, s + 5, { z: -0.05, px: 84, parent: headG, name: 'cuoi hair back' });
  // khăn đóng: indigo wrapped turban over the crown, knot at the front-right
  const turban = [ell(0, 0.87, 0.45, 0.2, 24), (P) => {
    P.gradient('#54639e', '#34406e', 0.4); P.felt(0.6);
    P.draw((ctx) => {
      ctx.strokeStyle = P2.rgba('#c9d2ee', 0.7); ctx.lineWidth = 0.045;
      for (const off of [-0.28, -0.08, 0.12]) { ctx.beginPath(); ctx.moveTo(off, 0.64); ctx.quadraticCurveTo(off + 0.12, 0.82, off + 0.05, 1.0); ctx.stroke(); }
      ctx.fillStyle = '#6d7db5'; ctx.beginPath(); ctx.arc(0.3, 0.8, 0.11, 0, 7); ctx.fill();
      ctx.fillStyle = '#c9a45c'; ctx.beginPath(); ctx.arc(0.3, 0.8, 0.04, 0, 7); ctx.fill();
    });
    P.marks('dot', { color: P2.shade('#54639e', 0.3), alpha: 0.4, size: 0.04, density: 0.4 });
  }];
  cardMesh(H, turban, s + 15, { z: 0.17, px: 84, parent: headG, name: 'cuoi khan dong' });
  cardMesh(H, [ell(0, 0.42, 0.39, 0.43, 26), cuoiFacePaint(skin)], s + 6, { z: 0.12, px: 88, parent: headG, name: 'cuoi head' });
  cardMesh(H, [ell(0, 0.42, 0.25, 0.37, 24), cuoiProfileFacePaint(skin)], s + 7, { z: -0.28, ry: -Math.PI / 2, px: 88, parent: headG, name: 'cuoi head side' });
  const bun = [ell(0, 0.15, 0.16, 0.14, 16), (P) => { base(P, '#241a20', '#120c12'); }];
  cardMesh(H, bun, s + 9, { y: 0.92, z: 0.02, px: 84, parent: headG, name: 'cuoi bun' });
  // arms: long brown sleeve to wrist, skin hand (right hand prints a pointing finger)
  const armPiece = (pointing) => {
    const pts = [[-0.16, 0.14], [0.16, 0.14], [0.14, -0.52], [0.11, -1.02], [0.03, -1.1], [-0.06, -1.02], [-0.14, -0.52]];
    return [pts, (P) => {
      P.gradient(top, P2.shade(top, -0.18), 0.35); P.felt(0.6);
      P.draw((ctx) => {
        ctx.fillStyle = skin; ctx.beginPath(); ctx.ellipse(0, -1.03, 0.11, 0.1, 0, 0, 7); ctx.fill();
        ctx.fillStyle = P2.shade(top, -0.3); ctx.fillRect(-0.13, -0.54, 0.26, 0.08); // cuff
        if (pointing) { ctx.fillStyle = skin; ctx.fillRect(-0.035, -1.34, 0.07, 0.3); } // extended finger beyond hand
      });
    }];
  };
  const arms = [];
  for (const [sx, pointing] of [[-1, false], [1, true]]) {
    const sh = new H.THREE.Group(); sh.position.set(sx * 0.53, 2.06, 0.04); body.add(sh);
    cardMesh(H, armPiece(pointing), s + 12 + arms.length, { z: 0.09, parent: sh, name: pointing ? 'cuoi armR point' : 'cuoi armL' });
    cardMesh(H, armPiece(pointing), s + 22 + arms.length, { z: -0.14, ry: -Math.PI / 2, parent: sh, name: 'cuoi arm side' });
    arms.push(sh);
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, headG, armL: arms[0], armR: arms[1], legs };
  return g;
}

// ---- big silver moon disc (no glow core: layered craters + Đông Sơn bird ring) ----
export function moonSilverPiece(r = 6.2) {
  const pts = ell(0, r, r, r, 44);
  const paint = (P) => {
    P.gradient('#eef2f8', '#b4bed4', 0.45); P.felt(0.5);
    for (const [x, y, rr] of [[-0.32, 0.28, 0.15], [0.28, -0.18, 0.19], [0.04, 0.52, 0.1], [-0.52, -0.3, 0.12], [0.52, 0.38, 0.09], [-0.12, -0.48, 0.13]])
      P.layer((g) => { g.beginPath(); g.ellipse(x * r, r + y * r, rr * r, rr * r * 0.8, 0.4, 0, 7); g.fill(); }, '#a7b1c6', { lip: 0.8, rim: 0.3 });
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#8d99ad', 0.75); g.lineWidth = r * 0.022;
      g.beginPath(); g.arc(0, r, r * 0.82, 0, 7); g.stroke();
      g.fillStyle = P2.rgba('#8d99ad', 0.8);
      for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 + 0.3; bird(g, Math.cos(a) * r * 0.9, r + Math.sin(a) * r * 0.9, r * 0.055, a + 1.85); }
    });
  };
  return [pts, paint];
}

// ---- Linh seated dressing (canonical figure legs are posed back in scene.js) ----
export function linhSeatedBasePiece() { return crossedLegsPiece('#4a5f8a', '#241a20', false); }

// ---- Chị Hằng silhouette on the moon: flowing áo dài figure, dark on silver ----
export function hangSilhouettePiece(s = 1) {
  // outline y-up from ground: feet, flaring áo dài hem points, torso, head+bun, long hair back
  const pts = [
    [-0.32, 0], [-0.16, 0.02], [-0.1, 0.12], [-0.52, 0.55], [-0.62, 1.05], [-0.44, 1.5], [-0.5, 2.1],
    [-0.4, 2.62], [-0.52, 3.1], [-0.36, 3.42], [-0.2, 3.55], [-0.16, 3.78], [-0.3, 3.92], [-0.22, 4.14],
    [-0.05, 4.24], [0.16, 4.16], [0.14, 3.98], [0.28, 3.9], [0.24, 3.7], [0.38, 3.5], [0.62, 3.34],
    [0.55, 3.22], [0.4, 3.28], [0.34, 3.05], [0.44, 2.6], [0.58, 2.2], [0.72, 1.85], [0.66, 1.72],
    [0.52, 1.95], [0.48, 1.45], [0.6, 0.95], [0.52, 0.5], [0.22, 0.62], [0.14, 0.1], [0.3, 0],
  ].map(([x, y]) => [x * s, y * s]);
  const paint = (P) => {
    P.gradient(LC.silhouette, '#171736', 0.55); P.felt(0.4);
    P.draw((g) => {
      g.strokeStyle = P2.rgba(LC.silhouetteLit, 0.85); g.lineWidth = 0.05 * s;
      g.beginPath(); g.moveTo(-0.5 * s, 1.0 * s); g.quadraticCurveTo(-0.55 * s, 2.4 * s, -0.34 * s, 3.4 * s); g.stroke(); // moonlit front edge
      g.beginPath(); g.moveTo(-0.05 * s, 4.2 * s); g.arc(0.02 * s, 4.16 * s, 0.16 * s, Math.PI * 1.05, Math.PI * 1.85); g.stroke(); // bun rim
      g.fillStyle = P2.rgba(LC.silhouetteLit, 0.75);
      g.beginPath(); g.arc(0.12 * s, 4.02 * s, 0.035 * s, 0, 7); g.fill(); // her eye catches moonlight on the profile edge
    });
  };
  return [pts, paint];
}
export function rabbitSilhouettePiece(s = 1) {
  const pts = [[-0.42, 0], [-0.2, 0.06], [-0.26, 0.4], [-0.24, 0.68], [-0.3, 1.02], [-0.24, 1.3], [-0.14, 1.34], [-0.1, 1.0], [-0.02, 1.36], [0.08, 1.34], [0.06, 0.98], [0.18, 0.86], [0.3, 0.8], [0.34, 0.62], [0.24, 0.5], [0.34, 0.22], [0.3, 0.02], [0.12, 0.08], [0.05, 0.3], [-0.14, 0.3], [-0.2, 0.04]]
    .map(([x, y]) => [x * s, y * s]);
  const paint = (P) => {
    P.gradient(LC.silhouette, '#171736', 0.5); P.felt(0.4);
    P.draw((g) => { g.fillStyle = P2.rgba(LC.silhouetteLit, 0.8); g.beginPath(); g.arc(0.16 * s, 0.78 * s, 0.035 * s, 0, 7); g.fill(); });
  };
  return [pts, paint];
}

// ---- yellow paper lantern (hanging, village/moon-meeting palette) ----
export function paperLanternPiece(r = 0.55) {
  const pts = ell(0, r, r, r * 0.84, 26);
  const paint = (P) => {
    base(P, LC.lanternGold, '#c47f24');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#8a5510', 0.75); g.lineWidth = 0.05;
      for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(i * r * 0.27, r * 0.18); g.lineTo(i * r * 0.3, r * 1.82); g.stroke(); }
      g.fillStyle = LC.lanternRed; g.fillRect(-r * 0.42, r * 1.7, r * 0.84, 0.11); g.fillRect(-r * 0.42, r * 0.18, r * 0.84, 0.11);
      g.fillStyle = LC.lanternRed; sunStar(g, 0, r, r * 0.3, 14); // Đông Sơn star printed on the lantern
      g.strokeStyle = '#8a5510'; g.lineWidth = 0.045;
      for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(i * 0.11, r * 0.18); g.lineTo(i * 0.13, -0.1); g.stroke(); } // tassel threads
      g.fillStyle = P2.rgba('#fff3c0', 0.6); g.beginPath(); g.ellipse(0, r, r * 0.3, r * 0.24, 0, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}

// ---- Làng Đa village house: thatched tiers, warm lattice window, wooden door ----
export function villageHousePiece(w = 5, h = 3.4) {
  const roofY = h * 0.62;
  const pts = [[-w / 2, roofY * 0.92], [w / 2, roofY * 0.92], [w * 0.36, h], [-w * 0.36, h]];
  const body = rectPts(w * 0.86, roofY);
  const paint = (P) => {
    base(P, LC.houseWall, '#a8895e');
    P.draw((g) => {
      g.fillStyle = LC.houseWood; g.fillRect(-w * 0.36, 0, w * 0.72, roofY * 0.12); // door sill band
      g.fillStyle = '#54381f'; g.fillRect(-0.42, 0, 0.84, roofY * 0.78); // door
      g.fillStyle = LC.houseWood; g.fillRect(-0.5, roofY * 0.78, 1.0, 0.12);
      for (const wx of [-w * 0.3, w * 0.3]) { // warm windows
        g.fillStyle = '#f7cf6a'; g.fillRect(wx - 0.5, roofY * 0.42, 1.0, roofY * 0.34);
        g.strokeStyle = '#54381f'; g.lineWidth = 0.07; g.strokeRect(wx - 0.5, roofY * 0.42, 1.0, roofY * 0.34);
        g.beginPath(); g.moveTo(wx, roofY * 0.42); g.lineTo(wx, roofY * 0.76); g.moveTo(wx - 0.5, roofY * 0.59); g.lineTo(wx + 0.5, roofY * 0.59); g.stroke();
      }
      g.fillStyle = '#3d2a16';
      for (let x = -w * 0.4; x < w * 0.4; x += w * 0.16) g.fillRect(x, 0.08, 0.1, roofY * 0.5); // plank seams
    });
    P.marks('hatch', { color: P2.shade(LC.houseWall, -0.35), alpha: 0.35, size: 0.07, angle: 0.12 });
  };
  const roofPaint = (P) => {
    P.gradient(LC.thatch, '#66522f', 0.5); P.felt(0.85);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#46351c', 0.7); g.lineWidth = 0.07;
      for (let yy = roofY * 0.98; yy < h - 0.15; yy += 0.28) { g.beginPath(); g.moveTo(-w / 2 + (h - yy) * 1.2, yy); g.lineTo(w / 2 - (h - yy) * 1.2, yy); g.stroke(); }
      for (let x = -w * 0.44; x <= w * 0.44; x += 0.5) { g.beginPath(); g.moveTo(x, roofY * 0.95); g.lineTo(x * (h - 0.1) / (w * 0.36) * 0.36 * 2.4, h - 0.18); g.stroke(); }
    });
    P.marks('tick', { color: P2.shade(LC.thatch, 0.3), alpha: 0.4, size: 0.09, angle: 1.35 });
    P.layer((g) => { g.fillStyle = '#c9bd8a'; g.fillRect(-w * 0.37, h - 0.14, w * 0.74, 0.14); }, '#c9bd8a', { rim: 0.5 }); // pale ridge cap
  };
  return { body: [body, paint], roof: [pts.map(([x, y]) => [x, y + roofY * 0.12]), roofPaint] };
}

// ---- Great Banyan canopy: layered scalloped leaf tiers (card) ----
export function banyanCanopyPiece(w = 7, h = 3.2) {
  const pts = [[-w / 2, h * 0.18], [-w * 0.34, h * 0.5], [-w * 0.42, h * 0.66], [-w * 0.26, h * 0.72], [-w * 0.3, h * 0.9], [-w * 0.12, h * 0.86], [0, h], [w * 0.14, h * 0.88], [w * 0.3, h * 0.94], [w * 0.3, h * 0.72], [w * 0.44, h * 0.7], [w * 0.36, h * 0.52], [w * 0.5, h * 0.2], [w * 0.34, h * 0.06], [w * 0.1, h * 0.16], [-w * 0.12, h * 0.04], [-w * 0.32, h * 0.14]];
  const paint = (P) => {
    base(P, '#3c552c', '#26381c');
    P.marks('tick', { color: P2.shade('#4f6d3a', 0.35), alpha: 0.5, size: 0.1, angle: 0.8 });
    P.layer((g) => { g.beginPath(); g.ellipse(-w * 0.18, h * 0.62, w * 0.2, h * 0.18, 0.3, 0, 7); g.fill(); }, '#4f6d3a', { rim: 0.5, lip: 0.6 });
    P.layer((g) => { g.beginPath(); g.ellipse(w * 0.2, h * 0.7, w * 0.17, h * 0.15, -0.3, 0, 7); g.fill(); }, P2.shade('#4f6d3a', 0.18), { rim: 0.5, lip: 0.6 });
    P.draw((g) => {
      g.fillStyle = '#7d9a5c';
      for (const [lx, ly] of [[-0.4, 0.4], [-0.15, 0.3], [0.12, 0.45], [0.38, 0.35], [0, 0.66], [-0.28, 0.78], [0.28, 0.8]]) { g.beginPath(); g.ellipse(lx * w * 0.9, ly * h, 0.14, 0.07, lx * 2, 0, 7); g.fill(); }
      g.strokeStyle = P2.rgba('#c9bd8a', 0.65); g.lineWidth = 0.05; // hanging aerial-root hints
      for (const ax of [-0.32, -0.08, 0.18, 0.4]) { g.beginPath(); g.moveTo(ax * w, h * 0.22); g.lineTo(ax * w + 0.06, h * 0.02); g.stroke(); }
    });
  };
  return [pts, paint];
}
export function banyanTrunkPiece(w = 1.6, h = 4.2) {
  const pts = [[-w * 0.5, 0], [-w * 0.3, 0], [-w * 0.16, h * 0.55], [-w * 0.28, h], [w * 0.28, h], [w * 0.16, h * 0.55], [w * 0.3, 0], [w * 0.5, 0], [w * 0.34, h * 0.3], [-w * 0.34, h * 0.3]];
  const paint = (P) => {
    base(P, '#6e5136', '#46301c');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#33241a', 0.7); g.lineWidth = 0.07;
      for (const bx of [-0.3, -0.1, 0.12, 0.3]) { g.beginPath(); g.moveTo(bx * w, 0.1); g.quadraticCurveTo(bx * w * 1.4, h * 0.5, bx * w * 0.7, h * 0.98); g.stroke(); }
      g.fillStyle = P2.rgba('#c9bd8a', 0.6); g.fillRect(-0.05, 0.2, 0.1, h * 0.7);
    });
    P.marks('dot', { color: P2.shade('#6e5136', -0.4), alpha: 0.4, size: 0.06, density: 0.5 });
  };
  return [pts, paint];
}

// ---- broadleaf bush / fern clump cards ----
export function bushPiece(w = 2.4, h = 1.5) {
  const pts = [[-w / 2, 0], [-w * 0.46, h * 0.4], [-w * 0.3, h * 0.62], [-w * 0.34, h * 0.85], [-w * 0.14, h * 0.78], [0, h], [w * 0.16, h * 0.8], [w * 0.34, h * 0.88], [w * 0.32, h * 0.6], [w * 0.48, h * 0.42], [w / 2, 0]];
  const paint = (P) => {
    base(P, LC.leafMid, LC.leafDeep);
    P.marks('tick', { color: P2.shade(LC.leafMid, 0.35), alpha: 0.5, size: 0.09, angle: 0.7 });
    P.layer((g) => { g.beginPath(); g.ellipse(-w * 0.18, h * 0.62, w * 0.16, h * 0.2, 0.4, 0, 7); g.fill(); }, LC.leafPale, { lip: 0.6 });
    P.draw((g) => {
      g.fillStyle = P2.rgba('#a8c480', 0.85);
      for (const [lx, ly] of [[-0.36, 0.5], [-0.1, 0.72], [0.18, 0.55], [0.38, 0.68], [0.02, 0.38], [-0.44, 0.3], [0.44, 0.32]]) { g.beginPath(); g.ellipse(lx * w, ly * h, w * 0.07, h * 0.09, lx * 3, 0, 7); g.fill(); }
      g.fillStyle = '#e8dcc2';
      for (const [lx, ly] of [[-0.24, 0.6], [0.26, 0.42], [0.05, 0.8]]) { g.beginPath(); g.arc(lx * w, ly * h, 0.055, 0, 7); g.fill(); } // pale night flowers
    });
  };
  return [pts, paint];
}
export function fernPiece(w = 2.2, h = 1.6) {
  const fronds = [];
  for (let i = 0; i <= 10; i++) { const a = (i / 10 - 0.5) * 2.2, len = h * (1 - Math.abs(i / 10 - 0.5) * 0.9); fronds.push([Math.sin(a) * len * 0.55, Math.cos(a) * len]); }
  const pts = [[-w / 2, 0], ...fronds.slice().reverse(), [w / 2, 0]];
  const paint = (P) => {
    base(P, '#425e30', LC.leafDeep);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#223316', 0.8); g.lineWidth = 0.04;
      for (const [fx, fy] of fronds) { g.beginPath(); g.moveTo(0, 0.05); g.quadraticCurveTo(fx * 0.5, fy * 0.6, fx, fy); g.stroke(); }
      g.fillStyle = P2.rgba('#8aa86a', 0.8);
      for (const [fx, fy] of fronds) { g.beginPath(); g.ellipse(fx, fy, 0.07, 0.05, fx, 0, 7); g.fill(); }
    });
    P.marks('tick', { color: P2.shade('#425e30', 0.35), alpha: 0.45, size: 0.07, angle: 0.9 });
  };
  return [pts, paint];
}
export function mushroomPiece(s = 0.5) {
  const pts = [[-s * 0.5, s * 0.9], [s * 0.5, s * 0.9], [s * 0.34, s * 1.25], [0, s * 1.45], [-s * 0.34, s * 1.25]];
  const paint = (P) => {
    base(P, '#d9c9a0', '#a8895e');
    P.layer((g) => { g.beginPath(); g.moveTo(-s * 0.5, s * 0.9); g.lineTo(s * 0.5, s * 0.9); g.lineTo(s * 0.2, s * 0.55); g.lineTo(-s * 0.2, s * 0.55); g.closePath(); g.fill(); }, '#8a6f42', { lip: 0.5 });
    P.draw((g) => { g.fillStyle = '#f2e6c2'; for (const dx of [-0.24, 0, 0.24]) { g.beginPath(); g.arc(dx * s, s * 1.08, 0.06 * s, 0, 7); g.fill(); } });
  };
  return [pts, paint];
}
// wooden finger signpost (arrow board, no text) printed with a Đông Sơn star
export function signpostPiece(h = 2.6) {
  const post = [rectPts(0.22, h), (P) => { base(P, LC.houseWood, '#46301c'); P.draw((g) => { g.fillStyle = '#33241a'; g.fillRect(-0.05, 0.2, 0.1, h - 0.4); }); }];
  const boardPts = [[-0.55, 0], [0.85, 0], [1.25, 0.32], [0.85, 0.64], [-0.55, 0.64]];
  const board = [boardPts, (P) => {
    base(P, '#8a6238', '#5f3f20');
    P.draw((g) => { g.fillStyle = '#e8c476'; sunStar(g, -0.25, 0.32, 0.2, 14); g.strokeStyle = 'rgba(58,36,18,0.8)'; g.lineWidth = 0.05; g.beginPath(); g.moveTo(0.1, 0.32); g.lineTo(0.95, 0.32); g.stroke(); });
  }];
  return { post, board };
}
// ---- banana leaf: one broad drooping blade with midrib and tear lines ----
export function bananaLeafPiece(len = 3.2, wid = 1.15) {
  const pts = [[0, 0], [wid * 0.32, len * 0.3], [wid * 0.5, len * 0.62], [wid * 0.18, len * 0.92], [0, len], [-wid * 0.18, len * 0.92], [-wid * 0.5, len * 0.62], [-wid * 0.32, len * 0.3]];
  const paint = (P) => {
    base(P, '#5d7d42', '#3c552c');
    P.draw((g) => {
      g.strokeStyle = '#33491f'; g.lineWidth = 0.06;
      g.beginPath(); g.moveTo(0, 0.05); g.lineTo(0, len * 0.97); g.stroke();
      g.lineWidth = 0.035;
      for (let yy = len * 0.18; yy < len * 0.9; yy += len * 0.16) {
        g.beginPath(); g.moveTo(0, yy); g.lineTo(wid * 0.4, yy + len * 0.1); g.stroke();
        g.beginPath(); g.moveTo(0, yy); g.lineTo(-wid * 0.4, yy + len * 0.1); g.stroke();
      }
      g.fillStyle = P2.rgba('#a8c480', 0.7); g.beginPath(); g.ellipse(wid * 0.18, len * 0.55, wid * 0.09, len * 0.07, 0.6, 0, 7); g.fill();
    });
    P.marks('tick', { color: P2.shade('#5d7d42', 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  return [pts, paint];
}
// ---- tall grass tuft: five arching blades on one card ----
export function tallGrassPiece(w = 2.2, h = 2.4) {
  const blades = [[-0.85, 0.55], [-0.45, 0.85], [0, 1.0], [0.45, 0.85], [0.85, 0.55]];
  const pts = [[-w / 2, 0], ...blades.map(([bx, by]) => [bx * w * 0.5, by * h * 0.92]), [w / 2, 0]];
  const paint = (P) => {
    base(P, '#6d8a4a', '#415c2c');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#2c421e', 0.85); g.lineWidth = 0.05;
      for (const [bx, by] of blades) { g.beginPath(); g.moveTo(0, 0.02); g.quadraticCurveTo(bx * w * 0.3, by * h * 0.55, bx * w * 0.5, by * h * 0.92); g.stroke(); }
      g.fillStyle = '#c9bd8a';
      for (const [bx, by] of blades) { g.beginPath(); g.ellipse(bx * w * 0.5, by * h * 0.94, 0.045, 0.09, bx, 0, 7); g.fill(); } // seed heads
      g.fillStyle = P2.rgba('#b9d29a', 0.8);
      for (const [bx, by] of [[-0.4, 0.5], [0.15, 0.65], [0.55, 0.45]]) { g.beginPath(); g.ellipse(bx * w * 0.5, by * h, 0.08, 0.05, bx * 2, 0, 7); g.fill(); }
    });
    P.marks('tick', { color: P2.shade('#6d8a4a', 0.35), alpha: 0.5, size: 0.08, angle: 0.9 });
  };
  return [pts, paint];
}
// ---- rice-straw stack (đống rơm): conical haystack with banded straw courses ----
export function strawStackPiece(w = 2.6, h = 3.0) {
  const pts = [[-w / 2, 0], [-w * 0.38, h * 0.45], [-w * 0.16, h * 0.8], [0, h], [w * 0.16, h * 0.8], [w * 0.38, h * 0.45], [w / 2, 0]];
  const paint = (P) => {
    base(P, '#c8a75e', '#9a7a34');
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#7d5c28', 0.8); g.lineWidth = 0.06;
      for (const yy of [0.35, 0.75, 1.15, 1.55, 1.95, 2.35]) { const k = yy / h; g.beginPath(); g.moveTo(-w / 2 * (1 - k * 0.55), yy * (h / 3)); g.quadraticCurveTo(0, yy * (h / 3) + 0.08, w / 2 * (1 - k * 0.55), yy * (h / 3)); g.stroke(); }
      g.strokeStyle = P2.rgba('#8a6a34', 0.65); g.lineWidth = 0.04;
      for (let i = 0; i < 26; i++) { const x = -w * 0.44 + (i % 13) * w * 0.073, y0 = 0.15 + Math.floor(i / 13) * h * 0.42; g.beginPath(); g.moveTo(x, y0); g.lineTo(x + 0.06, y0 + h * 0.3); g.stroke(); }
      g.fillStyle = '#e8d9ae'; g.beginPath(); g.ellipse(0, h * 0.98, 0.16, 0.1, 0, 0, 7); g.fill(); // top knot
    });
    P.marks('tick', { color: P2.shade('#c8a75e', 0.3), alpha: 0.5, size: 0.09, angle: 1.3 });
  };
  return [pts, paint];
}
// ---- small earthen wayside shrine (miếu đất): stepped base, arched niche, tiled roof ----
export function shrinePiece(w = 2.0, h = 2.3) {
  const bodyH = h * 0.62;
  const body = rectPts(w * 0.78, bodyH, h * 0.18);
  const roof = [[-w / 2, bodyH + h * 0.18], [w / 2, bodyH + h * 0.18], [w * 0.34, h], [-w * 0.34, h]];
  const paint = (P) => {
    base(P, '#b3a284', '#8a7a5c');
    P.draw((g) => {
      g.fillStyle = '#6e5c46'; g.fillRect(-w * 0.39, h * 0.18, w * 0.78, 0.14); // base step band
      g.fillStyle = '#2c2118'; // arched niche
      g.beginPath(); g.moveTo(-w * 0.17, h * 0.3); g.lineTo(w * 0.17, h * 0.3); g.lineTo(w * 0.17, h * 0.52); g.quadraticCurveTo(0, h * 0.66, -w * 0.17, h * 0.52); g.closePath(); g.fill();
      g.fillStyle = '#e8c476'; g.beginPath(); g.ellipse(0, h * 0.42, 0.09, 0.13, 0, 0, 7); g.fill(); // tiny deity glow-blob
      g.fillStyle = '#f7cf6a'; g.beginPath(); g.arc(0, h * 0.5, 0.045, 0, 7); g.fill();
      g.strokeStyle = '#7a3b26'; g.lineWidth = 0.06;
      g.beginPath(); g.moveTo(-w * 0.22, h * 0.28); g.lineTo(w * 0.22, h * 0.28); g.stroke();
      g.fillStyle = '#b03024';
      for (const dx of [-0.09, 0, 0.09]) { g.beginPath(); g.arc(dx * w * 0.5, h * 0.24, 0.03, 0, 7); g.fill(); } // incense dots
    });
    P.marks('dot', { color: P2.shade('#b3a284', -0.35), alpha: 0.4, size: 0.05, density: 0.45 });
  };
  const roofPaint = (P) => {
    P.gradient('#a85a3e', '#7a3b26', 0.45); P.felt(0.7);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#5e2a18', 0.75); g.lineWidth = 0.06;
      for (let yy = bodyH + h * 0.24; yy < h - 0.1; yy += 0.24) { const k = (yy - bodyH) / (h * 0.38); g.beginPath(); g.moveTo(-w / 2 + k * w * 0.16, yy); g.lineTo(w / 2 - k * w * 0.16, yy); g.stroke(); }
      g.fillStyle = '#e8c476'; g.beginPath(); g.arc(0, h - 0.05, 0.09, 0, 7); g.fill(); // finial knob
      g.fillStyle = P2.rgba('#e8d9ae', 0.8); g.fillRect(-w * 0.35, bodyH + h * 0.17, w * 0.7, 0.08);
    });
    P.marks('tick', { color: P2.shade('#a85a3e', 0.3), alpha: 0.4, size: 0.07, angle: 1.4 });
  };
  return { body: [body, paint], roof: [roof, roofPaint] };
}
export { bird };
