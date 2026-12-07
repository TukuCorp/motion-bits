// Shot 02 local pieces — Grandmother's Mosquito-Net Tale (interior pieces not in shared/).
// Seated T-cross figures (front card + profile wholly behind), net panels, oil lamp, fan,
// Đông Hồ-style tale panels, incense smoke wisps, interior wall, night window, pillow/basket/chest.
// Face drawing follows shared/pieces.js conventions (crown arc PI*0.14..0.86; eyes y~0.2, mouth y~-0.12
// in head-card shape units) so faces read the same way as shot 1 figures.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { C, ell, trap, rectPts, sunStar, bird } from '../../shared/pieces.js';

const PROFILE = -Math.PI / 2;
function cardMesh(H, piece, seed, { x = 0, y = 0, z = 0, ry = 0, rx = 0, parent, back = 'mirror', name = '' } = {}) {
  const m = makeCard(piece[0], { paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035, pxPerUnit: 84, seed, back, folds: [] });
  m.position.set(x, y, z); m.rotation.set(rx, ry, 0); m.name = name; if (parent) parent.add(m); return m;
}
export { cardMesh };

// ---------- mosquito net panels: pale card, fine woven grid, gathered top, scalloped hem ----------
export function netPanelPiece(w = 5, h = 4.6, tone = '#e9ead9') {
  // proper rectangle outline: up the left side, across the top, down the right, scalloped hem back along the bottom
  const pts = [[-w / 2, h * 0.12], [-w / 2, h], [w / 2, h], [w / 2, h * 0.12]];
  const n = Math.max(5, Math.round(w / 0.55));
  for (let i = n; i >= 0; i--) pts.push([-w / 2 + w * i / n, h * 0.12 + (i % 2 ? -0.16 : 0.02)]);
  const paint = (P) => {
    P.gradient(tone, P2.shade(tone, -0.16), 0.35); P.felt(0.5);
    P.draw((g) => {
      // woven grid (bold enough to read as netting at distance)
      g.strokeStyle = P2.rgba('#7d8778', 0.62); g.lineWidth = 0.042;
      for (let x = -w / 2 + 0.18; x < w / 2; x += 0.3) { g.beginPath(); g.moveTo(x, h * 0.14); g.lineTo(x, h * 0.99); g.stroke(); }
      for (let y = h * 0.22; y < h; y += 0.3) { g.beginPath(); g.moveTo(-w / 2 + 0.04, y); g.lineTo(w / 2 - 0.04, y); g.stroke(); }
      g.strokeStyle = P2.rgba('#9aa58e', 0.35); g.lineWidth = 0.03;
      for (let x = -w / 2; x < w / 2; x += 0.6) { g.beginPath(); g.moveTo(x, h * 0.14); g.lineTo(x + h * 0.3, h * 0.99); g.stroke(); }
      // gathered top folds
      for (let x = -w / 2; x < w / 2; x += 0.42) { g.fillStyle = P2.rgba('#7d8778', 0.28); g.fillRect(x, h * 0.86, 0.14, h * 0.14); g.fillStyle = P2.rgba('#ffffff', 0.35); g.fillRect(x + 0.2, h * 0.86, 0.1, h * 0.14); }
      // hem band + scallop shadow row
      g.fillStyle = P2.rgba('#a9b09c', 0.75); g.fillRect(-w / 2, h * 0.12, w, h * 0.07);
      g.fillStyle = P2.rgba('#eef0e2', 0.9);
      for (let x = -w / 2 + 0.28; x < w / 2; x += 0.56) { g.beginPath(); g.arc(x, h * 0.115, 0.15, 0, 7); g.fill(); }
      // tied bundle shading at corners
      g.fillStyle = P2.rgba('#6d7a68', 0.4); g.fillRect(-w / 2, h * 0.3, 0.16, h * 0.5); g.fillRect(w / 2 - 0.16, h * 0.3, 0.16, h * 0.5);
    });
    P.layer((g) => { g.fillStyle = P2.rgba('#c3cbb6', 0.8); g.fillRect(-w / 2, h * 0.84, w, h * 0.16); }, '#a9b09c', { rim: 0.4 }); // top gathered band as a cut layer
  };
  return [pts, paint];
}
// a gathered bundle of net bunched at a post / in a hand
export function netBundlePiece(h = 1.5) {
  const pts = [[-0.17, 0], [-0.2, h * 0.35], [-0.14, h * 0.75], [-0.04, h * 0.97], [0.1, h], [0.19, h * 0.78], [0.21, h * 0.4], [0.17, 0]];
  const paint = (P) => {
    P.gradient('#e6e8d4', '#b9c0aa', 0.4); P.felt(0.5);
    P.draw((g) => { g.strokeStyle = P2.rgba('#8f978c', 0.55); g.lineWidth = 0.035; for (let i = -1; i < 3; i++) { g.beginPath(); g.moveTo(i * 0.11, 0.05); g.lineTo(i * 0.11 + 0.06, h - 0.15); g.stroke(); } g.fillStyle = '#7a5636'; g.fillRect(-0.2, h * 0.52, 0.42, 0.12); });
  };
  return [pts, paint];
}

// ---------- figures: seated grandmother / little Linh ----------
// Head-card faces (shared conventions): crown arc PI*0.14..0.86, brows y0.36, eyes y0.2, nose 0.03..0.16, mouth y-0.12.
function grandmaFace(P) {
  P.gradient('#eec39b', '#dfae80', 0.3); P.felt(0.6);
  P.draw((g) => {
    // grey hair over the crown (strong bands so it reads against skin)
    g.strokeStyle = '#8f8a7e'; g.lineWidth = 0.24; g.beginPath(); g.ellipse(0, 0.42, 0.33, 0.37, 0, Math.PI * 0.16, Math.PI * 0.84); g.stroke();
    g.strokeStyle = '#b5b0a6'; g.lineWidth = 0.12; g.beginPath(); g.ellipse(0, 0.45, 0.3, 0.34, 0, Math.PI * 0.2, Math.PI * 0.8); g.stroke();
    g.strokeStyle = '#8f8a7e'; g.lineWidth = 0.07;
    for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(sx * 0.32, 0.45); g.quadraticCurveTo(sx * 0.36, 0.3, sx * 0.31, 0.16); g.stroke(); } // side wisps
    // gentle telling eyes: thin grey-brown brows, slim half-closed eyes under lid arcs
    for (const sx of [-1, 1]) {
      g.save(); g.translate(sx * 0.17, 0.37); g.rotate(sx * -0.1); g.fillStyle = '#6d5a4a'; g.fillRect(-0.1, -0.018, 0.2, 0.038); g.restore();
      g.fillStyle = C.ink; g.beginPath(); g.ellipse(sx * 0.17, 0.2, 0.062, 0.026, 0, 0, 7); g.fill(); // slim half-closed eye
      g.strokeStyle = P2.rgba('#7a4a2c', 0.85); g.lineWidth = 0.04; g.beginPath(); g.arc(sx * 0.17, 0.23, 0.09, Math.PI * 1.08, Math.PI * 1.92); g.stroke(); // lid arc
      // crow's feet + cheek smile lines
      g.lineWidth = 0.03; g.strokeStyle = P2.rgba('#a5713f', 0.7);
      g.beginPath(); g.moveTo(sx * 0.27, 0.22); g.lineTo(sx * 0.34, 0.18); g.moveTo(sx * 0.27, 0.15); g.lineTo(sx * 0.34, 0.15); g.stroke();
    }
    // forehead wrinkles
    g.strokeStyle = P2.rgba('#a5713f', 0.65); g.lineWidth = 0.032;
    for (const wy of [0.44, 0.5]) { g.beginPath(); g.moveTo(-0.16, wy); g.quadraticCurveTo(0, wy - 0.045, 0.16, wy); g.stroke(); }
    g.fillStyle = P2.shade('#eec39b', -0.35); g.fillRect(-0.03, 0.02, 0.06, 0.14); // nose
    // mouth mid-tale: small open oval with lip line
    g.fillStyle = '#8a3a26'; g.beginPath(); g.ellipse(0, -0.12, 0.088, 0.072, 0, 0, 7); g.fill();
    g.strokeStyle = '#6d2c1c'; g.lineWidth = 0.035; g.beginPath(); g.moveTo(-0.1, -0.1); g.quadraticCurveTo(0, -0.045, 0.1, -0.1); g.stroke();
    // chin wrinkle + nasolabial folds
    g.strokeStyle = P2.rgba('#a5713f', 0.6); g.lineWidth = 0.03;
    g.beginPath(); g.moveTo(-0.09, -0.24); g.quadraticCurveTo(0, -0.27, 0.09, -0.24); g.stroke();
    g.beginPath(); g.moveTo(-0.14, -0.02); g.quadraticCurveTo(-0.17, -0.12, -0.12, -0.19); g.moveTo(0.14, -0.02); g.quadraticCurveTo(0.17, -0.12, 0.12, -0.19); g.stroke();
    // rosy aged cheeks
    g.fillStyle = P2.rgba('#d98a68', 0.4); g.beginPath(); g.ellipse(-0.24, 0.02, 0.09, 0.07, 0.3, 0, 7); g.fill(); g.beginPath(); g.ellipse(0.24, 0.02, 0.09, 0.07, -0.3, 0, 7); g.fill();
  });
}
function linhFace(P) {
  P.gradient('#f6dcb4', '#eec79e', 0.3); P.felt(0.6);
  P.draw((g) => {
    // big round eyes looking up-left toward grandmother (pupils high, glints)
    for (const sx of [-1, 1]) {
      g.fillStyle = '#fbf6ea'; g.beginPath(); g.ellipse(sx * 0.17, 0.21, 0.085, 0.105, 0, 0, 7); g.fill();
      g.fillStyle = C.ink; g.beginPath(); g.ellipse(sx * 0.17 - 0.028, 0.245, 0.05, 0.065, 0, 0, 7); g.fill();
      g.fillStyle = '#fffdf4'; g.beginPath(); g.arc(sx * 0.17 - 0.045, 0.27, 0.02, 0, 7); g.fill();
      // raised questioning brows
      g.save(); g.translate(sx * 0.17, 0.37); g.rotate(sx * 0.28); g.fillStyle = '#3a2418'; g.fillRect(-0.1, -0.028, 0.2, 0.055); g.restore();
    }
    g.fillStyle = P2.shade('#f6dcb4', -0.35); g.fillRect(-0.028, 0.03, 0.055, 0.12);
    // mouth open in an O — the question forming
    g.fillStyle = '#8a2e22'; g.beginPath(); g.ellipse(0, -0.11, 0.085, 0.105, 0, 0, 7); g.fill();
    g.fillStyle = '#c65a4a'; g.beginPath(); g.ellipse(0, -0.145, 0.048, 0.042, 0, 0, 7); g.fill();
    // rosy cheeks
    g.fillStyle = P2.rgba('#e88a72', 0.5); g.beginPath(); g.ellipse(-0.25, 0.0, 0.095, 0.07, 0.3, 0, 7); g.fill(); g.beginPath(); g.ellipse(0.25, 0.0, 0.095, 0.07, -0.3, 0, 7); g.fill();
  });
}
function torsoPaintLocal(col, colDark, kind) {
  return (P) => {
    P.gradient(col, colDark, 0.35); P.felt(0.65);
    P.draw((g) => {
      g.fillStyle = P2.shade(col, -0.28); g.fillRect(-0.045, 0.08, 0.09, 0.62); // button placket shade
      if (kind === 'linh') { // plain 2000s Hanoi cotton đồ bộ top: round neckline band (no wrap V), centre placket buttons, small checks
        g.fillStyle = '#faf3e0'; g.beginPath(); g.ellipse(0, 0.63, 0.18, 0.085, 0, 0, 7); g.fill();
        g.fillStyle = P2.shade(col, -0.12); g.beginPath(); g.ellipse(0, 0.655, 0.115, 0.055, 0, 0, 7); g.fill();
        g.strokeStyle = P2.rgba('#93a8bd', 0.45); g.lineWidth = 0.032;
        for (let x = -0.36; x <= 0.37; x += 0.15) { g.beginPath(); g.moveTo(x, 0.02); g.lineTo(x, 0.6); g.stroke(); }
        for (let y = 0.08; y <= 0.58; y += 0.15) { g.beginPath(); g.moveTo(-0.38, y); g.lineTo(0.38, y); g.stroke(); }
      }
      else { g.strokeStyle = '#9a8a6a'; g.lineWidth = 0.055; g.beginPath(); g.moveTo(-0.12, 0.68); g.lineTo(0, 0.47); g.lineTo(0.12, 0.68); g.stroke(); } // bà ba neckline trim
      g.fillStyle = kind === 'linh' ? '#8a6a4a' : '#2e2018';
      for (let y = 0.14; y < 0.56; y += 0.12) { g.beginPath(); g.arc(0, y, 0.026, 0, 7); g.fill(); }
      if (kind === 'linh') { /* checks drawn above */ }
      else { // bà ba: subtle pale dot sprigs
        g.fillStyle = P2.rgba('#cbb98f', 0.5);
        for (const [fx, fy] of [[-0.22, 0.48], [0.24, 0.36], [-0.2, 0.18], [0.18, 0.14]]) { g.beginPath(); g.arc(fx, fy, 0.035, 0, 7); g.fill(); }
      }
    });
    P.marks('dot', { color: P2.shade(col, -0.35), alpha: 0.3, size: 0.04, density: 0.35 });
  };
}
function skirtPaintLocal(col, colDark, kind) {
  return (P) => {
    P.gradient(col, colDark, 0.35); P.felt(0.65);
    P.draw((g) => {
      g.strokeStyle = P2.rgba(P2.shade(col, -0.4), 0.55); g.lineWidth = 0.045;
      for (const fx of [-0.3, -0.12, 0.08, 0.28]) { g.beginPath(); g.moveTo(fx, 0.85); g.quadraticCurveTo(fx * 1.15, 0.4, fx * 1.3, 0.06); g.stroke(); }
      if (kind === 'linh') { // seated trousers: centre seam + knee creases (not a skirt/dress)
        g.strokeStyle = P2.rgba(P2.shade(col, -0.45), 0.7); g.lineWidth = 0.055;
        g.beginPath(); g.moveTo(0, 0.52); g.lineTo(0, 0.1); g.stroke();
        g.lineWidth = 0.04;
        for (const sx of [-1, 1]) { g.beginPath(); g.arc(sx * 0.27, 0.38, 0.2, sx < 0 ? Math.PI * 1.15 : Math.PI * 1.3, sx < 0 ? Math.PI * 1.85 : Math.PI * 2.0); g.stroke(); }
        g.fillStyle = '#7d9ab2'; g.fillRect(-0.62, 0.02, 1.24, 0.13); // trouser cuff band (width covers this card's wider base; clipped to outline)
        g.fillStyle = P2.rgba('#faf3e0', 0.85); for (let x = -0.52; x < 0.55; x += 0.22) { g.beginPath(); g.arc(x, 0.085, 0.026, 0, 7); g.fill(); }
      } else {
        g.fillStyle = '#2e3a5c'; g.fillRect(-0.62, 0.02, 1.24, 0.1); // grandma: indigo trouser hem showing under the tunic
      }
    });
  };
}
// Seated figure on a base at y=0 (built height grandma ~2.8, linh ~2.25; scale in scene).
export function makeSeatedFigure(H, { kind = 'linh', seed = 1, scaleF = 1 } = {}) {
  const isG = kind === 'grandma';
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const skin = isG ? '#eec39b' : '#f6dcb4';
  const col = isG ? '#4a3a2c' : '#efe3c2', colDark = isG ? '#33261d' : '#d9c9a4'; // Linh: plain light-cream cotton top
  const skirtCol = isG ? col : '#a9bfd2', skirtDark = isG ? colDark : '#87a3ba'; // Linh: pale blue-grey trousers
  const s = seed * 31 + 5;
  // skirt (grandma) / seated trousers (Linh) — front card + profile behind
  const skirtW = isG ? [1.5, 0.92, 1.02] : [1.18, 0.74, 0.8];
  cardMesh(H, [trap(skirtW[0], skirtW[1], 0, skirtW[2]), skirtPaintLocal(skirtCol, skirtDark, kind)], s + 2, { y: 0.02, z: 0.08, parent: body, name: `${kind} lower` });
  cardMesh(H, [trap(skirtW[0] * 0.55, skirtW[1] * 0.6, 0, skirtW[2] * 0.95), skirtPaintLocal(P2.shade(skirtCol, -0.08), P2.shade(skirtDark, -0.1), kind)], s + 3, { y: 0.02, z: -0.24, ry: PROFILE, parent: body, name: `${kind} lower side` });
  if (!isG) { // Linh's bare feet peeking at the trouser cuffs (indoors on the mat)
    const foot = [ell(0, 0.09, 0.14, 0.09, 14), (P) => { P.gradient('#f6dcb4', '#e3ba8e', 0.4); P.draw((gg) => { gg.strokeStyle = P2.rgba('#a5713f', 0.75); gg.lineWidth = 0.028; for (const tx of [-0.055, 0.01, 0.07]) { gg.beginPath(); gg.moveTo(tx, 0.16); gg.lineTo(tx + 0.012, 0.07); gg.stroke(); } }); }];
    cardMesh(H, foot, s + 30, { x: -0.3, y: 0.0, z: 0.3, parent: body, name: 'linh foot L' });
    cardMesh(H, foot, s + 31, { x: 0.32, y: 0.0, z: 0.28, parent: body, name: 'linh foot R' });
  } else { // grandma's dark trouser cuffs + slipper tips under the hem
    const cuff = [rectPts(0.3, 0.22), (P) => { P.gradient('#2e3a5c', '#1f2942', 0.4); P.felt(0.6); }];
    cardMesh(H, cuff, s + 30, { x: -0.34, y: 0.0, z: 0.22, parent: body, name: 'grandma cuff L' });
    cardMesh(H, cuff, s + 31, { x: 0.36, y: 0.0, z: 0.2, parent: body, name: 'grandma cuff R' });
  }
  // torso
  const torsoY = isG ? 0.95 : 0.72, torsoH = isG ? 0.8 : 0.62;
  const tw = isG ? [0.98, 0.8] : [0.78, 0.66];
  cardMesh(H, [trap(tw[0], tw[1], 0, torsoH), torsoPaintLocal(col, colDark, kind)], s + 4, { y: torsoY, z: 0.09, parent: body, name: `${kind} torso` });
  cardMesh(H, [trap(0.52, 0.5, 0, torsoH * 0.95), (P) => { P.gradient(P2.shade(col, -0.08), P2.shade(colDark, -0.08), 0.3); P.felt(0.6); P.draw((gg) => { gg.fillStyle = P2.shade(col, 0.22); gg.fillRect(0.06, 0.15, 0.11, torsoH * 0.55); }); }], s + 5, { y: torsoY + 0.02, z: -0.25, ry: PROFILE, parent: body, name: `${kind} torso side` });
  // head group
  const headG = new H.THREE.Group(); headG.position.set(0, torsoY + torsoH - 0.04, 0.03); body.add(headG);
  const headRx = isG ? 0.4 : 0.43, headRy = isG ? 0.44 : 0.46;
  cardMesh(H, [ell(0, 0.42, headRx, headRy, 26), isG ? grandmaFace : linhFace], s + 6, { z: 0.11, parent: headG, name: `${kind} head` });
  cardMesh(H, [ell(0, 0.42, headRx * 0.38, headRy * 0.8, 24), (P) => { P.gradient(P2.shade(skin, -0.12), P2.shade(skin, -0.26), 0.3); P.felt(0.6); P.draw((gg) => { gg.strokeStyle = isG ? '#8f8a7e' : '#2a1a20'; gg.lineWidth = isG ? 0.14 : 0.18; gg.beginPath(); gg.ellipse(0, 0.42, headRx * 0.25, headRy * 0.52, 0, Math.PI * 0.3, Math.PI * 0.95); gg.stroke(); }); }], s + 7, { z: -0.36, ry: PROFILE, parent: headG, name: `${kind} head side` }); // small plain profile, wholly behind the face card
  if (isG) { // grey bun (front + profile) with dark tie
    const bun = [ell(0, 0.15, 0.19, 0.16, 18), (P) => { P.gradient('#c6c1b6', '#9d978c', 0.4); P.felt(0.7); P.draw((gg) => { gg.fillStyle = '#4a3a2c'; gg.fillRect(-0.19, -0.02, 0.38, 0.09); gg.strokeStyle = P2.rgba('#7d7668', 0.7); gg.lineWidth = 0.03; gg.beginPath(); gg.arc(0, 0.15, 0.1, 0.4, 5.4); gg.stroke(); }); }];
    cardMesh(H, bun, s + 8, { y: 0.82, z: 0.08, parent: headG, name: 'grandma bun' });
    cardMesh(H, bun, s + 9, { y: 0.82, z: -0.16, ry: PROFILE, parent: headG, name: 'grandma bun side' });
  } else { // plain short bob (2000s Hanoi schoolchild): cap + hair behind the cheeks, NO locks in front, NO ornament
    const bobPaint = (P) => { P.gradient('#3a2630', '#221420', 0.4); P.felt(0.6); P.draw((gg) => { gg.strokeStyle = P2.rgba('#6d4a5a', 0.55); gg.lineWidth = 0.04; for (const ly of [0.5, 0.6, 0.7]) { gg.beginPath(); gg.moveTo(-0.4, ly); gg.quadraticCurveTo(0, ly + 0.1, 0.4, ly); gg.stroke(); } }); };
    cardMesh(H, [ell(0, 0.64, 0.46, 0.34, 24), bobPaint], s + 8, { z: 0.17, parent: headG, name: 'linh bob' });
    const sideHair = [ell(0, 0.4, 0.13, 0.3, 16), bobPaint];
    cardMesh(H, sideHair, s + 11, { x: -0.4, y: 0.02, z: 0.02, parent: headG, name: 'linh bob side L' }); // behind the face card: bob sides, not front locks
    cardMesh(H, sideHair, s + 12, { x: 0.4, y: 0.02, z: 0.02, parent: headG, name: 'linh bob side R' });
  }
  // arms on shoulder pivots (shapes hang -y from pivot)
  const sleeveW = isG ? 0.3 : 0.24;
  const armPiece = (isProfile) => [[[-sleeveW / 2, 0.16], [sleeveW / 2, 0.16], [sleeveW * 0.44, -0.52], [0.13, -0.9], [0.05, -1.0], [-0.07, -0.92], [-sleeveW * 0.44, -0.52]], (P) => {
    P.gradient(col, colDark, 0.35); P.felt(0.6);
    P.draw((gg) => { if (!isProfile) { gg.fillStyle = skin; gg.beginPath(); gg.ellipse(0, -0.94, isG ? 0.1 : 0.11, 0.095, 0, 0, 7); gg.fill(); if (isG) { gg.strokeStyle = P2.rgba('#8a5a3a', 0.7); gg.lineWidth = 0.03; gg.beginPath(); gg.moveTo(-0.05, -0.88); gg.lineTo(-0.02, -1.0); gg.stroke(); } } gg.fillStyle = isG ? '#d9c9a4' : '#9db4c8'; gg.fillRect(-sleeveW * 0.5, -0.6, sleeveW, 0.09); });
  }];
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new H.THREE.Group(); sh.position.set(sx * (isG ? 0.46 : 0.4), torsoY + torsoH - 0.14, 0.05); body.add(sh);
    cardMesh(H, armPiece(false), s + 14 + arms.length, { z: 0.08, parent: sh, name: `${kind} arm` });
    cardMesh(H, armPiece(true), s + 24 + arms.length, { z: -0.15, ry: PROFILE, parent: sh, name: `${kind} arm side` }); // profile arm carries no hand (avoid forked double hands)
    arms.push(sh);
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, headG, armL: arms[0], armR: arms[1] };
  return g;
}

// ---------- brass oil lamp (đèn dầu) stand card; flame added in scene ----------
export function oilLampPiece(h = 1.15) {
  const pts = [[-0.42, 0], [0.42, 0], [0.3, 0.16], [0.09, 0.34], [0.07, h * 0.55], [0.2, h * 0.66], [0.34, h * 0.8], [0.3, h * 0.92], [0.12, h], [-0.12, h], [-0.3, h * 0.92], [-0.34, h * 0.8], [-0.2, h * 0.66], [-0.07, h * 0.55], [-0.09, 0.34], [-0.3, 0.16]];
  const paint = (P) => {
    P.gradient(C.bronzePale, C.bronzeDark, 0.45); P.felt(0.5);
    P.draw((g) => {
      g.fillStyle = '#3d2c14'; g.fillRect(-0.3, 0.02, 0.6, 0.1);
      g.fillStyle = C.bronzeDark; g.fillRect(-0.07, h * 0.3, 0.14, h * 0.3);
      g.fillStyle = '#2a1c10'; g.fillRect(-0.3, h * 0.9, 0.6, 0.07); // oil dish rim shadow under flame card
      g.fillStyle = P2.rgba('#ffe9a8', 0.85); g.beginPath(); g.ellipse(0, h * 0.94, 0.13, 0.045, 0, 0, 7); g.fill();
      g.fillStyle = C.bronze; for (const dx of [-0.26, 0.26]) { g.beginPath(); g.arc(dx, h * 0.72, 0.05, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: P2.shade(C.bronze, -0.4), alpha: 0.4, size: 0.04, density: 0.35 });
  };
  return [pts, paint];
}

// ---------- palm-leaf fan (quạt mo cau) ----------
export function fanPiece(w = 0.85, h = 1.35) {
  const pts = [[0, 0], [w * 0.42, h * 0.18], [w * 0.5, h * 0.55], [w * 0.3, h * 0.88], [0, h], [-w * 0.3, h * 0.88], [-w * 0.5, h * 0.55], [-w * 0.42, h * 0.18]];
  const paint = (P) => {
    P.gradient('#c9b078', '#8f7a4a', 0.4); P.felt(0.8);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#6d5b34', 0.65); g.lineWidth = 0.035;
      for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(0, 0.06); g.quadraticCurveTo(i * w * 0.1, h * 0.5, i * w * 0.13, h * 0.92); g.stroke(); }
      g.strokeStyle = P2.rgba('#e5d3a0', 0.7); g.lineWidth = 0.03;
      for (const ly of [0.3, 0.55, 0.8]) { g.beginPath(); g.moveTo(-w * 0.42, h * ly); g.quadraticCurveTo(0, h * (ly + 0.07), w * 0.42, h * ly); g.stroke(); }
      g.fillStyle = '#7a5636'; g.fillRect(-0.06, -0.22, 0.12, 0.3); // handle below base
    });
    P.marks('tick', { color: P2.shade('#a98c58', -0.3), alpha: 0.4, size: 0.07, angle: 0.6 });
  };
  return [pts, paint];
}

// ---------- Đông Hồ-style tale pictures (flat bold pictograms, no text) ----------
export function talePanelPiece(kind = 'citadel', w = 2.6, h = 3.2) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient('#efe3c2', '#dcc491', 0.35); P.felt(0.7);
    P.draw((g) => {
      // border: red band with cream dots + inner frame
      g.fillStyle = '#a83a2e'; g.fillRect(-w / 2, h - 0.34, w, 0.34); g.fillRect(-w / 2, 0, w, 0.18);
      g.fillStyle = '#efe3c2'; for (let x = -w / 2 + 0.22; x < w / 2; x += 0.34) { g.beginPath(); g.arc(x, h - 0.17, 0.055, 0, 7); g.fill(); }
      g.strokeStyle = '#54401f'; g.lineWidth = 0.05; g.strokeRect(-w / 2 + 0.16, 0.3, w - 0.32, h - 0.8);
      const cx = 0, top = h * 0.78;
      if (kind === 'citadel') { // Cổ Loa serpentine ramparts around a sun-star drum
        g.strokeStyle = '#6d7a52'; g.lineWidth = 0.17; g.lineCap = 'round';
        for (const [r, y0] of [[0.55, 0.7], [0.78, 0.55], [1.0, 0.42]]) { g.beginPath(); g.arc(cx, y0 + r * 0.5, r, Math.PI * 0.12, Math.PI * 1.6); g.stroke(); }
        g.fillStyle = '#54401f'; for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2 + 0.2; g.beginPath(); g.arc(cx + Math.cos(a) * 0.9, 0.95 + Math.sin(a) * 0.9, 0.045, 0, 7); g.fill(); }
        g.fillStyle = '#9c7a3a'; g.beginPath(); g.arc(cx, top - 0.15, 0.34, 0, 7); g.fill();
        g.fillStyle = '#d9a441'; sunStar(g, cx, top - 0.15, 0.24, 14);
        g.fillStyle = '#54401f'; for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + 0.4; bird(g, cx + Math.cos(a) * 0.52, top - 0.15 + Math.sin(a) * 0.52, 0.1, a + 1.85); }
        g.fillStyle = '#3f6d4e'; g.beginPath(); g.moveTo(-w / 2 + 0.3, 0.55); g.lineTo(-w / 2 + 0.55, 1.15); g.lineTo(-w / 2 + 0.85, 0.55); g.closePath(); g.fill(); g.fillRect(-w / 2 + 0.53, 0.62, 0.09, 0.5);
        g.beginPath(); g.moveTo(w / 2 - 0.85, 0.55); g.lineTo(w / 2 - 0.55, 1.15); g.lineTo(w / 2 - 0.3, 0.55); g.closePath(); g.fill(); g.fillRect(w / 2 - 0.59, 0.62, 0.09, 0.5);
      } else if (kind === 'feather') { // white goose-feather trail: floating feathers over a path of dots
        g.strokeStyle = '#8a6a3e'; g.lineWidth = 0.07; g.setLineDash([0.14, 0.16]); g.beginPath(); g.moveTo(-w / 2 + 0.45, 0.6); g.quadraticCurveTo(0, 1.5, w / 2 - 0.45, 0.75); g.stroke(); g.setLineDash([]);
        for (const [fx, fy, fa, fs] of [[-0.65, 2.15, -0.5, 0.5], [0.15, 2.5, 0.3, 0.62], [0.75, 1.95, 0.9, 0.45], [-0.2, 1.65, -0.9, 0.4]]) {
          g.save(); g.translate(fx, fy); g.rotate(fa); g.scale(fs, fs);
          g.fillStyle = '#f7f2e2'; g.beginPath(); g.ellipse(0, 0.3, 0.17, 0.42, 0, 0, 7); g.fill();
          g.strokeStyle = '#b8a888'; g.lineWidth = 0.05; g.beginPath(); g.moveTo(0, -0.08); g.lineTo(0, 0.68); g.moveTo(0, 0.15); g.lineTo(-0.12, 0.3); g.moveTo(0, 0.15); g.lineTo(0.12, 0.3); g.moveTo(0, 0.38); g.lineTo(-0.13, 0.52); g.moveTo(0, 0.38); g.lineTo(0.13, 0.52); g.stroke();
          g.restore();
        }
        g.fillStyle = '#a83a2e'; g.beginPath(); g.ellipse(cx, 0.72, 0.16, 0.1, 0, 0, 7); g.fill(); // small heart-red seal dot at path end
      } else { // pearl: oyster shells + pearl over sea waves (blood-to-pearl tale)
        g.fillStyle = '#3f6d7a'; for (let r2 = 0; r2 < 3; r2++) { g.beginPath(); for (let x = -w / 2 + 0.25; x <= w / 2 - 0.25; x += 0.18) { const y = 0.62 + r2 * 0.28 + Math.sin(x * 6 + r2 * 2) * 0.07; (x === -w / 2 + 0.25) ? g.moveTo(x, y) : g.lineTo(x, y); } g.lineTo(w / 2 - 0.25, 0.5); g.lineTo(-w / 2 + 0.25, 0.5); g.closePath(); g.fill(); }
        g.fillStyle = '#8a7a68';
        g.save(); g.translate(cx - 0.35, 1.5); g.rotate(0.35); g.beginPath(); g.ellipse(0, 0, 0.62, 0.3, 0, Math.PI, 0); g.fill(); g.restore();
        g.save(); g.translate(cx - 0.35, 1.62); g.rotate(0.35); g.beginPath(); g.ellipse(0, 0, 0.55, 0.24, 0, 0, Math.PI); g.fill(); g.restore();
        g.fillStyle = '#f4ead2'; g.beginPath(); g.arc(cx - 0.28, 1.72, 0.24, 0, 7); g.fill();
        g.fillStyle = '#c9a45c'; g.beginPath(); g.arc(cx - 0.28, 1.72, 0.09, 0, 7); g.fill();
        sunStar(g, cx + 0.62, 2.45, 0.24, 12); // sun mark instead of text
        g.strokeStyle = '#a83a2e'; g.lineWidth = 0.05; g.beginPath(); g.arc(cx + 0.62, 2.45, 0.36, 0, 7); g.stroke();
      }
    });
    if (kind === 'pearl') P.layer((g) => { g.beginPath(); g.arc(-0.28, 1.72, 0.26, 0, 7); }, C.moon, { lip: 0.7, rim: 0.3 });
    P.marks('dot', { color: P2.shade('#dcc491', -0.3), alpha: 0.35, size: 0.04, density: 0.4 });
  };
  return [pts, paint];
}

// ---------- incense smoke wisp (pale paper curl, animated in scene) ----------
export function smokeWispPiece(r = 0.5) {
  const pts = [];
  for (let i = 0; i <= 26; i++) { const a = i / 26 * Math.PI * 1.85, rr = r * (1 - i / 26 * 0.7); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.92 + r]); }
  for (let i = 26; i >= 0; i--) { const a = i / 26 * Math.PI * 1.85, rr = Math.max(0.1, r * (1 - i / 26 * 0.7) - r * 0.36); pts.push([Math.cos(a) * rr, Math.sin(a) * rr * 0.92 + r]); }
  const paint = (P) => {
    P.gradient('#ddd6c4', '#a89f8c', 0.6); P.felt(0.4);
    P.draw((g) => { g.strokeStyle = P2.rgba('#f2ecdc', 0.6); g.lineWidth = r * 0.08; g.beginPath(); g.arc(0, r, r * 0.48, 0.4, 5.0); g.stroke(); });
  };
  return [pts, paint];
}

// ---------- interior plaster wall with wood beam + Đông Sơn medallion frieze (window hole via popup holes) ----------
export function interiorWallPiece(w = 30, h = 10) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient('#cbb493', '#a98f68', 0.35); P.felt(0.8);
    P.draw((g) => {
      // timber posts + beams
      g.fillStyle = '#6d4a2c';
      for (let x = -w / 2 + 0.4; x < w / 2; x += (w - 0.8) / Math.max(2, Math.round(w / 7))) g.fillRect(x, 0, 0.42, h);
      g.fillRect(-w / 2, h * 0.8, w, 0.5); g.fillRect(-w / 2, h * 0.3, w, 0.34);
      // wainscot boards low
      g.fillStyle = '#7a5636'; g.fillRect(-w / 2, 0, w, h * 0.22);
      g.fillStyle = '#54381f'; for (let x = -w / 2 + 0.5; x < w / 2; x += 1.1) g.fillRect(x, 0, 0.08, h * 0.22);
      g.fillStyle = '#c9a45c'; g.fillRect(-w / 2, h * 0.22, w, 0.12);
      // frieze band with sun-stars between beams
      g.fillStyle = '#7a4a3a'; g.fillRect(-w / 2, h * 0.62, w, 0.62);
      g.fillStyle = '#d9a441'; const n = Math.round(w / 2.2);
      for (let i = 0; i < n; i++) { const x = -w / 2 + (i + 0.5) * w / n; sunStar(g, x, h * 0.62 + 0.31, 0.24, 12); g.strokeStyle = '#efe3c2'; g.lineWidth = 0.04; g.beginPath(); g.arc(x, h * 0.62 + 0.31, 0.32, 0, 7); g.stroke(); }
    });
    P.marks('dot', { color: P2.shade('#cbb493', -0.3), alpha: 0.35, size: 0.05, density: 0.45 });
    P.marks('tick', { color: P2.shade('#a98f68', -0.25), alpha: 0.3, size: 0.09, angle: 0.8 });
  };
  return [pts, paint];
}
// night seen through the window: deep blue, big moon, bamboo silhouettes, stars
export function nightWindowPiece(w = 9, h = 7) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient('#26356a', '#141c3c', 0.4); P.felt(0.45);
    P.draw((g) => {
      g.fillStyle = '#e9edf4'; g.beginPath(); g.arc(w * 0.28, h * 0.72, 1.05, 0, 7); g.fill();
      g.fillStyle = P2.rgba('#c3c9d8', 0.8); for (const [x, y, r] of [[0.18, 0.62, 0.2], [0.34, 0.8, 0.15], [0.24, 0.84, 0.11]]) { g.beginPath(); g.arc(x * w, y * h, r, 0, 7); g.fill(); }
      g.fillStyle = '#f7eec8'; for (let i = 0; i < 46; i++) { const x = -w / 2 + ((i * 37) % 100) / 100 * w, y = h * 0.45 + ((i * 53) % 100) / 100 * h * 0.52; g.fillRect(x, y, 0.07, 0.07); }
      // bamboo clump silhouettes right
      g.strokeStyle = '#101a14'; g.lineCap = 'round';
      for (const bx of [w * 0.34, w * 0.4, w * 0.46]) { g.lineWidth = 0.22; g.beginPath(); g.moveTo(bx, -0.2); g.quadraticCurveTo(bx - 0.3, h * 0.55, bx - 0.55, h + 0.1); g.stroke(); }
      g.fillStyle = '#1c2f22';
      for (const [lx, ly, la] of [[0.3, 0.82, -0.6], [0.38, 0.7, 0.4], [0.44, 0.9, -0.9], [0.48, 0.62, 0.7], [0.36, 0.52, -0.3]]) { g.save(); g.translate(lx * w, ly * h); g.rotate(la); g.beginPath(); g.ellipse(0.55, 0, 0.62, 0.13, 0, 0, 7); g.fill(); g.restore(); }
      // hill silhouette bottom
      g.fillStyle = '#0e1a24'; g.beginPath(); g.moveTo(-w / 2, 0); g.lineTo(-w / 2, h * 0.16); g.quadraticCurveTo(0, h * 0.34, w / 2, h * 0.12); g.lineTo(w / 2, 0); g.closePath(); g.fill();
    });
  };
  return [pts, paint];
}

// ---------- pillow with embroidered flower + seam ----------
export function pillowPiece(w = 1.7, h = 1.05) {
  const pts = [[-w / 2, h * 0.18], [-w * 0.42, h * 0.82], [-w * 0.2, h], [w * 0.2, h], [w * 0.42, h * 0.82], [w / 2, h * 0.18], [w * 0.4, 0], [-w * 0.4, 0]];
  const paint = (P) => {
    P.gradient('#e8d9b8', '#c9b088', 0.35); P.felt(0.75);
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#9a7a52', 0.6); g.lineWidth = 0.045; g.strokeRect(-w * 0.36, h * 0.16, w * 0.72, h * 0.66);
      g.fillStyle = '#b83a4e'; for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; g.beginPath(); g.arc(Math.cos(a) * 0.2, h * 0.5 + Math.sin(a) * 0.16, 0.075, 0, 7); g.fill(); }
      g.fillStyle = '#e9b13c'; g.beginPath(); g.arc(0, h * 0.5, 0.08, 0, 7); g.fill();
      g.strokeStyle = P2.rgba('#7d9a6a', 0.7); g.lineWidth = 0.04; g.beginPath(); g.moveTo(0, h * 0.5); g.lineTo(0.28, h * 0.34); g.moveTo(0, h * 0.5); g.lineTo(-0.24, h * 0.66); g.stroke();
    });
    P.marks('dot', { color: P2.shade('#d9c49a', -0.25), alpha: 0.4, size: 0.045, density: 0.4 });
  };
  return [pts, paint];
}
// ---------- woven laundry basket with folded cloth ----------
export function basketPiece(w = 1.6, h = 1.25) {
  const pts = trap(w * 0.72, w, 0, h);
  const paint = (P) => {
    P.gradient('#a98c58', '#7d683e', 0.4); P.felt(0.8);
    P.draw((g) => {
      g.fillStyle = '#6d5b34'; for (let y = 0.16; y < h; y += 0.26) g.fillRect(-w / 2 + 0.06, y, w - 0.12, 0.07);
      g.fillStyle = P2.rgba('#c9b078', 0.7); for (let x = -w * 0.38; x < w * 0.4; x += 0.24) for (let y = 0.3; y < h - 0.1; y += 0.52) g.fillRect(x, y, 0.1, 0.2);
      g.fillStyle = '#54401f'; g.fillRect(-w / 2, 0, w * 0.72, 0.12);
      // folded cloth roll on top
      g.fillStyle = '#a9bfd2'; g.beginPath(); g.ellipse(0, h + 0.08, w * 0.34, 0.16, 0, 0, 7); g.fill();
      g.fillStyle = '#fdf6e8'; g.beginPath(); g.ellipse(-w * 0.16, h + 0.22, w * 0.24, 0.12, 0, 0, 7); g.fill();
    });
  };
  return [pts, paint];
}
// ---------- wooden chest front with Đông Sơn clasp ----------
export function chestPiece(w = 2.6, h = 1.5) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient('#7a5636', '#54381f', 0.4); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = '#3a2814'; for (const px of [-w * 0.32, 0, w * 0.32]) g.fillRect(px - 0.09, 0.06, 0.18, h - 0.12);
      g.strokeStyle = '#3a2814'; g.lineWidth = 0.07; g.strokeRect(-w / 2 + 0.14, 0.14, w - 0.28, h - 0.3);
      g.fillStyle = P2.shade('#7a5636', 0.25); g.fillRect(-w / 2 + 0.14, h - 0.16, 0.24, h * 0.34); g.fillRect(w / 2 - 0.38, h - 0.16, 0.24, h * 0.34);
      g.fillStyle = '#9c7a3a'; g.beginPath(); g.arc(0, h * 0.58, 0.3, 0, 7); g.fill();
      g.fillStyle = '#d9a441'; sunStar(g, 0, h * 0.58, 0.2, 12);
      g.fillStyle = '#3a2814'; g.beginPath(); g.arc(0, h * 0.58, 0.06, 0, 7); g.fill();
      g.strokeStyle = '#c9a45c'; g.lineWidth = 0.05; g.beginPath(); g.arc(0, h * 0.58, 0.38, 0, 7); g.stroke();
    });
    P.marks('tick', { color: P2.shade('#54381f', -0.3), alpha: 0.4, size: 0.08, angle: 1.2 });
  };
  return [pts, paint];
}
