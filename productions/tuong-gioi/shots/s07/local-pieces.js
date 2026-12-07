// Shot 07 local pieces — "Mai Rùa Nghe Tiểu Quy / The Shell that Speaks".
// Edge of the Kim Tien money mine at night: Linh in her do-gio clothes (white tee,
// jeans, shoulder bob, black doll shoes, cloth bag) with the talking turtle shell.
// New pieces worth lifting into shared/ later: makeShell (two-face turtle-shell
// phone/map: moss-grooved inner spiral + engraved outer map with three gold coins,
// banyan icon and SE dotted route), makeLinh (modern girl, printed front+profile
// faces, cloth bag), moneyHillPiece (stepped vang-ma mountain), moneyStackPiece
// (bound paper-money bundle), moneySackPiece, coinStackPiece, fencePiece (mine
// barrier with Dong Son medallion), makeTorch, makeBanyan, makeBambooClump,
// makeAreca, addCard helper.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { C, ell, trap, rectPts, sunStar, bird, flamePiece } from '../../shared/pieces.js';

export const CL = {
  shellBrown: '#8a7d6c', shellDark: '#5d5347', shellPale: '#a89a85',
  moss: '#5f7350', mossDark: '#3f5136', mossPale: '#8aa075',
  goldEng: '#dcb04e', goldPale: '#ecd096',
  tee: '#f0eee2', teeShade: '#d8d2bc', jeans: '#46587e', jeansDark: '#33425f',
  shoe: '#26202a', hair: '#241a20', bag: '#8a6a4a', bagDark: '#654a30',
  moneyGold: '#dcab3f', moneyPaper: '#eed488', moneyPale: '#f6e8ae', moneyDark: '#b08428',
  sack: '#96754e', sackDark: '#6d5436', torchWood: '#6e4a26',
  nightEarth: '#686ca0',
};
const shade = (c, k) => P2.shade(c, k);

export function addCard(H, parent, piece, seed, o = {}) {
  const m = makeCard(piece[0], {
    paint: piece[1], paper: H.paper, thickness: 0.055, edgeWidth: 0.035,
    pxPerUnit: o.pxPerUnit || 64, seed, back: o.back || 'mirror', folds: [],
  });
  if (o.x !== undefined || o.y !== undefined || o.z !== undefined) m.position.set(o.x || 0, o.y || 0, o.z || 0);
  if (o.rx) m.rotation.x = o.rx;
  if (o.ry) m.rotation.y = o.ry;
  if (o.rz) m.rotation.z = o.rz;
  if (o.sx || o.sy) m.scale.set(o.sx || 1, o.sy || 1, 1);
  m.name = o.name || '';
  if (parent) parent.add(m);
  return m;
}

// ============================================================================
// LINH — modern Hanoi schoolgirl at the mine (ch.7 still in her gio clothes):
// white t-shirt, blue jeans, black doll shoes, shoulder-length bob, cloth bag.
// Printed faces front AND profile (no blank direction seen from the top-down lens).
// Head centre in shape space: (0, 0.44).
// ============================================================================
function linhFacePaint(skin) {
  return (P) => {
    P.gradient(skin, shade(skin, -0.08), 0.3); P.felt(0.6);
    P.draw((g) => {
      const ink = '#221824';
      g.fillStyle = P2.rgba('#e08a6a', 0.32); // blush
      for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 0.3, 0.16, 0.09, 0.055, 0.2 * sx, 0, 7); g.fill(); }
      const brow = (x, y, rot) => { g.save(); g.translate(x, y); g.rotate(rot); g.fillRect(-0.13, -0.04, 0.26, 0.08); g.restore(); };
      g.fillStyle = ink;
      brow(-0.2, 0.6, -0.35); brow(0.2, 0.6, 0.35); // wonder: brows lifted, arched out-up (listening)
      for (const sx of [-1, 1]) { // wide listening eyes, pupils tipped toward the shell (her right)
        g.fillStyle = '#faf3e2'; g.beginPath(); g.ellipse(sx * 0.19, 0.42, 0.09, 0.105, 0, 0, 7); g.fill();
        g.fillStyle = ink; g.beginPath(); g.arc(sx * 0.19 + 0.02, 0.44, 0.045, 0, 7); g.fill();
        g.fillStyle = '#faf3e2'; g.beginPath(); g.arc(sx * 0.19 + 0.035, 0.465, 0.015, 0, 7); g.fill();
      }
      g.fillStyle = shade(skin, -0.38); g.fillRect(-0.03, 0.2, 0.06, 0.13); // nose
      g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0.02, 0.05, 0.075, 0.1, 0, 0, 7); g.fill(); // small o mouth
      g.fillStyle = '#c96a5a'; g.beginPath(); g.ellipse(0.02, 0.005, 0.045, 0.035, 0, 0, 7); g.fill();
    });
  };
}
function linhProfile(headCol) {
  const raw = [[-0.34, 0.02], [-0.42, 0.4], [-0.32, 0.76], [-0.08, 0.94], [0.2, 0.9], [0.34, 0.68], [0.32, 0.52], [0.47, 0.39], [0.33, 0.29], [0.41, 0.18], [0.31, 0.1], [0.37, -0.03], [0.13, -0.12], [-0.16, -0.1]];
  const pts = raw.map(([x, y]) => [x * 0.88, 0.42 + (y - 0.42) * 0.8]);
  const paint = (P) => {
    P.gradient(headCol, shade(headCol, -0.14), 0.4); P.felt(0.6);
    P.draw((g) => {
      g.strokeStyle = CL.hair; g.lineWidth = 0.16; g.lineCap = 'round';
      g.beginPath(); g.ellipse(-0.02, 0.44, 0.3, 0.34, 0, Math.PI * 0.5, Math.PI * 1.5); g.stroke(); // bob hair crown/back
      g.strokeStyle = '#221824'; g.lineWidth = 0.06;
      g.beginPath(); g.moveTo(0.09, 0.53); g.lineTo(0.26, 0.56); g.stroke(); // brow
      g.fillStyle = '#221824'; g.beginPath(); g.ellipse(0.18, 0.43, 0.045, 0.06, 0, 0, 7); g.fill(); // eye
      g.fillStyle = shade(headCol, -0.3); g.beginPath(); g.ellipse(-0.11, 0.36, 0.065, 0.09, 0, 0, 7); g.fill(); // ear
      g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0.31, 0.17, 0.045, 0.055, 0.2, 0, 7); g.fill(); // mouth
    });
  };
  return [pts, paint];
}
export function makeLinh(H, { seed = 1, scaleF = 1.45 } = {}) {
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const skin = C.skinYoung, s = seed * 31 + 11;
  const torsoBaseY = 1.0, torsoH = 1.34, shoulderY = torsoBaseY + torsoH - 0.14, headY = shoulderY + 0.12;
  const teePaint = (P) => {
    P.gradient(CL.tee, shade(CL.tee, -0.15), 0.35); P.felt(0.65);
    P.draw((ctx) => {
      ctx.fillStyle = shade(CL.tee, -0.28);
      ctx.fillRect(-0.2, torsoH - 0.04, 0.4, 0.1); // crew collar band
      ctx.beginPath(); ctx.moveTo(-0.08, torsoH - 0.02); ctx.lineTo(0.08, torsoH - 0.02); ctx.lineTo(0, torsoH - 0.2); ctx.closePath();
      ctx.fillStyle = CL.tee; ctx.fill(); // collar notch
      ctx.strokeStyle = shade(CL.tee, -0.35); ctx.lineWidth = 0.045; // bag strap diagonal
      ctx.beginPath(); ctx.moveTo(-0.48, torsoH - 0.12); ctx.lineTo(0.42, 0.3); ctx.lineWidth = 0.13; ctx.stroke();
      ctx.strokeStyle = shade(CL.bag, -0.2); ctx.lineWidth = 0.035;
      ctx.beginPath(); ctx.moveTo(-0.48, torsoH - 0.16); ctx.lineTo(0.42, 0.26); ctx.stroke();
      ctx.fillStyle = shade(CL.tee, -0.22); ctx.fillRect(-0.5, 0.06, 1.0, 0.09); // hem band
      ctx.fillStyle = P2.rgba('#c9a45c', 0.5); // faint chest pocket print
      ctx.fillRect(0.22, torsoH - 0.62, 0.2, 0.16);
    });
    P.marks('dot', { color: shade(CL.tee, -0.3), alpha: 0.28, size: 0.035, density: 0.3 });
  };
  const armPaint = (P) => {
    P.gradient(CL.tee, shade(CL.tee, -0.18), 0.4); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = skin; // bare forearm below the short sleeve cuff
      ctx.fillRect(-0.11, -0.42, 0.22, 0.56);
      ctx.beginPath(); ctx.ellipse(0, -1.0, 0.12, 0.11, 0, 0, 7); ctx.fill(); // hand
      ctx.fillStyle = shade(CL.tee, -0.3); ctx.fillRect(-0.14, -0.46, 0.28, 0.07); // cuff band
    });
  };
  // ---- legs: jeans + black doll shoes ----
  const legs = [];
  const legPaint = (P) => {
    P.gradient(CL.jeans, shade(CL.jeans, -0.2), 0.35); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = shade(CL.jeans, 0.3); ctx.fillRect(-0.03, 0.18, 0.06, 0.75); // seam highlight
      ctx.fillStyle = shade(CL.jeans, -0.3); ctx.fillRect(-0.14, 0.42, 0.28, 0.05); // cuff line
      ctx.fillStyle = CL.shoe; // black doll shoe with strap + pale sock tick
      ctx.beginPath(); ctx.ellipse(0.03, 0.07, 0.19, 0.09, 0, 0, 7); ctx.fill();
      ctx.fillStyle = '#e8e2cc'; ctx.fillRect(-0.13, 0.15, 0.26, 0.05);
      ctx.fillStyle = shade(CL.shoe, 0.4); ctx.fillRect(-0.16, 0.12, 0.34, 0.045);
    });
  };
  for (const sx of [-1, 1]) {
    const hip = new H.THREE.Group(); hip.position.set(sx * 0.21, 1.04, -0.08); body.add(hip);
    addCard(H, hip, [trap(0.37, 0.29, 0, 0.98), legPaint], s + legs.length, { y: -1.0, name: 'jeans leg' });
    addCard(H, hip, [trap(0.3, 0.24, 0, 0.94), legPaint], s + 20 + legs.length, { y: -0.98, z: -0.17, ry: -Math.PI / 2, name: 'jeans leg side' });
    legs.push(hip);
  }
  // ---- torso ----
  addCard(H, body, [trap(1.02, 0.86, 0, torsoH), teePaint], s + 2, { y: torsoBaseY, z: 0.09, name: 'tee torso front' });
  addCard(H, body, [trap(0.52, 0.56, 0, torsoH - 0.04), (P) => {
    P.gradient(shade(CL.tee, -0.08), shade(CL.tee, -0.24), 0.35); P.felt(0.6);
    P.draw((ctx) => { ctx.strokeStyle = shade(CL.bag, -0.2); ctx.lineWidth = 0.09; ctx.beginPath(); ctx.moveTo(-0.1, 0.4); ctx.lineTo(0.12, 1.15); ctx.stroke(); });
  }], s + 3, { y: torsoBaseY + 0.02, z: -0.27, ry: -Math.PI / 2, name: 'tee torso side' });
  addCard(H, body, [trap(1.04, 0.94, 0, 0.34), (P) => { // shirt hem over jeans
    P.gradient(CL.tee, shade(CL.tee, -0.15), 0.4); P.felt(0.6);
    P.draw((ctx) => { ctx.fillStyle = shade(CL.tee, -0.28); ctx.fillRect(-0.52, 0.26, 1.04, 0.08); });
  }], s + 34, { y: 0.86, z: 0.12, name: 'tee hem' });
  // ---- cloth bag at her left hip (the shell's home) ----
  const bagPaint = (P) => {
    P.gradient(CL.bag, shade(CL.bag, -0.25), 0.4); P.felt(0.75);
    P.draw((ctx) => {
      ctx.fillStyle = shade(CL.bag, -0.35); ctx.fillRect(-0.34, 0.52, 0.68, 0.2); // flap
      ctx.fillStyle = CL.goldEng; ctx.beginPath(); ctx.arc(0, 0.5, 0.055, 0, 7); ctx.fill(); // button
      ctx.strokeStyle = shade(CL.bag, -0.4); ctx.lineWidth = 0.04;
      ctx.beginPath(); ctx.moveTo(-0.3, 0.1); ctx.lineTo(0.3, 0.1); ctx.stroke();
      ctx.fillStyle = P2.rgba('#e8dcc2', 0.55); ctx.fillRect(-0.34, 0.66, 0.68, 0.06); // flap trim
    });
  };
  addCard(H, body, [[[-0.36, 0], [0.36, 0], [0.33, 0.72], [0.16, 0.86], [-0.16, 0.86], [-0.33, 0.72]], bagPaint], s + 40, { x: -0.62, y: 0.78, z: 0.14, ry: 0.18, rz: 0.08, name: 'cloth bag' });
  // ---- head + bob hair ----
  const headG = new H.THREE.Group(); headG.position.set(0, headY, 0.02); body.add(headG);
  addCard(H, headG, [ell(0, 0.44, 0.48, 0.5, 26), linhFacePaint(skin)], s + 6, { z: 0.1, name: 'head front' });
  addCard(H, headG, linhProfile(skin), s + 7, { z: -0.24, ry: -Math.PI / 2, name: 'head profile' });
  const hairPaint = (P) => {
    P.gradient(CL.hair, shade(CL.hair, -0.35), 0.45); P.felt(0.7);
    P.draw((g) => {
      g.strokeStyle = P2.rgba(shade(CL.hair, 0.55), 0.55); g.lineWidth = 0.04;
      for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(i * 0.15, 0.08); g.lineTo(i * 0.19, 0.52); g.stroke(); }
    });
  };
  const crownBand = [[-0.49, 0.38], [-0.47, 0.7], [-0.28, 0.92], [0, 1.0], [0.28, 0.92], [0.47, 0.7], [0.49, 0.38], [0.35, 0.44], [0.32, 0.68], [0.12, 0.82], [-0.12, 0.82], [-0.32, 0.68], [-0.35, 0.44]];
  const sideHair = [[0, 0], [0.11, 0.25], [0.12, 0.6], [0.06, 0.88], [0, 0.95], [-0.06, 0.88], [-0.12, 0.6], [-0.11, 0.25]];
  const backHair = [[-0.4, 0], [0.4, 0], [0.38, 0.55], [0.2, 0.82], [0, 0.88], [-0.2, 0.82], [-0.38, 0.55]];
  addCard(H, headG, [crownBand, hairPaint], s + 8, { z: 0.16, name: 'bob crown' });
  for (const sx of [-1, 1]) addCard(H, headG, [sideHair, hairPaint], s + 9 + (sx > 0 ? 1 : 0), { x: sx * 0.44, y: -0.34, z: 0.14, rz: sx * -0.05, name: 'bob side' });
  addCard(H, headG, [backHair, hairPaint], s + 11, { y: -0.38, z: -0.32, name: 'bob back' });
  // ---- arms ----
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new H.THREE.Group(); sh.position.set(sx * 0.54, shoulderY, 0.05); body.add(sh);
    addCard(H, sh, [[[-0.15, 0.1], [0.15, 0.1], [0.12, -0.55], [0.1, -0.95], [0, -1.04], [-0.1, -0.95], [-0.12, -0.55]], armPaint], s + 12 + arms.length, { z: 0.09, name: 'arm front' });
    addCard(H, sh, [[[-0.1, 0.08], [0.1, 0.08], [0.08, -0.9], [0, -0.98], [-0.08, -0.9]], (P) => {
      P.gradient(shade(CL.tee, -0.1), shade(CL.tee, -0.26), 0.4); P.felt(0.6);
      P.draw((ctx) => { ctx.fillStyle = skin; ctx.beginPath(); ctx.ellipse(0, -0.92, 0.09, 0.09, 0, 0, 7); ctx.fill(); });
    }], s + 22 + arms.length, { z: -0.16, ry: -Math.PI / 2, name: 'arm side' });
    arms.push(sh);
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, headG, armL: arms[0], armR: arms[1], legs };
  return g;
}

// ============================================================================
// THE TURTLE SHELL — bowl-sized, hollow. Outer face: thousand-year brown-grey
// scutes with moss grooves + gold-engraved map (three gold coins + old banyan
// at the top corner, dotted route to a SE arrow). Inner face: spiral hollow.
// Pivot at shell centre; scene animates ear -> lap flip. Map faces +z at rest.
// ============================================================================
function shellMapPaint(r) {
  return (P) => {
    P.gradient(CL.shellBrown, shade(CL.shellBrown, -0.28), 0.45); P.felt(0.6);
    // scute plates: layered segmented arcs in moss tones stepping to the rim
    P.layer((g) => { g.strokeStyle = CL.mossDark; g.lineWidth = r * 0.055; g.beginPath(); g.arc(0, 0, r * 0.82, 0.3, 5.6); g.stroke(); }, CL.mossDark, { rim: 0.3 });
    P.layer((g) => { g.fillStyle = shade(CL.shellBrown, 0.12); g.beginPath(); g.arc(-r * 0.28, r * 0.3, r * 0.34, 0, 7); g.fill(); }, CL.shellPale, { lip: 0.7 });
    P.layer((g) => { g.fillStyle = shade(CL.shellBrown, -0.16); g.beginPath(); g.arc(r * 0.3, -r * 0.34, r * 0.3, 0, 7); g.fill(); }, shade(CL.shellDark, 0.2), { lip: 0.6 });
    P.draw((g) => {
      // radial scute seams (moss grooves)
      g.strokeStyle = CL.mossDark; g.lineWidth = r * 0.045; g.lineCap = 'round';
      for (let i = 0; i < 7; i++) {
        const a = i / 7 * Math.PI * 2 + 0.35;
        g.beginPath(); g.moveTo(Math.cos(a) * r * 0.22, Math.sin(a) * r * 0.22);
        g.lineTo(Math.cos(a) * r * 0.88, Math.sin(a) * r * 0.88); g.stroke();
      }
      g.strokeStyle = CL.moss; g.lineWidth = r * 0.06;
      g.beginPath(); g.arc(0, 0, r * 0.55, 0.4, 3.4); g.stroke();
      g.beginPath(); g.arc(0, 0, r * 0.55, 3.7, 6.1); g.stroke();
      // hieroglyph ticks round the rim (gold engraving, varied marks)
      g.strokeStyle = CL.goldEng; g.lineWidth = r * 0.035;
      for (let i = 0; i < 22; i++) {
        const a = i / 22 * Math.PI * 2, cx = Math.cos(a) * r * 0.9, cy = Math.sin(a) * r * 0.9;
        g.save(); g.translate(cx, cy); g.rotate(a + Math.PI / 2);
        const k = i % 3;
        if (k === 0) { g.beginPath(); g.moveTo(-0.05 * r, 0); g.lineTo(0.05 * r, 0); g.stroke(); g.beginPath(); g.arc(0, 0, 0.035 * r, 0, 7); g.stroke(); }
        else if (k === 1) { g.beginPath(); g.moveTo(0, -0.06 * r); g.lineTo(0, 0.06 * r); g.moveTo(-0.05 * r, 0); g.lineTo(0.05 * r, 0); g.stroke(); }
        else { g.strokeRect(-0.045 * r, -0.045 * r, 0.09 * r, 0.09 * r); }
        g.restore();
      }
      // centre sun-star stamp (gold)
      g.fillStyle = CL.goldEng; sunStar(g, 0, 0, r * 0.17, 14);
      g.fillStyle = CL.shellDark; g.beginPath(); g.arc(0, 0, r * 0.05, 0, 7); g.fill();
      // dotted gold route: coins corner (top-left) curving to SE arrow (bottom-right)
      g.fillStyle = CL.goldEng;
      for (let i = 0; i <= 16; i++) {
        const u = i / 16, x = -r * 0.5 + u * r * 1.25, y = r * 0.55 - u * r * 1.25 + Math.sin(u * 5.5) * r * 0.12;
        g.beginPath(); g.arc(x, y, r * 0.035, 0, 7); g.fill();
      }
      // SE arrowhead at the route end (toward bottom-right rim)
      g.save(); g.translate(r * 0.72, -r * 0.68); g.rotate(-0.78);
      g.beginPath(); g.moveTo(0, r * 0.2); g.lineTo(r * 0.13, -r * 0.05); g.lineTo(-r * 0.13, -r * 0.05); g.closePath(); g.fill(); g.restore();
      // three old gold coins at the top corner (square-holed, linked by a cord tick)
      const coin = (cx, cy, cr) => {
        g.fillStyle = CL.goldEng; g.beginPath(); g.arc(cx, cy, cr, 0, 7); g.fill();
        g.fillStyle = CL.goldPale; g.beginPath(); g.arc(cx, cy, cr * 0.72, 0, 7); g.fill();
        g.fillStyle = CL.shellDark; g.fillRect(-cr * 0.3 + cx, -cr * 0.3 + cy, cr * 0.6, cr * 0.6);
        g.strokeStyle = CL.goldEng; g.lineWidth = cr * 0.12;
        g.beginPath(); g.arc(cx, cy, cr * 0.92, 0, 7); g.stroke();
      };
      coin(-r * 0.52, r * 0.52, r * 0.15); coin(-r * 0.28, r * 0.66, r * 0.17); coin(-r * 0.08, r * 0.5, r * 0.14);
      // old banyan beside the coins (top-right): roots, trunk, lobed canopy
      const bx = r * 0.42, by = r * 0.5;
      g.strokeStyle = shade(CL.shellDark, 0.3); g.lineWidth = r * 0.05; g.lineCap = 'round';
      g.beginPath(); g.moveTo(bx, by + r * 0.22); g.lineTo(bx, by - r * 0.2); g.stroke(); // trunk
      for (const dx of [-1, 0, 1]) { // roots
        g.beginPath(); g.moveTo(bx, by + r * 0.22);
        g.quadraticCurveTo(bx + dx * r * 0.14, by + r * 0.32, bx + dx * r * 0.2, by + r * 0.22); g.stroke();
      }
      g.fillStyle = CL.moss;
      for (const [ox, oy, cr] of [[0, -0.3, 0.2], [-0.18, -0.22, 0.15], [0.18, -0.22, 0.15], [-0.1, -0.38, 0.13], [0.1, -0.38, 0.13]]) {
        g.beginPath(); g.arc(bx + ox * r, by + oy * r, cr * r, 0, 7); g.fill();
      }
      g.fillStyle = CL.goldEng; // hanging gold dots under the canopy (seal fruit)
      for (const dx of [-0.14, 0, 0.14]) { g.beginPath(); g.arc(bx + dx * r, by - r * 0.08, r * 0.03, 0, 7); g.fill(); }
    });
    P.marks('dot', { color: shade(CL.shellBrown, -0.45), alpha: 0.4, size: 0.045, density: 0.45 });
  };
}
function shellInnerPaint(r) {
  return (P) => {
    P.gradient(shade(CL.shellBrown, 0.08), shade(CL.shellBrown, -0.18), 0.6); P.felt(0.6);
    P.layer((g) => { g.fillStyle = shade(CL.ivory || '#e6dcc2', -0.05); g.beginPath(); g.arc(0, 0, r * 0.8, 0, 7); g.fill(); }, '#e6dcc2', { rim: 0.5 });
    P.draw((g) => {
      // spiral groove winding to the hollow centre (the ear side: conch-whirl)
      g.strokeStyle = CL.mossDark; g.lineWidth = r * 0.05; g.lineCap = 'round';
      g.beginPath();
      for (let i = 0; i <= 60; i++) {
        const a = i / 60 * Math.PI * 5.4, rr = r * (0.72 - i / 60 * 0.55);
        const x = Math.cos(a) * rr, y = Math.sin(a) * rr;
        i ? g.lineTo(x, y) : g.moveTo(x, y);
      }
      g.stroke();
      g.strokeStyle = CL.goldEng; g.lineWidth = r * 0.035;
      g.beginPath(); g.arc(0, 0, r * 0.82, 0, 7); g.stroke();
      g.fillStyle = shade(CL.shellDark, -0.2); g.beginPath(); g.arc(0, 0, r * 0.16, 0, 7); g.fill();
    });
    P.glow((g) => { g.fillStyle = CL.goldEng; g.beginPath(); g.arc(0, 0, r * 0.12, 0, 7); g.fill(); });
  };
}
export function makeShell(H, { seed = 7, r = 0.88 } = {}) {
  const g = new H.THREE.Group(), s = seed * 37 + 3;
  // dark rim disc slightly proud behind, so the flip's edge-on moment still reads
  addCard(H, g, [ell(0, 0, r * 1.04, r * 0.96, 30), (P) => { P.gradient(shade(CL.shellBrown, -0.05), shade(CL.shellDark, -0.1), 0.5); P.felt(0.6); }], s + 1, { z: -0.09, name: 'shell rim' });
  addCard(H, g, [ell(0, 0, r, r * 0.92, 30), shellMapPaint(r)], s + 2, { z: 0.05, pxPerUnit: 150, name: 'shell map outer' });
  const inner = addCard(H, g, [ell(0, 0, r * 0.97, r * 0.89, 30), shellInnerPaint(r)], s + 3, { z: -0.05, ry: Math.PI, pxPerUnit: 150, name: 'shell inner hollow' });
  inner.position.z = -0.05;
  g.userData.parts = { inner };
  return g;
}

// ============================================================================
// MONEY MINE DRESSING — vang ma hills, bound bundles, sacks, coin stacks
// ============================================================================
export function moneyHillPiece(w = 12, h = 5.2) {
  const pts = [[-w / 2, 0], [w / 2, 0]];
  const steps = 5;
  for (let i = steps; i >= 1; i--) { pts.push([w * 0.5 * i / steps, h * (i / steps) * 0.92 + 0.3]); pts.push([w * 0.5 * (i - 0.45) / steps, h * (i / steps) * 0.92 + 0.3]); }
  pts.push([-w * 0.28, h * 0.92 + 0.3], [-w * 0.42, h * 0.72], [-w / 2, h * 0.35]);
  const paint = (P) => {
    P.gradient(CL.moneyDark, shade(CL.moneyDark, -0.25), 0.4); P.felt(0.7);
    // stepped bill layers, each a paler gold scallop band
    for (let i = 1; i <= steps; i++) {
      const y0 = h * (i - 1) / steps * 0.92, y1 = h * i / steps * 0.92 + 0.3, ww = w * (1 - (i - 1) / steps * 0.55);
      const col = [CL.moneyPale, CL.moneyPaper, CL.goldPale, CL.moneyPaper, '#f9efc4'][i - 1];
      P.layer((g) => { g.fillStyle = col; g.fillRect(-ww / 2, y0 + 0.28, ww, y1 - y0 - 0.24); }, col, { rim: 0.45 });
    }
    P.draw((g) => {
      // bill-edge ticks over the bands + coin dots + red seals
      let n = 0;
      for (let yy = 0.55; yy < h * 0.88; yy += 0.62) {
        const ww = w * (1 - (yy / h) * 0.5);
        g.strokeStyle = P2.rgba(shade(CL.moneyDark, -0.15), 0.55); g.lineWidth = 0.05;
        for (let x = -ww / 2 + 0.3; x < ww / 2 - 0.2; x += 0.85 + (n % 3) * 0.14) {
          g.beginPath(); g.moveTo(x, yy); g.lineTo(x + 0.55, yy); g.stroke();
          if (n % 4 === 0) { g.fillStyle = '#a83a2e'; g.fillRect(x + 0.18, yy + 0.1, 0.24, 0.24); }
          if (n % 3 === 0) { g.fillStyle = CL.goldEng; g.beginPath(); g.arc(x + 0.62, yy + 0.04, 0.09, 0, 7); g.fill(); }
        }
        n++;
      }
    });
    P.marks('hatch', { color: P2.rgba(CL.moneyDark, 0.5), alpha: 0.35, size: 0.06, angle: 0.4 });
  };
  return [pts, paint];
}
export function moneyStackPiece(w = 1.5, h = 1.15) {
  const pts = [[-w / 2, 0], [w / 2, 0], [w * 0.46, h * 0.8], [w * 0.34, h], [-w * 0.34, h], [-w * 0.46, h * 0.8]];
  const paint = (P) => {
    P.gradient(CL.moneyPaper, CL.moneyGold, 0.4); P.felt(0.6);
    P.layer((g) => { g.fillStyle = CL.moneyPale; g.fillRect(-w * 0.34, h * 0.8, w * 0.68, h * 0.2); }, CL.moneyPale, { lip: 0.7 });
    P.draw((g) => {
      g.strokeStyle = shade(CL.moneyDark, -0.1); g.lineWidth = 0.045; // stacked bill edges
      for (let yy = 0.14; yy < h * 0.78; yy += 0.13) { g.beginPath(); g.moveTo(-w / 2 + 0.06, yy); g.lineTo(w / 2 - 0.06, yy); g.stroke(); }
      g.fillStyle = '#8e2f26'; g.fillRect(-w * 0.09, 0, w * 0.18, h); // red binding band
      g.fillStyle = CL.goldEng; g.beginPath(); g.arc(0, h * 0.88, w * 0.11, 0, 7); g.fill(); // top coin seal
      g.fillStyle = shade(CL.moneyDark, -0.3); g.fillRect(-0.05, h * 0.84, 0.1, 0.09);
      g.fillStyle = '#a83a2e'; g.fillRect(-0.16, h * 0.44, 0.32, 0.22); // red stamp block
      g.fillStyle = CL.moneyPale; g.fillRect(-0.1, h * 0.48, 0.2, 0.05);
    });
  };
  return [pts, paint];
}
export function moneySackPiece(w = 1.5, h = 1.7) {
  const pts = [[-w * 0.42, 0], [w * 0.42, 0], [w * 0.5, h * 0.35], [w * 0.46, h * 0.68], [w * 0.18, h * 0.86], [w * 0.3, h], [-w * 0.3, h], [-w * 0.18, h * 0.86], [-w * 0.46, h * 0.68], [-w * 0.5, h * 0.35]];
  const paint = (P) => {
    P.gradient(CL.sack, shade(CL.sack, -0.28), 0.45); P.felt(0.85);
    P.draw((g) => {
      g.fillStyle = shade(CL.sack, -0.35); g.fillRect(-w * 0.2, h * 0.82, w * 0.4, h * 0.07); // rope tie zone
      g.strokeStyle = shade(CL.sack, -0.5); g.lineWidth = 0.055;
      g.beginPath(); g.moveTo(-w * 0.44, h * 0.7); g.lineTo(w * 0.44, h * 0.7); g.stroke();
      // gold coins spilling from the open top
      g.fillStyle = CL.goldEng;
      for (const [cx, cy, cr] of [[-0.22, 0.95, 0.13], [0, 1.0, 0.15], [0.22, 0.94, 0.12], [-0.1, 0.88, 0.1], [0.12, 0.87, 0.1]]) {
        g.beginPath(); g.arc(cx * w, cy * h * 0.9, cr * w * 0.7, 0, 7); g.fill();
      }
      g.fillStyle = CL.moneyPale; g.fillRect(-w * 0.26, h * 0.42, w * 0.52, h * 0.2); // cloth patch label
      g.strokeStyle = '#8e2f26'; g.lineWidth = 0.04; g.strokeRect(-w * 0.26, h * 0.42, w * 0.52, h * 0.2);
      g.fillStyle = '#8e2f26'; sunStar(g, 0, h * 0.52, w * 0.09, 14); // Dong Son stamp on the patch
      g.fillStyle = shade(CL.sackDark, 0.25); g.fillRect(-w * 0.5, 0, w, h * 0.1); // foot shadow band
    });
    P.marks('hatch', { color: P2.rgba(shade(CL.sack, -0.4), 0.8), alpha: 0.4, size: 0.07, angle: 1.1 });
  };
  return [pts, paint];
}
export function coinStackPiece(w = 0.85, h = 1.2) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient('#c9973f', '#9a7028', 0.5); P.felt(0.5);
    P.draw((g) => {
      for (let yy = 0.12; yy < h; yy += 0.17) {
        g.fillStyle = yy % 0.34 < 0.17 ? '#e3b959' : '#bd8f35';
        g.beginPath(); g.ellipse(0, yy, w * 0.52, 0.09, 0, 0, 7); g.fill();
        g.strokeStyle = shade('#9a7028', -0.3); g.lineWidth = 0.03;
        g.beginPath(); g.ellipse(0, yy, w * 0.52, 0.09, 0, 0, 7); g.stroke();
      }
      // top coin face with square hole (the three-coin motif, echoed in 3D)
      g.fillStyle = CL.goldEng; g.beginPath(); g.arc(0, h + 0.12, w * 0.34, 0, 7); g.fill();
      g.fillStyle = CL.goldPale; g.beginPath(); g.arc(0, h + 0.12, w * 0.26, 0, 7); g.fill();
      g.fillStyle = '#4a3a20'; g.fillRect(-0.09, h + 0.03, 0.18, 0.18);
    });
  };
  return [pts, paint];
}
export function fencePiece(w = 9, h = 2.6) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient(CL.torchWood, shade(CL.torchWood, -0.3), 0.45); P.felt(0.7);
    P.draw((g) => {
      for (const yy of [h * 0.32, h * 0.68]) { // two rails
        g.fillStyle = shade(CL.torchWood, -0.25); g.fillRect(-w / 2, yy, w, h * 0.11);
        g.fillStyle = shade(CL.torchWood, 0.3); g.fillRect(-w / 2, yy + h * 0.09, w, 0.05);
      }
      for (let x = -w / 2 + 0.4; x < w / 2; x += w / 7) { // posts
        g.fillStyle = shade(CL.torchWood, -0.15); g.fillRect(x - 0.16, 0, 0.32, h);
        g.fillStyle = '#3a2814'; g.beginPath(); g.arc(x, h * 0.5, 0.07, 0, 7); g.fill(); // pegs
      }
      g.strokeStyle = '#c9b98f'; g.lineWidth = 0.05; // rope lashing ticks
      for (let x = -w / 2 + 0.7; x < w / 2; x += w / 3.5) {
        g.beginPath(); g.moveTo(x - 0.2, h * 0.78); g.lineTo(x + 0.2, h * 0.6); g.stroke();
      }
    });
  };
  return [pts, paint];
}

// ============================================================================
// TORCH (far fire-red points of the mine), BANYAN, BAMBOO, ARECA
// ============================================================================
export function makeTorch(H, { seed = 1 } = {}) {
  const g = new H.THREE.Group(), s = seed * 41 + 5;
  addCard(H, g, [trap(0.34, 0.14, 0, 3.1), (P) => {
    P.gradient(CL.torchWood, shade(CL.torchWood, -0.3), 0.5); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = '#3a2814'; for (let yy = 0.5; yy < 3.0; yy += 0.6) ctx.fillRect(-0.17, yy, 0.34, 0.07); });
  }], s + 1, { back: 'kraft', name: 'torch pole' });
  const basket = new H.THREE.Group(); basket.position.y = 3.0; g.add(basket);
  addCard(H, basket, [trap(0.95, 0.55, 0, 0.55), (P) => {
    P.gradient('#7a5636', '#4e351c', 0.4); P.felt(0.75);
    P.draw((ctx) => { ctx.strokeStyle = '#c9b98f'; ctx.lineWidth = 0.05; for (let yy = 0.12; yy < 0.55; yy += 0.14) { ctx.beginPath(); ctx.moveTo(-0.45, yy); ctx.lineTo(0.45, yy); ctx.stroke(); } });
  }], s + 2, { name: 'torch basket' });
  const flame = new H.THREE.Group(); flame.position.y = 0.5; basket.add(flame);
  addCard(H, flame, flamePiece(0.95, 1.9), s + 3, { name: 'torch flame front' });
  addCard(H, flame, flamePiece(0.95, 1.9), s + 4, { z: -0.14, ry: -Math.PI / 2, name: 'torch flame side' });
  g.userData.parts = { flame };
  return g;
}
export function makeBanyan(H, { seed = 1, s: scale = 1 } = {}) {
  const g = new H.THREE.Group(), sd = seed * 43 + 7;
  const barkPaint = (P) => {
    P.gradient('#6e5a42', '#4a3a28', 0.45); P.felt(0.8);
    P.draw((ctx) => {
      ctx.strokeStyle = shade('#6e5a42', -0.4); ctx.lineWidth = 0.07;
      for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(i * 0.3, 0.2); ctx.quadraticCurveTo(i * 0.42, 1.6, i * 0.3, 3.2); ctx.stroke(); }
    });
  };
  // trunk + arching roots (front) and a slotted side trunk for the cross read
  addCard(H, g, [[[-0.55, 0], [0.55, 0], [0.34, 3.1], [-0.34, 3.1]], barkPaint], sd + 1, { name: 'banyan trunk' });
  addCard(H, g, [[[-0.55, 0], [0.55, 0], [0.34, 3.1], [-0.34, 3.1]], barkPaint], sd + 2, { z: -0.1, ry: Math.PI / 2, back: 'kraft', name: 'banyan trunk side' });
  const rootPaint = (P) => { P.gradient('#7d6a4e', '#55432e', 0.4); P.felt(0.8); };
  for (const sx of [-1, 1]) {
    const rp = new H.THREE.Group(); rp.position.set(sx * 0.3, 1.5, 0.06); rp.rotation.z = sx * 0.5; g.add(rp);
    addCard(H, rp, [trap(0.22, 0.1, 0, 1.7), rootPaint], sd + 3 + (sx > 0 ? 1 : 0), { y: -1.7, name: 'banyan root arch' });
  }
  // layered canopy lobes stepping paler (nested sails, law: ground stays flat)
  const lobe = [[-1.9, 0], [-1.35, 0.55], [-0.5, 0.42], [0, 1.05], [0.55, 0.45], [1.35, 0.6], [1.9, 0], [1.15, -0.3], [0.4, -0.18], [-0.4, -0.22], [-1.15, -0.28]];
  const canopy = new H.THREE.Group(); canopy.position.set(0, 3.15, 0); g.add(canopy);
  const canCols = ['#3c552c', '#4a6838', '#5d7d42'];
  canCols.forEach((cc, i) => {
    addCard(H, canopy, [lobe, (P) => {
      P.gradient(cc, shade(cc, -0.22), 0.45); P.felt(0.7);
      P.marks('tick', { color: shade(cc, 0.35), alpha: 0.5, size: 0.09, angle: 0.8 });
      P.draw((ctx) => { ctx.fillStyle = CL.goldEng; for (const dx of [-1.1, -0.3, 0.5, 1.2]) { ctx.beginPath(); ctx.arc(dx, 0.05, 0.07, 0, 7); ctx.fill(); } });
    }], sd + 10 + i, { y: i * 0.42, z: -i * 0.08, sx: 1 - i * 0.16, name: 'banyan canopy' });
  });
  // hanging aerial roots
  for (let i = 0; i < 5; i++) {
    const ax = -1.4 + i * 0.7;
    addCard(H, canopy, [trap(0.13, 0.07, 0, 1.5 - (i % 2) * 0.4), (P) => { P.gradient('#8a7350', '#5d4c34', 0.4); }], sd + 20 + i, { x: ax, y: -0.25, rz: (i % 2 ? 0.1 : -0.08), name: 'aerial root' });
  }
  g.scale.setScalar(scale);
  g.userData.parts = { canopy };
  return g;
}
export function makeBambooClump(H, { seed = 1 } = {}) {
  const g = new H.THREE.Group(), sd = seed * 47 + 3;
  const stalkPaint = (P) => {
    P.gradient('#6d8a4e', '#4c6636', 0.7); P.felt(0.7);
    P.draw((ctx) => { ctx.fillStyle = '#c9bd8a'; for (let yy = 0.7; yy < 5.4; yy += 1.05) ctx.fillRect(-0.16, yy, 0.32, 0.09); });
  };
  const leafPaint = (P) => {
    P.gradient('#5d7d42', '#3c552c', 0.4); P.felt(0.7);
    P.marks('tick', { color: shade('#5d7d42', 0.4), alpha: 0.5, size: 0.08, angle: 0.7 });
  };
  const leafTuft = [[-1.15, 0], [-0.4, 0.42], [-0.68, 0.72], [0, 1.0], [0.68, 0.72], [0.4, 0.42], [1.15, 0]];
  [[-0.55, 5.2, 0.12, 0], [0.1, 6.1, -0.05, 0.5], [0.65, 4.6, -0.16, 1.0], [-0.15, 5.6, 0.05, 1.35]].forEach(([ox, hh, lean, ry], i) => {
    const piv = new H.THREE.Group(); piv.position.set(ox, 0, i * 0.16 - 0.24); piv.rotation.set(0, ry, lean); g.add(piv);
    addCard(H, piv, [trap(0.44, 0.26, 0, hh), stalkPaint], sd + i * 2, { back: 'kraft', name: 'bamboo stalk' });
    addCard(H, piv, [leafTuft, leafPaint], sd + i * 2 + 20, { y: hh - 0.3, name: 'bamboo leaves' });
    addCard(H, piv, [leafTuft, leafPaint], sd + i * 2 + 21, { y: hh * 0.66, z: 0.1, ry: 0.7, name: 'bamboo leaves low' });
    addCard(H, piv, [leafTuft, leafPaint], sd + i * 2 + 22, { y: hh * 0.4, z: -0.08, ry: -0.5, name: 'bamboo leaves mid' });
  });
  g.userData.parts = { pivots: [] };
  return g;
}
export function makeAreca(H, { seed = 1 } = {}) {
  const g = new H.THREE.Group(), sd = seed * 53 + 9;
  const trunkPaint = (P) => {
    P.gradient('#8a7350', '#66522f', 0.7); P.felt(0.8);
    P.draw((ctx) => { ctx.fillStyle = '#4c3a20'; for (let yy = 0.4; yy < 3.6; yy += 0.55) ctx.fillRect(-0.3, yy, 0.6, 0.1); });
  };
  const trunk = new H.THREE.Group(); trunk.rotation.z = 0.09; g.add(trunk);
  addCard(H, trunk, [trap(0.62, 0.34, 0, 3.7), trunkPaint], sd + 1, { back: 'kraft', name: 'areca trunk' });
  const crown = new H.THREE.Group(); crown.position.set(-0.3, 3.65, 0); trunk.add(crown);
  const frond = [[0, 0], [0.24, 0.7], [0.15, 1.9], [0, 2.7], [-0.15, 1.9], [-0.24, 0.7]];
  const frondPaint = (P) => {
    P.gradient('#5f7f43', '#3e582c', 0.4); P.felt(0.7);
    P.draw((ctx) => { ctx.strokeStyle = '#33491f'; ctx.lineWidth = 0.07; ctx.beginPath(); ctx.moveTo(0, 0.1); ctx.lineTo(0, 2.6); ctx.stroke(); });
    P.marks('tick', { color: shade('#5f7f43', 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  for (let i = 0; i < 7; i++) {
    const piv = new H.THREE.Group(); piv.rotation.y = i / 7 * Math.PI * 2 + 0.3; crown.add(piv);
    const tilt = new H.THREE.Group(); tilt.rotation.z = -0.85 - (i % 3) * 0.22; piv.add(tilt);
    addCard(H, tilt, [frond, frondPaint], sd + 10 + i, { name: 'areca frond' });
  }
  for (const [nx, nz] of [[0.22, 0.1], [-0.18, 0.16], [0.02, -0.22]])
    addCard(H, crown, [ell(0, 0.17, 0.17, 0.17, 12), (P) => { P.gradient('#7a8a4a', '#556336', 0.4); }], sd + 30, { x: nx, y: -0.18, z: nz, name: 'areca nuts' });
  g.userData.parts = { crown };
  return g;
}

// ============================================================================
// MINE FLOOR DRESSING (review fix): flat-lying vang-ma heaps with bill/coin
// prints, gold ingot (sycee) cards, a loaded mine cart on rails, timber stacks.
// Heap cards lie horizontal (rx -PI/2) so they read from the top-down lens.
// ============================================================================
export function heapTopPiece(w = 3.4, d = 2.6, seedTag = 0) {
  // scalloped drift outline in plan (x across, y becomes -z when laid flat)
  const pts = [];
  for (let i = 0; i < 22; i++) {
    const a = i / 22 * Math.PI * 2, rr = 1 + 0.16 * Math.sin(a * 3 + seedTag) + 0.09 * Math.sin(a * 7 + seedTag * 2);
    pts.push([Math.cos(a) * w * 0.5 * rr, Math.sin(a) * d * 0.5 * rr]);
  }
  const paint = (P) => {
    P.gradient('#b08a44', shade('#8a6526', -0.1), 0.5); P.felt(0.65);
    P.layer((g) => { g.fillStyle = CL.moneyPale; g.beginPath(); g.ellipse(-w * 0.12, d * 0.1, w * 0.3, d * 0.28, 0.4, 0, 7); g.fill(); }, CL.moneyPale, { lip: 0.7 });
    P.draw((g) => {
      // dense paper bills: pale rects with dark edges, red seals, gold coin dots
      for (let i = 0; i < 66; i++) {
        const a = i * 2.39996, rr = Math.sqrt((i % 17) / 17);
        const x = Math.cos(a) * rr * w * 0.42, y = Math.sin(a) * rr * d * 0.4;
        g.save(); g.translate(x, y); g.rotate(a * 1.7 + seedTag);
        const bw = w * (0.2 + (i % 4) * 0.025), bh = bw * 0.45;
        g.fillStyle = ['#f2e7b2', '#eed488', '#e8d98a', '#f6e8ae'][i % 4];
        g.fillRect(-bw / 2, -bh / 2, bw, bh);
        g.strokeStyle = shade(CL.moneyDark, -0.25); g.lineWidth = 0.035; g.strokeRect(-bw / 2, -bh / 2, bw, bh);
        if (i % 3 === 0) { g.fillStyle = '#a83a2e'; g.fillRect(bw * 0.16, -bh * 0.3, bw * 0.2, bh * 0.6); }
        if (i % 4 === 1) { g.fillStyle = CL.goldEng; g.beginPath(); g.arc(-bw * 0.24, 0, bh * 0.3, 0, 7); g.fill(); }
        g.restore();
      }
      // square-holed copper coins sprinkled over the heap
      for (let i = 0; i < 20; i++) {
        const a = i * 1.93 + seedTag, rr = 0.25 + (i % 9) / 11;
        const x = Math.cos(a) * rr * w * 0.44, y = Math.sin(a) * rr * d * 0.42;
        g.fillStyle = '#b5763a'; g.beginPath(); g.arc(x, y, w * 0.045, 0, 7); g.fill();
        g.fillStyle = '#e8c98a'; g.beginPath(); g.arc(x, y, w * 0.032, 0, 7); g.fill();
        g.fillStyle = shade(CL.moneyDark, -0.3); g.fillRect(x - w * 0.014, y - w * 0.014, w * 0.028, w * 0.028);
      }
    });
    P.marks('hatch', { color: P2.rgba(CL.moneyDark, 0.6), alpha: 0.3, size: 0.07, angle: 0.5 });
  };
  return [pts, paint];
}
export function makeMoneyHeap(H, { seed = 1, s = 1 } = {}) {
  const g = new H.THREE.Group(), sd = seed * 59 + 4;
  // three stepped drift layers lying flat, paler toward the crest
  [[3.6, 2.8, 0.02, 0], [2.9, 2.2, 0.1, 0.5], [2.1, 1.6, 0.18, 1.1]].forEach(([w, d, y, ry], i) => {
    const layer = new H.THREE.Group(); layer.position.y = y; layer.rotation.y = ry; g.add(layer);
    addCard(H, layer, heapTopPiece(w, d, sd + i * 7), sd + i * 3, { rx: -Math.PI / 2, back: 'kraft', name: 'money heap layer' });
  });
  // a bound bundle + ingots stood on the crest so the heap has a reading silhouette
  addCard(H, g, moneyStackPiece(1.15, 0.85), sd + 20, { y: 0.16, z: -0.3, ry: 0.4, name: 'heap bundle' });
  addCard(H, g, ingotPiece(0.85), sd + 21, { x: 0.75, y: 0.14, z: 0.25, ry: -0.35, name: 'heap ingot' });
  g.scale.setScalar(s);
  g.userData.parts = { layers: [] };
  return g;
}
export function ingotPiece(w = 1.0) {
  // boat-shaped sycee ingot: pinched waist, flared lips, stamped top
  const h = w * 0.52, pts = [[-w / 2, 0], [w / 2, 0], [w * 0.44, h * 0.45], [w * 0.5, h * 0.8], [w * 0.3, h], [-w * 0.3, h], [-w * 0.5, h * 0.8], [-w * 0.44, h * 0.45]];
  const paint = (P) => {
    P.gradient('#e3b959', '#a87c28', 0.5); P.felt(0.5);
    P.layer((g) => { g.fillStyle = '#f2d488'; g.beginPath(); g.ellipse(0, h * 0.86, w * 0.3, h * 0.2, 0, 0, 7); g.fill(); }, '#f2d488', { lip: 0.8 });
    P.draw((g) => {
      g.strokeStyle = shade('#a87c28', -0.2); g.lineWidth = 0.04;
      g.beginPath(); g.moveTo(-w * 0.44, h * 0.45); g.lineTo(w * 0.44, h * 0.45); g.stroke();
      g.fillStyle = shade('#8a5f1e', -0.15); // base stamp: square-holed coin seal
      g.beginPath(); g.arc(0, h * 0.3, w * 0.13, 0, 7); g.fill();
      g.fillStyle = '#4a3a20'; g.fillRect(-w * 0.055, h * 0.22, w * 0.11, h * 0.16);
      g.fillStyle = 'rgba(255,240,190,0.55)'; g.fillRect(-w * 0.3, h * 0.55, w * 0.16, h * 0.34); // worn highlight streak
    });
  };
  return [pts, paint];
}
export function makeMineCart(H, { seed = 5 } = {}) {
  const g = new H.THREE.Group(), sd = seed * 61 + 6;
  const woodPaint = (P) => {
    P.gradient('#7d5a34', '#54381f', 0.45); P.felt(0.7);
    P.draw((ctx) => {
      ctx.strokeStyle = shade('#7d5a34', -0.35); ctx.lineWidth = 0.05;
      for (let yy = 0.3; yy < 1.0; yy += 0.24) { ctx.beginPath(); ctx.moveTo(-1.35, yy); ctx.lineTo(1.35, yy); ctx.stroke(); }
      ctx.fillStyle = shade('#54381f', -0.2); ctx.fillRect(-1.5, 0, 3.0, 0.12);
      ctx.fillStyle = '#c9b98f'; for (const nx of [-1.2, -0.4, 0.4, 1.2]) { ctx.beginPath(); ctx.arc(nx, 0.62, 0.05, 0, 7); ctx.fill(); }
    });
  };
  // tub: front + two sides + floor, heaped with bundles and ingots above the rim
  addCard(H, g, [rectPts(2.7, 1.05), woodPaint], sd + 1, { y: 0.55, z: 0.95, name: 'cart front' });
  addCard(H, g, [rectPts(2.7, 1.05), woodPaint], sd + 2, { y: 0.55, z: -0.95, ry: Math.PI, name: 'cart back' });
  for (const sx of [-1, 1]) addCard(H, g, [rectPts(1.9, 1.05), woodPaint], sd + 3 + (sx > 0 ? 1 : 0), { x: sx * 1.35, y: 0.55, ry: sx * Math.PI / 2, name: 'cart side' });
  addCard(H, g, [rectPts(2.7, 1.9), (P) => { P.gradient('#65502e', '#453418', 0.4); }], sd + 5, { y: 0.52, rx: -Math.PI / 2, back: 'kraft', name: 'cart floor' });
  addCard(H, g, heapTopPiece(2.9, 2.1, sd), sd + 6, { y: 1.62, rx: -Math.PI / 2, back: 'kraft', name: 'cart money load' });
  addCard(H, g, moneyStackPiece(1.3, 0.95), sd + 7, { x: -0.55, y: 1.55, z: 0.2, ry: 0.3, name: 'cart bundle' });
  addCard(H, g, ingotPiece(1.05), sd + 8, { x: 0.7, y: 1.55, z: -0.25, ry: -0.4, name: 'cart ingot' });
  addCard(H, g, moneySackPiece(1.25, 1.4), sd + 9, { x: 0.15, y: 1.5, z: 0.55, ry: 0.15, name: 'cart sack' });
  // spoked wheels (disc cards, crossed pair each side)
  const wheelPaint = (P) => {
    P.gradient('#6e4a26', '#45301a', 0.4); P.felt(0.7);
    P.draw((ctx) => {
      ctx.strokeStyle = '#c9b98f'; ctx.lineWidth = 0.06;
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; ctx.beginPath(); ctx.moveTo(0, 0.55); ctx.lineTo(Math.cos(a) * 0.62, 0.55 + Math.sin(a) * 0.62); ctx.stroke(); }
      ctx.fillStyle = '#8a6238'; ctx.beginPath(); ctx.arc(0, 0.55, 0.16, 0, 7); ctx.fill();
      ctx.fillStyle = '#3a2814'; ctx.beginPath(); ctx.arc(0, 0.55, 0.07, 0, 7); ctx.fill();
    });
  };
  const wheelPts = ell(0, 0.55, 0.68, 0.68, 24);
  for (const sx of [-1, 1]) for (const wz of [-0.62, 0.62]) {
    addCard(H, g, [wheelPts, wheelPaint], sd + 10 + (sx > 0 ? 4 : 0) + (wz > 0 ? 2 : 0), { x: sx * 1.52, z: wz, ry: Math.PI / 2, name: 'cart wheel' });
  }
  // axle + tow handle
  addCard(H, g, [rectPts(3.2, 0.16), (P) => { P.gradient('#54381f', '#33200e', 0.4); }], sd + 18, { y: 0.55, z: 0.62, ry: Math.PI / 2, back: 'kraft', name: 'cart axle' });
  const handle = new H.THREE.Group(); handle.position.set(0, 0.75, 0.95); handle.rotation.x = 0.7; g.add(handle);
  addCard(H, handle, [trap(0.16, 0.1, 0, 1.5), woodPaint], sd + 19, { name: 'cart handle' });
  // rails running back from the cart (flat steel-brown strips + sleepers printed in scene)
  for (const sx of [-1, 1]) addCard(H, g, [rectPts(0.14, 9), (P) => { P.gradient('#6a5a4a', '#453a30', 0.5); }], sd + 20 + (sx > 0 ? 1 : 0), { x: sx * 0.62, y: 0.06, z: -4.5, rx: -Math.PI / 2, back: 'kraft', name: 'mine rails' });
  g.userData.parts = {};
  return g;
}
export function makeTimberStack(H, { seed = 3 } = {}) {
  const g = new H.THREE.Group(), sd = seed * 67 + 8;
  const logPaint = (P) => {
    P.gradient('#8a6a44', '#5d4526', 0.5); P.felt(0.75);
    P.draw((ctx) => {
      ctx.strokeStyle = shade('#8a6a44', -0.35); ctx.lineWidth = 0.05;
      for (let yy = 0.25; yy < 1.0; yy += 0.2) { ctx.beginPath(); ctx.moveTo(-1.8, yy); ctx.lineTo(1.8, yy); ctx.stroke(); }
      ctx.fillStyle = '#d9c9a0'; ctx.beginPath(); ctx.ellipse(1.62, 0.5, 0.2, 0.34, 0, 0, 7); ctx.fill(); // cut end grain
      ctx.strokeStyle = '#a68a5c'; ctx.lineWidth = 0.035;
      ctx.beginPath(); ctx.ellipse(1.62, 0.5, 0.11, 0.2, 0, 0, 7); ctx.stroke();
    });
  };
  const logPts = trap(0.5, 0.42, 0, 1.0);
  [[-1.3, 0, 0], [0, 0, 0.1], [1.3, 0, -0.08], [-0.65, 0.92, 0.18], [0.65, 0.92, -0.15]].forEach(([lx, ly, rz], i) => {
    const piv = new H.THREE.Group(); piv.position.set(lx, ly, 0); piv.rotation.z = rz * 0.3; g.add(piv);
    const logG = new H.THREE.Group(); logG.rotation.set(Math.PI / 2, 0, 0); piv.add(logG);
    addCard(H, logG, [logPts, logPaint], sd + i * 2, { y: -0.5, x: 0, name: 'timber log' });
  });
  // two sawn planks leaning on the stack
  addCard(H, g, [rectPts(0.5, 3.4), (P) => { P.gradient('#9a7448', '#6e4f2c', 0.45); P.felt(0.7); }], sd + 12, { x: -1.9, y: 0.1, z: 0.3, rz: 0.22, name: 'leaning plank' });
  addCard(H, g, [rectPts(0.44, 3.1), (P) => { P.gradient('#8a6238', '#5d3f20', 0.45); P.felt(0.7); }], sd + 13, { x: 2.0, y: 0.1, z: 0.25, rz: -0.2, name: 'leaning plank 2' });
  g.userData.parts = {};
  return g;
}
