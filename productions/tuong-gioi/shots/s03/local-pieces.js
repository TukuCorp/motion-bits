// Shot 03 local pieces — modern Hanoi classroom (10D4) for "Linh coat lich" (Lớp Văn Bênh Mỵ Châu).
// New pieces worth lifting into shared/ later: makePerson (modern students/teacher, printed faces +
// profile faces, bob/bun/ponytail/spiky hair, seated mode with chair), makeDeskUnit (desk + flutter
// sheet + bottle + backpack), makeTeacherDesk, classWallPiece (Đông Sơn frieze), chalkboardPiece
// (chalk goose-feather trail), windowPiece (bamboo outside), flagPiece (red flag, gold star),
// bulletinPiece, makePottedPlant (areca / bamboo / banana), makeCabinet (books + bronze drum),
// essayFolderPiece, featherPiece, bottlePiece, backpackPiece, addCard helper.
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { C, ell, trap, rectPts, sunStar, bird, drumPiece } from '../../shared/pieces.js';

export const CL = {
  wall: '#e9dcbc', wallDark: '#d8c69c', wainscot: '#40685a', wainscotLine: '#c9a45c',
  friezeRed: '#8e3b2c', boardGreen: '#2e5a4c', boardDark: '#21453a', chalk: '#f2efe0',
  deskWood: '#c29a5e', deskWoodDark: '#8a6238', deskEdge: '#6e4a26',
  essayRed: '#b03a2c', essayDark: '#7e241b', ink: '#232028', trouser: '#55657f',
  shirtWhite: '#f0eee2', aoDaiTrim: '#7fa3b8', teacherDress: '#315f68', teacherTrim: '#c9a45c',
  floorBase: '#a89a7c',
};
const shade = (c, k) => P2.shade(c, k);

// ---- generic card-in-group helper (same recipe as s01's cardIn) ----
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
function star5(g, cx, cy, r) {
  g.beginPath();
  for (let i = 0; i < 10; i++) {
    const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.42 : r;
    const x = cx + Math.cos(a) * rr, y = cy + Math.sin(a) * rr;
    i ? g.lineTo(x, y) : g.moveTo(x, y);
  }
  g.closePath(); g.fill();
}

// ============================================================================
// FACES — bold printed features (eyes / brows / mouth) on the front head card,
// and a profile head card with a printed profile face (eye, brow, mouth, ear)
// so no direction of a head is blank. Head centre in shape space: (0, 0.44).
// ============================================================================
export function facePaintLocal(skin, mood, { glasses = false, blush = false } = {}) {
  return (P) => {
    P.gradient(skin, shade(skin, -0.08), 0.3); P.felt(0.6);
    P.draw((g) => {
      const ink = '#221824';
      if (blush) { g.fillStyle = P2.rgba('#e08a6a', 0.35); for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 0.3, 0.16, 0.09, 0.06, 0.2 * sx, 0, 7); g.fill(); } }
      g.fillStyle = ink;
      const browY = 0.54, eyeY = 0.4;
      const brow = (x, y, rot, w = 0.24) => { g.save(); g.translate(x, y); g.rotate(rot); g.fillRect(-w / 2, -0.04, w, 0.08); g.restore(); };
      if (mood === 'linh') { // determined speech: brows down-inward V, wide eyes, open mouth
        brow(-0.2, browY, 0.5, 0.26); brow(0.2, browY, -0.5, 0.26);
        for (const sx of [-1, 1]) {
          g.fillStyle = '#faf3e2'; g.beginPath(); g.ellipse(sx * 0.19, eyeY, 0.085, 0.1, 0, 0, 7); g.fill();
          g.fillStyle = ink; g.beginPath(); g.arc(sx * 0.19 + 0.015, eyeY + 0.01, 0.042, 0, 7); g.fill();
        }
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, 0.04, 0.13, 0.105, 0, 0, 7); g.fill();
        g.fillStyle = '#f6ecd4'; g.fillRect(-0.1, 0.1, 0.2, 0.055);
        g.fillStyle = '#c96a5a'; g.beginPath(); g.ellipse(0, -0.03, 0.08, 0.045, 0, 0, 7); g.fill();
      } else if (mood === 'laugh') { // squeezed shut happy eyes, wide open laughing mouth
        brow(-0.19, browY + 0.03, -0.18, 0.22); brow(0.19, browY + 0.03, 0.18, 0.22);
        g.strokeStyle = ink; g.lineWidth = 0.055; g.lineCap = 'round';
        for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 0.19, eyeY + 0.02, 0.09, 0.06, 0, Math.PI * 1.08, Math.PI * 1.92); g.stroke(); }
        g.fillStyle = '#6e2418'; g.beginPath(); g.ellipse(0, 0.02, 0.21, 0.14, 0, 0, 7); g.fill();
        g.fillStyle = '#f6ecd4'; g.fillRect(-0.17, 0.1, 0.34, 0.07);
        g.fillStyle = '#c96a5a'; g.beginPath(); g.ellipse(0, -0.06, 0.12, 0.06, 0, 0, 7); g.fill();
      } else if (mood === 'tease') { // cocky: one brow up, half-lid eyes, smirk
        brow(-0.2, browY + 0.07, -0.12, 0.24); brow(0.2, browY - 0.03, 0.45, 0.24);
        for (const sx of [-1, 1]) {
          g.fillStyle = '#faf3e2'; g.beginPath(); g.ellipse(sx * 0.19, eyeY, 0.08, 0.085, 0, 0, 7); g.fill();
          g.fillStyle = ink; g.beginPath(); g.arc(sx * 0.19, eyeY, 0.04, 0, 7); g.fill();
          g.fillStyle = skin; g.fillRect(sx * 0.19 - 0.09, eyeY + 0.035, 0.18, 0.055);
          g.fillStyle = ink; g.fillRect(sx * 0.19 - 0.09, eyeY + 0.03, 0.18, 0.028);
        }
        g.strokeStyle = '#8a3a28'; g.lineWidth = 0.055; g.lineCap = 'round';
        g.beginPath(); g.arc(-0.03, 0.13, 0.16, Math.PI * 1.15, Math.PI * 1.75); g.stroke();
      } else if (mood === 'support') { // Lam defending: angry brows, wide eyes, shouting mouth
        brow(-0.2, browY, 0.55, 0.26); brow(0.2, browY, -0.55, 0.26);
        for (const sx of [-1, 1]) {
          g.fillStyle = '#faf3e2'; g.beginPath(); g.ellipse(sx * 0.19, eyeY, 0.085, 0.095, 0, 0, 7); g.fill();
          g.fillStyle = ink; g.beginPath(); g.arc(sx * 0.19 - sx * 0.02, eyeY + 0.01, 0.042, 0, 7); g.fill();
        }
        g.fillStyle = '#7a2e22'; g.beginPath(); g.ellipse(0, 0.05, 0.1, 0.12, 0, 0, 7); g.fill();
        g.fillStyle = '#f6ecd4'; g.fillRect(-0.075, 0.12, 0.15, 0.05);
      } else if (mood === 'teacher') { // stern, tired: brows up-outer, flat mouth; glasses below
        brow(-0.2, browY + 0.04, -0.3, 0.24); brow(0.2, browY + 0.04, 0.3, 0.24);
        for (const sx of [-1, 1]) { g.fillStyle = ink; g.beginPath(); g.ellipse(sx * 0.19, eyeY, 0.05, 0.06, 0, 0, 7); g.fill(); }
        g.fillRect(-0.12, 0.05, 0.24, 0.05);
        g.save(); g.translate(-0.14, 0.05); g.rotate(0.5); g.fillRect(-0.05, -0.025, 0.1, 0.05); g.restore();
        g.save(); g.translate(0.14, 0.05); g.rotate(-0.5); g.fillRect(-0.05, -0.025, 0.1, 0.05); g.restore();
      } else if (mood === 'whisper') { // small o of gossip, one brow flicked up
        brow(-0.2, browY + 0.05, -0.2, 0.22); brow(0.2, browY, 0.15, 0.22);
        for (const sx of [-1, 1]) { g.fillStyle = ink; g.beginPath(); g.ellipse(sx * 0.19, eyeY, 0.05, 0.065, 0, 0, 7); g.fill(); }
        g.fillStyle = '#8a3a28'; g.beginPath(); g.ellipse(0.05, 0.04, 0.055, 0.065, 0, 0, 7); g.fill();
      } else { // student / smile: round eyes, gentle grin arc
        brow(-0.2, browY + 0.02, -0.1, 0.22); brow(0.2, browY + 0.02, 0.1, 0.22);
        for (const sx of [-1, 1]) { g.fillStyle = ink; g.beginPath(); g.ellipse(sx * 0.19, eyeY, 0.05, 0.065, 0, 0, 7); g.fill(); }
        g.strokeStyle = '#8a3a28'; g.lineWidth = 0.05; g.lineCap = 'round';
        g.beginPath(); g.arc(0, 0.14, 0.14, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
      }
      g.fillStyle = shade(skin, -0.38); g.fillRect(-0.03, 0.18, 0.06, 0.13); // nose bridge tick
      if (glasses) {
        g.strokeStyle = '#2c2430'; g.lineWidth = 0.045;
        for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(sx * 0.19, eyeY, 0.135, 0.12, 0, 0, 7); g.stroke(); }
        g.beginPath(); g.moveTo(-0.055, eyeY + 0.02); g.lineTo(0.055, eyeY + 0.02); g.stroke();
        g.beginPath(); g.moveTo(-0.325, eyeY + 0.03); g.lineTo(-0.46, eyeY + 0.08); g.moveTo(0.325, eyeY + 0.03); g.lineTo(0.46, eyeY + 0.08); g.stroke();
      }
    });
  };
}
export function profileHeadPiece(skin, mood, hairCol) {
  // profile outline facing +x: crown, forehead, nose tip, lips, chin, jaw, back of head.
  // Shrunk around (0,0.42) so its crown stays tucked BEHIND the front head card's crown
  // from the high camera (a full-size profile finned above the hairline in rounds 1-3).
  const raw = [[-0.34, 0.02], [-0.42, 0.4], [-0.32, 0.76], [-0.08, 0.94], [0.2, 0.9], [0.34, 0.68], [0.32, 0.52], [0.47, 0.39], [0.33, 0.29], [0.41, 0.18], [0.31, 0.1], [0.37, -0.03], [0.13, -0.12], [-0.16, -0.1]];
  const pts = raw.map(([x, y]) => [x * 0.88, 0.42 + (y - 0.42) * 0.8]);
  const paint = (P) => {
    P.gradient(skin, shade(skin, -0.14), 0.4); P.felt(0.6);
    P.draw((g) => {
      g.strokeStyle = hairCol; g.lineWidth = 0.15; g.lineCap = 'round'; // hair over crown/back
      g.beginPath(); g.ellipse(-0.02, 0.44, 0.3, 0.34, 0, Math.PI * 0.5, Math.PI * 1.45); g.stroke();
      g.strokeStyle = '#221824'; g.lineWidth = 0.055; // brow
      g.beginPath(); g.moveTo(0.09, 0.53); g.lineTo(0.26, 0.5); g.stroke();
      g.fillStyle = '#221824'; g.beginPath(); g.ellipse(0.17, 0.44, 0.042, 0.055, 0, 0, 7); g.fill(); // eye
      g.fillStyle = shade(skin, -0.3); g.beginPath(); g.ellipse(-0.11, 0.36, 0.065, 0.09, 0, 0, 7); g.fill(); // ear
      g.fillStyle = mood === 'laugh' ? '#6e2418' : '#8a3a28'; // mouth at the lips
      g.beginPath(); g.ellipse(0.3, 0.18, mood === 'laugh' ? 0.07 : 0.05, mood === 'laugh' ? 0.055 : 0.032, 0.2, 0, 7); g.fill();
      if (mood === 'laugh') { g.fillStyle = '#f6ecd4'; g.fillRect(0.25, 0.21, 0.09, 0.032); }
    });
  };
  return [pts, paint];
}
function hairPaint(col) {
  return (P) => {
    P.gradient(col, shade(col, -0.35), 0.45); P.felt(0.7);
    P.draw((g) => {
      g.strokeStyle = P2.rgba(shade(col, 0.4), 0.5); g.lineWidth = 0.045;
      for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(i * 0.14, 0.1); g.lineTo(i * 0.18, 0.85); g.stroke(); }
    });
  };
}

// ============================================================================
// PERSON — T-cross paper model (front + profile per part, pivots for acting).
// mode 'stand' | 'sit' (sit adds chair, horizontal thighs, shins to the floor).
// ============================================================================
export function makePerson(H, o = {}) {
  const {
    seed = 1, scaleF = 1, mode = 'stand', mood = 'student', skin = C.skinYoung,
    hair = 'short', hairCol = '#241a20', glasses = false, chubby = false, blush = false,
    top = CL.shirtWhite, bottom = CL.trouser, aoDai = false, trim = CL.aoDaiTrim,
  } = o;
  const g = new H.THREE.Group(), body = new H.THREE.Group(); g.add(body);
  const wf = chubby ? 1.3 : 1, s = seed * 31 + 7, sitH = mode === 'sit';
  const torsoBaseY = sitH ? 0.92 : 1.0, torsoH = sitH ? 1.24 : 1.34;
  const shoulderY = torsoBaseY + torsoH - 0.14, headY = shoulderY + 0.12;
  const topPaint = (P) => {
    P.gradient(top, shade(top, -0.14), 0.35); P.felt(0.65);
    P.draw((ctx) => {
      ctx.fillStyle = trim; // collar V + placket
      ctx.beginPath(); ctx.moveTo(-0.2 * wf, torsoH - 0.02); ctx.lineTo(0.2 * wf, torsoH - 0.02); ctx.lineTo(0, torsoH - 0.34); ctx.closePath(); ctx.fill();
      ctx.fillStyle = shade(top, -0.3); ctx.fillRect(-0.035, 0.25, 0.07, torsoH - 0.55);
      ctx.fillStyle = C.bronze; sunStar(ctx, 0.3 * wf, torsoH - 0.52, 0.11, 14); // small Đông Sơn chest stamp
      ctx.fillStyle = shade(top, -0.22); ctx.fillRect(-0.5 * wf, 0.06, 1.0 * wf, 0.09);
    });
    P.marks('dot', { color: shade(top, -0.35), alpha: 0.3, size: 0.035, density: 0.35 });
  };
  const armPaint = (P) => {
    P.gradient(top, shade(top, -0.18), 0.4); P.felt(0.6);
    P.draw((ctx) => {
      ctx.fillStyle = skin; ctx.fillRect(-0.11, -0.98, 0.22, 0.42); // forearm + hand blob zone
      ctx.beginPath(); ctx.ellipse(0, -1.0, 0.12, 0.11, 0, 0, 7); ctx.fill();
      ctx.fillStyle = trim; ctx.fillRect(-0.14, -0.6, 0.28, 0.07); // cuff band
    });
  };
  // ---- legs ----
  const legs = [];
  const legPaint = (P) => {
    P.gradient(bottom, shade(bottom, -0.2), 0.35); P.felt(0.6);
    P.draw((ctx) => { ctx.fillStyle = '#2c2226'; ctx.fillRect(-0.16, 0, 0.36, 0.15); ctx.fillStyle = shade(bottom, 0.25); ctx.fillRect(-0.03, 0.15, 0.06, 0.8); });
  };
  for (const sx of [-1, 1]) {
    const hip = new H.THREE.Group(); hip.position.set(sx * 0.21 * wf, sitH ? 0.98 : 1.04, -0.08); body.add(hip);
    if (sitH) hip.rotation.x = -1.42; // thigh: hanging card swung forward to horizontal
    addCard(H, hip, [trap(0.36, 0.28, 0, 0.98), legPaint], s + legs.length, { y: -1.0, parent: hip, name: 'leg' });
    addCard(H, hip, [trap(0.3, 0.24, 0, 0.94), legPaint], s + 20 + legs.length, { y: -0.98, z: -0.17, ry: -Math.PI / 2, name: 'leg side' });
    if (sitH) { // shin hangs from the knee back to vertical
      const shin = new H.THREE.Group(); shin.position.set(0, -0.98, 0); shin.rotation.x = 1.42; hip.add(shin);
      addCard(H, shin, [trap(0.28, 0.22, 0, 0.82), legPaint], s + 40 + legs.length, { y: -0.9, name: 'shin' });
      addCard(H, shin, [trap(0.24, 0.2, 0, 0.78), legPaint], s + 50 + legs.length, { y: -0.88, z: -0.15, ry: -Math.PI / 2, name: 'shin side' });
    }
    legs.push(hip);
  }
  // ---- torso ----
  addCard(H, body, [trap(1.02 * wf, 0.86 * wf, 0, torsoH), topPaint], s + 2, { y: torsoBaseY, z: 0.09, name: 'torso front' });
  addCard(H, body, [trap(0.52, 0.56, 0, torsoH - 0.04), (P) => { P.gradient(shade(top, -0.08), shade(top, -0.24), 0.35); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = trim; ctx.fillRect(-0.05, 0.3, 0.12, torsoH - 0.5); }); }], s + 3, { y: torsoBaseY + 0.02, z: -0.27, ry: -Math.PI / 2, name: 'torso side' });
  if (aoDai) { // long tunic panel over the hips/thighs, side slits + hem band printed
    const hemY = sitH ? 0.62 : 0.4;
    addCard(H, body, [trap(1.14 * wf, 0.96 * wf, 0, torsoBaseY + torsoH - hemY - 0.3), (P) => {
      P.gradient(top, shade(top, -0.12), 0.35); P.felt(0.65);
      P.draw((ctx) => {
        ctx.fillStyle = trim; ctx.fillRect(-0.57 * wf, 0.02, 1.14 * wf, 0.1);
        ctx.beginPath(); ctx.moveTo(-0.57 * wf, 0); ctx.lineTo(-0.4 * wf, 0); ctx.lineTo(-0.47 * wf, 0.42); ctx.closePath(); ctx.fill();
        ctx.beginPath(); ctx.moveTo(0.57 * wf, 0); ctx.lineTo(0.4 * wf, 0); ctx.lineTo(0.47 * wf, 0.42); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = shade(top, -0.35); ctx.lineWidth = 0.04; ctx.beginPath(); ctx.moveTo(-0.47 * wf, 0.42); ctx.lineTo(-0.47 * wf, 0.9); ctx.moveTo(0.47 * wf, 0.42); ctx.lineTo(0.47 * wf, 0.9); ctx.stroke();
      });
    }], s + 34, { y: hemY, z: 0.12, name: 'ao dai panel' });
  } else if (!sitH) { // shirt hem band over trouser tops
    addCard(H, body, [trap(1.04 * wf, 0.94 * wf, 0, 0.34), (P) => { P.gradient(bottom, shade(bottom, -0.15), 0.4); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = shade(bottom, 0.3); ctx.fillRect(-0.52 * wf, 0.26, 1.04 * wf, 0.08); }); }], s + 34, { y: 0.86, z: 0.1, name: 'hem' });
  }
  // ---- chair (seated only; stays square while the body twists) ----
  if (sitH) {
    const chairPaint = (P) => { P.gradient('#9a7448', '#6e4f2c', 0.4); P.felt(0.65); P.draw((ctx) => { ctx.fillStyle = '#4a3319'; for (const yy of [0.62, 0.34]) ctx.fillRect(-0.6, yy, 1.2, 0.09); }); };
    const seat = addCard(H, g, [rectPts(1.3, 1.1), (P) => { P.gradient('#a87f4e', '#7d5a34', 0.4); P.felt(0.65); }], s + 60, { y: 0.9, z: 0.05, rx: -Math.PI / 2, back: 'kraft', name: 'chair seat' });
    seat.position.z = 0.6; // card extends -z after rx: centre the seat on the hips
    addCard(H, g, [rectPts(1.24, 1.02), chairPaint], s + 61, { y: 0.92, z: -0.52, name: 'chair back' });
    for (const sx of [-1, 1]) addCard(H, g, [trap(1.05, 0.95, 0, 0.9), (P) => { P.gradient('#7d5a34', '#54381f', 0.4); }], s + 62 + (sx > 0 ? 1 : 0), { x: sx * 0.58, z: 0.08, ry: -Math.PI / 2, back: 'kraft', name: 'chair side' });
  }
  // ---- head ----
  const headG = new H.THREE.Group(); headG.position.set(0, headY, 0.02); body.add(headG);
  const headCard = addCard(H, headG, [ell(0, 0.44, 0.48, 0.5, 26), facePaintLocal(skin, mood, { glasses, blush })], s + 6, { z: 0.1, name: 'head front' });
  if (chubby) headCard.scale.set(1.14, 1.04, 1);
  addCard(H, headG, profileHeadPiece(skin, mood, hairCol), s + 7, { z: -0.24, ry: -Math.PI / 2, name: 'head profile' });
  // hair: a crescent band hugging the crown (a disc cap read as a flat hat from above)
  const hp = hairPaint(hairCol);
  const crownBand = [[-0.49, 0.38], [-0.47, 0.7], [-0.28, 0.92], [0, 1.0], [0.28, 0.92], [0.47, 0.7], [0.49, 0.38], [0.35, 0.44], [0.32, 0.68], [0.12, 0.82], [-0.12, 0.82], [-0.32, 0.68], [-0.35, 0.44]];
  const sideHair = [[0, 0], [0.11, 0.25], [0.12, 0.6], [0.06, 0.88], [0, 0.95], [-0.06, 0.88], [-0.12, 0.6], [-0.11, 0.25]];
  const backHair = [[-0.4, 0], [0.4, 0], [0.38, 0.55], [0.2, 0.82], [0, 0.88], [-0.2, 0.82], [-0.38, 0.55]];
  let tail = null;
  if (hair === 'spiky') {
    addCard(H, headG, [[[-0.48, 0.5], [-0.4, 0.82], [-0.24, 0.7], [-0.12, 0.95], [0.04, 0.72], [0.18, 0.93], [0.3, 0.7], [0.43, 0.8], [0.48, 0.5], [0.3, 0.58], [0, 0.64], [-0.3, 0.58]], hp], s + 8, { z: 0.16, name: 'spiky hair' });
  } else {
    addCard(H, headG, [crownBand, hp], s + 8, { z: 0.16, name: 'hair crown' });
  }
  if (hair === 'bob') {
    for (const sx of [-1, 1]) addCard(H, headG, [sideHair, hp], s + 9 + (sx > 0 ? 1 : 0), { x: sx * 0.44, y: -0.32, z: 0.14, rz: sx * -0.05, name: 'bob side' });
    addCard(H, headG, [backHair, hp], s + 11, { y: -0.36, z: -0.32, name: 'bob back' });
  } else if (hair === 'bun') {
    addCard(H, headG, [ell(0, 0.16, 0.16, 0.14, 16), hp], s + 9, { y: 0.88, z: -0.02, name: 'bun' });
    addCard(H, headG, [trap(0.68, 0.5, 0, 0.5), hp], s + 11, { y: 0.3, z: -0.32, name: 'bun back' });
  } else if (hair === 'ponytail') {
    addCard(H, headG, [backHair, hp], s + 12, { y: -0.3, z: -0.31, name: 'ponytail back mass' });
    tail = new H.THREE.Group(); tail.position.set(0, 0.74, -0.3); tail.rotation.set(0.32, 0, 0.16); headG.add(tail);
    addCard(H, tail, [[[0, 0], [0.16, -0.42], [0.1, -0.95], [0, -1.12], [-0.1, -0.95], [-0.16, -0.42]], hp], s + 9, { name: 'ponytail' });
  } else if (hair === 'long') {
    for (const sx of [-1, 1]) addCard(H, headG, [sideHair, hp], s + 9 + (sx > 0 ? 1 : 0), { x: sx * 0.44, y: -0.22, z: 0.12, name: 'long side' });
    addCard(H, headG, [backHair, hp], s + 11, { y: -0.28, z: -0.32, name: 'long back' });
  }
  // ---- arms ----
  const arms = [];
  for (const sx of [-1, 1]) {
    const sh = new H.THREE.Group(); sh.position.set(sx * 0.54 * wf, shoulderY, 0.05); body.add(sh);
    addCard(H, sh, [[[-0.15, 0.1], [0.15, 0.1], [0.12, -0.55], [0.1, -0.95], [0, -1.04], [-0.1, -0.95], [-0.12, -0.55]], armPaint], s + 12 + arms.length, { z: 0.09, name: 'arm front' });
    addCard(H, sh, [[[-0.1, 0.08], [0.1, 0.08], [0.08, -0.9], [0, -0.98], [-0.08, -0.9]], (P) => { P.gradient(shade(top, -0.1), shade(top, -0.26), 0.4); P.felt(0.6); P.draw((ctx) => { ctx.fillStyle = skin; ctx.beginPath(); ctx.ellipse(0, -0.92, 0.09, 0.09, 0, 0, 7); ctx.fill(); }); }], s + 22 + arms.length, { z: -0.16, ry: -Math.PI / 2, name: 'arm side' });
    arms.push(sh);
  }
  g.scale.setScalar(scaleF);
  g.userData.parts = { body, headG, armL: arms[0], armR: arms[1], legs, tail };
  return g;
}

// ============================================================================
// DESK UNIT — wooden-top student desk with the school-day dressing on it:
// an ink-lined exercise sheet (flutter pivot), a book stack, a water bottle,
// a pencil case, and a backpack leaning at the side.
// ============================================================================
export function bottlePiece(h = 0.62) {
  const pts = [[-0.11, 0], [0.11, 0], [0.13, h * 0.62], [0.07, h * 0.82], [0.07, h], [-0.07, h], [-0.07, h * 0.82], [-0.13, h * 0.62]];
  const paint = (P) => {
    P.gradient('#7fb0c9', '#4a7d99', 0.4); P.felt(0.5);
    P.draw((g) => { g.fillStyle = '#e8f2f6'; g.fillRect(-0.13, h * 0.3, 0.26, h * 0.3); g.fillStyle = '#2c4a5e'; g.fillRect(-0.07, h * 0.98, 0.14, 0.05); g.fillStyle = P2.rgba('#ffffff', 0.65); g.fillRect(-0.08, h * 0.1, 0.05, h * 0.5); });
  };
  return [pts, paint];
}
export function backpackPiece(w = 0.85, h = 1.05, col = '#7a4a8a') {
  const pts = [[-w / 2, 0.06], [w / 2, 0.06], [w * 0.46, h * 0.72], [w * 0.3, h], [-w * 0.3, h], [-w * 0.46, h * 0.72]];
  const paint = (P) => {
    P.gradient(col, shade(col, -0.25), 0.4); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = shade(col, -0.35); g.fillRect(-w * 0.46, h * 0.58, w * 0.92, h * 0.1); // flap
      g.fillStyle = shade(col, 0.35); g.fillRect(-w * 0.3, h * 0.16, w * 0.6, h * 0.3); // front pocket
      g.strokeStyle = shade(col, -0.5); g.lineWidth = 0.05; g.beginPath(); g.arc(0, h * 0.98, w * 0.22, Math.PI * 0.15, Math.PI * 0.85); g.stroke(); // handle
      g.fillStyle = shade(col, 0.45); g.fillRect(-w * 0.46, h * 0.58, w * 0.92, 0.055); // flap trim
    });
  };
  return [pts, paint];
}
const PACK_COLS = ['#8a5aa8', '#4a80a8', '#c0503a', '#4a9468', '#d89a44', '#6a7fae'];
export function essayFolderPiece(w = 1.15, h = 1.5) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient(CL.essayRed, CL.essayDark, 0.35); P.felt(0.65);
    P.layer((g) => { g.fillStyle = '#f4ecd8'; g.fillRect(-w * 0.34, h * 0.16, w * 0.68, h * 0.72); }, '#f4ecd8', { lip: 0.6 }); // essay page
    P.draw((g) => {
      g.strokeStyle = P2.rgba('#3a3644', 0.75); g.lineWidth = 0.035;
      for (let yy = h * 0.76; yy > h * 0.28; yy -= h * 0.09) { g.beginPath(); g.moveTo(-w * 0.26, yy); g.lineTo(w * 0.26 - (yy % 0.3) * 0.2, yy); g.stroke(); }
      g.fillStyle = '#f4ecd8'; g.fillRect(-w * 0.3, h * 0.86, w * 0.6, h * 0.09); // title label
      g.strokeStyle = '#7e241b'; g.lineWidth = 0.04; g.strokeRect(-w * 0.3, h * 0.86, w * 0.6, h * 0.09);
      g.fillStyle = C.gold; sunStar(g, w * 0.34, h * 0.88, w * 0.09, 14); // stamp
      g.fillStyle = P2.rgba('#f4ecd8', 0.85); g.fillRect(-w * 0.44, h * 0.06, w * 0.88, 0.05); // spine band
    });
    P.marks('dot', { color: shade(CL.essayRed, -0.4), alpha: 0.3, size: 0.04, density: 0.4 });
  };
  return [pts, paint];
}
export function featherPiece(len = 1.1) {
  const pts = [[0, 0], [0.16 * len, len * 0.35], [0.15 * len, len * 0.75], [0, len], [-0.15 * len, len * 0.75], [-0.16 * len, len * 0.35]];
  const paint = (P) => {
    P.gradient('#f6f1e2', '#ddd2b8', 0.5); P.felt(0.5);
    P.draw((g) => {
      g.strokeStyle = '#9a8a68'; g.lineWidth = 0.05; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, len); g.stroke();
      g.strokeStyle = P2.rgba('#9a8a68', 0.6); g.lineWidth = 0.03;
      for (let yy = len * 0.2; yy < len * 0.9; yy += len * 0.12) { g.beginPath(); g.moveTo(0, yy); g.lineTo(len * 0.13, yy + len * 0.07); g.moveTo(0, yy); g.lineTo(-len * 0.13, yy + len * 0.07); g.stroke(); }
    });
  };
  return [pts, paint];
}
export function makeDeskUnit(H, { seed = 1, packCol = null } = {}) {
  const g = new H.THREE.Group(), s = seed * 41 + 3;
  const topPaint = (P) => {
    P.gradient(CL.deskWood, shade(CL.deskWood, -0.18), 0.3); P.felt(0.65);
    P.draw((ctx) => {
      ctx.strokeStyle = P2.rgba(CL.deskEdge, 0.55); ctx.lineWidth = 0.045;
      for (const yy of [0.3, 0.6, 0.9]) { ctx.beginPath(); ctx.moveTo(-1.25, yy); ctx.lineTo(1.25, yy); ctx.stroke(); }
      ctx.fillStyle = P2.rgba('#3a3644', 0.4);
      for (const [ix, iy] of [[-0.7, 0.4], [0.5, 0.8], [0.9, 0.2]]) { ctx.beginPath(); ctx.ellipse(ix, iy, 0.12, 0.07, 0.4, 0, 7); ctx.fill(); } // ink stains
    });
  };
  const sidePaint = (P) => {
    P.gradient(CL.deskWoodDark, shade(CL.deskWoodDark, -0.25), 0.4); P.felt(0.7);
    P.draw((ctx) => { ctx.strokeStyle = P2.rgba('#d8c9a4', 0.5); ctx.lineWidth = 0.06; ctx.strokeRect(-0.42, 0.25, 0.84, 0.95); ctx.fillStyle = '#4a4038'; for (const [bx, by] of [[-0.42, 0.25], [0.42, 0.25], [-0.42, 1.2], [0.42, 1.2]]) { ctx.beginPath(); ctx.arc(bx, by, 0.05, 0, 7); ctx.fill(); } });
  };
  const desktop = addCard(H, g, [rectPts(2.5, 1.2), topPaint], s + 1, { y: 1.52, z: 0.6, rx: -Math.PI / 2, back: 'kraft', name: 'desktop' });
  for (const sx of [-1, 1]) addCard(H, g, [rectPts(1.05, 1.44), sidePaint], s + 2 + (sx > 0 ? 1 : 0), { x: sx * 1.12, ry: -Math.PI / 2, back: 'kraft', name: 'desk side' });
  addCard(H, g, [rectPts(2.3, 0.16), (P) => { P.gradient(CL.deskEdge, shade(CL.deskEdge, -0.2), 0.4); }], s + 4, { y: 1.34, z: 0.62, name: 'desk edge band' });
  const shelf = addCard(H, g, [rectPts(2.15, 0.95), (P) => { P.gradient(shade(CL.deskWood, -0.3), shade(CL.deskWood, -0.45), 0.4); }], s + 5, { y: 0.68, z: 0.45, rx: -Math.PI / 2, back: 'kraft', name: 'desk shelf' });
  // items on top
  const sheetPivot = new H.THREE.Group(); sheetPivot.position.set(-0.55, 1.53, 0.42); g.add(sheetPivot);
  addCard(H, sheetPivot, [rectPts(0.9, 1.05), (P) => {
    P.gradient('#f6f1e2', '#e6dcc4', 0.4); P.felt(0.5);
    P.draw((ctx) => {
      ctx.fillStyle = CL.essayRed; ctx.fillRect(-0.45, 0.92, 0.9, 0.13);
      ctx.strokeStyle = P2.rgba('#3a3644', 0.7); ctx.lineWidth = 0.035;
      for (let yy = 0.78; yy > 0.14; yy -= 0.11) { ctx.beginPath(); ctx.moveTo(-0.34, yy); ctx.lineTo(0.3 - ((yy * 7) % 0.22), yy); ctx.stroke(); }
    });
  }], s + 6, { z: 0.42, rx: -Math.PI / 2, name: 'exercise sheet' });
  const stackCols = ['#7a4a8a', '#3f6b8a', '#b03a2c'];
  const bookGrp = new H.THREE.Group(); bookGrp.position.set(0.78, 1.53, -0.12); bookGrp.rotation.y = 0.18; g.add(bookGrp);
  stackCols.forEach((bc, i) => {
    addCard(H, bookGrp, [rectPts(0.72 - i * 0.05, 0.95 - i * 0.06), (P) => {
      P.gradient(bc, shade(bc, -0.2), 0.4); P.felt(0.6);
      P.draw((ctx) => { ctx.fillStyle = '#f4ecd8'; ctx.fillRect(-0.3, 0.12, 0.6, 0.68); ctx.strokeStyle = shade(bc, -0.4); ctx.lineWidth = 0.04; for (let yy = 0.66; yy > 0.24; yy -= 0.1) { ctx.beginPath(); ctx.moveTo(-0.22, yy); ctx.lineTo(0.2, yy); ctx.stroke(); } });
    }], s + 10 + i, { y: i * 0.045, z: 0.45, rx: -Math.PI / 2, name: 'book' });
  });
  const bottleGrp = new H.THREE.Group(); bottleGrp.position.set(-1.02, 1.52, -0.32); g.add(bottleGrp);
  addCard(H, bottleGrp, bottlePiece(), s + 14, { name: 'bottle front' });
  addCard(H, bottleGrp, bottlePiece(), s + 15, { z: -0.12, ry: -Math.PI / 2, name: 'bottle side' });
  addCard(H, g, [rectPts(0.62, 0.2), (P) => { P.gradient('#c98a3a', '#9a6526', 0.4); P.draw((ctx) => { ctx.fillStyle = '#e8c98a'; ctx.fillRect(-0.24, 0.05, 0.48, 0.1); }); }], s + 16, { x: 0.15, y: 1.53, z: 0.38, rx: -Math.PI / 2, name: 'pencil case' });
  addCard(H, g, backpackPiece(0.8, 1.0, packCol || PACK_COLS[seed % PACK_COLS.length]), s + 17, { x: -1.38, z: 0.52, ry: 0.18, rx: -0.1, name: 'backpack' });
  g.userData.parts = { sheets: [sheetPivot] };
  return g;
}
export function makeTeacherDesk(H, { seed = 5 } = {}) {
  const g = new H.THREE.Group(), s = seed * 41 + 9;
  addCard(H, g, [rectPts(3.6, 1.25), (P) => { P.gradient(CL.deskWood, shade(CL.deskWood, -0.16), 0.3); P.felt(0.65); P.draw((ctx) => { ctx.strokeStyle = P2.rgba(CL.deskEdge, 0.5); ctx.lineWidth = 0.05; for (const yy of [0.42, 0.83]) { ctx.beginPath(); ctx.moveTo(-1.8, yy); ctx.lineTo(1.8, yy); ctx.stroke(); } }); }], s + 1, { y: 1.52, z: 0.62, rx: -Math.PI / 2, back: 'kraft', name: 'teacher desktop' });
  addCard(H, g, [rectPts(3.5, 1.42), (P) => {
    P.gradient(CL.deskWoodDark, shade(CL.deskWoodDark, -0.22), 0.4); P.felt(0.7);
    P.draw((ctx) => {
      for (const dx of [-1.15, 0, 1.15]) {
        ctx.strokeStyle = P2.rgba('#e8d9b0', 0.75); ctx.lineWidth = 0.05; ctx.strokeRect(dx - 0.48, 0.62, 0.96, 0.62);
        ctx.beginPath(); ctx.arc(dx, 0.8, 0.07, 0, 7); ctx.fillStyle = C.gold; ctx.fill();
      }
      ctx.fillStyle = P2.rgba('#e8d9b0', 0.5); ctx.fillRect(-1.65, 0.18, 3.3, 0.08);
    });
  }], s + 2, { y: 0.06, z: 0.58, name: 'teacher desk front' });
  for (const sx of [-1, 1]) addCard(H, g, [rectPts(1.15, 1.44), (P) => { P.gradient(shade(CL.deskWoodDark, -0.1), shade(CL.deskWoodDark, -0.3), 0.4); }], s + 3 + (sx > 0 ? 1 : 0), { x: sx * 1.66, ry: -Math.PI / 2, back: 'kraft', name: 'teacher desk side' });
  // standing red grade book (sổ điểm) + open register at the back edge
  addCard(H, g, [rectPts(0.95, 1.25), (P) => {
    P.gradient(CL.essayRed, CL.essayDark, 0.35); P.felt(0.65);
    P.draw((ctx) => { ctx.fillStyle = '#f4ecd8'; ctx.fillRect(-0.32, 0.55, 0.64, 0.5); ctx.fillStyle = C.gold; sunStar(ctx, 0, 0.32, 0.16, 14); ctx.strokeStyle = '#7e241b'; ctx.lineWidth = 0.04; ctx.strokeRect(-0.32, 0.55, 0.64, 0.5); });
  }], s + 5, { x: -1.25, y: 1.52, z: -0.35, ry: 0.22, name: 'grade book' });
  const regGrp = new H.THREE.Group(); regGrp.position.set(0.35, 1.54, 0.1); regGrp.rotation.y = -0.12; g.add(regGrp);
  addCard(H, regGrp, [rectPts(1.7, 1.1), (P) => {
    P.gradient('#f6f1e2', '#e2d6ba', 0.4); P.felt(0.5);
    P.draw((ctx) => { ctx.strokeStyle = P2.rgba('#8a7a5a', 0.7); ctx.lineWidth = 0.035; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 1.1); ctx.stroke(); for (let yy = 0.18; yy < 1.05; yy += 0.13) { ctx.beginPath(); ctx.moveTo(-0.8, yy); ctx.lineTo(0.78, yy); ctx.stroke(); } });
  }], s + 6, { z: 0.5, rx: -Math.PI / 2, name: 'register' });
  // little hand bell (dome card, cross pair)
  const bellGrp = new H.THREE.Group(); bellGrp.position.set(1.35, 1.52, -0.3); g.add(bellGrp);
  const bellPts = [[-0.22, 0], [0.22, 0], [0.2, 0.18], [0.08, 0.3], [0.05, 0.42], [-0.05, 0.42], [-0.08, 0.3], [-0.2, 0.18]];
  const bellPaint = (P) => { P.gradient('#c9a45c', '#8a6a30', 0.4); P.felt(0.5); P.draw((ctx) => { ctx.fillStyle = '#54381f'; ctx.fillRect(-0.05, 0.42, 0.1, 0.16); }); };
  addCard(H, bellGrp, [bellPts, bellPaint], s + 7, { name: 'bell' });
  addCard(H, bellGrp, [bellPts, bellPaint], s + 8, { z: -0.1, ry: -Math.PI / 2, name: 'bell side' });
  // cup of pens
  const cupGrp = new H.THREE.Group(); cupGrp.position.set(1.5, 1.52, 0.3); g.add(cupGrp);
  addCard(H, cupGrp, [trap(0.4, 0.3, 0, 0.42), (P) => { P.gradient('#7fa3b8', '#4a6d82', 0.4); P.draw((ctx) => { for (const [px, pc] of [[-0.1, '#b03a2c'], [0, '#232028'], [0.1, '#3f6b8a']]) { ctx.strokeStyle = pc; ctx.lineWidth = 0.045; ctx.beginPath(); ctx.moveTo(px, 0.35); ctx.lineTo(px * 1.7, 0.78); ctx.stroke(); } }); }], s + 9, { name: 'pen cup' });
  g.userData.parts = { sheets: [] };
  return g;
}

// ============================================================================
// WALL DRESSING — ground-anchored stage flats (lower section paints as wall)
// ============================================================================
export function classWallPiece(w = 70, h = 15) {
  const pts = rectPts(w, h);
  const paint = (P) => {
    P.gradient(CL.wall, CL.wallDark, 0.25); P.felt(0.7);
    P.marks('dot', { color: shade(CL.wall, -0.25), alpha: 0.35, size: 0.06, density: 0.5 });
    P.draw((g) => {
      g.fillStyle = CL.wainscot; g.fillRect(-w / 2, 0, w, 2.1); // green wainscot like VN school walls
      g.fillStyle = CL.wainscotLine; g.fillRect(-w / 2, 2.1, w, 0.14);
      g.fillStyle = shade(CL.wainscot, -0.25); g.fillRect(-w / 2, 0, w, 0.35);
      g.fillStyle = CL.friezeRed; g.fillRect(-w / 2, h - 2.9, w, 1.5); // Đông Sơn motif frieze band
      g.fillStyle = C.gold; g.fillRect(-w / 2, h - 1.4, w, 0.12); g.fillRect(-w / 2, h - 2.98, w, 0.12);
      g.strokeStyle = P2.rgba(shade(CL.wall, -0.4), 0.4); g.lineWidth = 0.06;
      for (let x = -w / 2 + 8; x < w / 2; x += 8) { g.beginPath(); g.moveTo(x, 2.24); g.lineTo(x, h - 2.9); g.stroke(); }
    });
    P.draw((g) => { // sun-star + bird row in the frieze
      g.fillStyle = '#e8c98a';
      for (let x = -w / 2 + 2.4; x < w / 2 - 2; x += 4.8) {
        sunStar(g, x, h - 2.15, 0.52, 14);
        g.fillStyle = '#e8c98a'; bird(g, x + 2.4, h - 2.15, 0.3, 0.2);
        g.fillStyle = '#e8c98a';
      }
    });
  };
  return [pts, paint];
}
export function chalkboardPiece(w = 15, h = 5.0) {
  const base = 2.3, pts = rectPts(w, base + h);
  const paint = (P) => {
    P.gradient(CL.wall, shade(CL.wall, -0.08), 0.3); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = CL.wainscot; g.fillRect(-w / 2, 0, w, 2.1); g.fillStyle = CL.wainscotLine; g.fillRect(-w / 2, 2.1, w, 0.14);
      g.fillStyle = CL.deskWoodDark; g.fillRect(-w / 2 - 0.2, base - 0.25, w + 0.4, h + 0.5); // wooden frame
      g.fillStyle = CL.boardGreen; g.fillRect(-w / 2 + 0.25, base + 0.2, w - 0.5, h - 0.4);
      g.fillStyle = shade(CL.boardGreen, -0.22); g.fillRect(-w / 2 + 0.25, base + 0.2, w - 0.5, 0.5);
      g.fillStyle = CL.deskWood; g.fillRect(-w / 2 - 0.2, base - 0.42, w + 0.4, 0.2); // chalk tray
      g.fillStyle = '#f2efe0'; g.fillRect(-w / 2 + 1.2, base - 0.34, 0.5, 0.09); g.fillRect(-w / 2 + 1.9, base - 0.34, 0.4, 0.09);
      g.fillStyle = '#5a3a78'; g.fillRect(w / 2 - 1.6, base - 0.38, 0.7, 0.18); // eraser
    });
    P.draw((g) => { // chalk writing lines + a chalk sun-star + goose-feather trail (Mỵ Châu's dấu lông ngỗng)
      const ch = P2.rgba(CL.chalk, 0.82);
      g.strokeStyle = ch; g.lineWidth = 0.07; g.lineCap = 'round';
      for (let r = 0; r < 6; r++) {
        const y = base + h - 0.85 - r * 0.62, x0 = -w / 2 + 0.9, x1 = w / 2 - 4.6 - (r % 3) * 0.8;
        g.beginPath(); g.moveTo(x0, y);
        for (let x = x0; x < x1; x += 0.45) g.lineTo(x, y + Math.sin(x * 2.4 + r * 2) * 0.07);
        g.stroke();
      }
      g.fillStyle = ch; sunStar(g, w / 2 - 1.7, base + h - 1.15, 0.62, 14); // chalk Đông Sơn sun
      g.strokeStyle = ch; g.lineWidth = 0.08; g.beginPath(); g.arc(w / 2 - 1.7, base + h - 1.15, 0.85, 0, 7); g.stroke();
      g.lineWidth = 0.06; // feather trail: little white feathers drifting diagonally
      for (let i = 0; i < 6; i++) {
        const fx = -w / 2 + 1.6 + i * 1.15, fy = base + 0.85 + i * 0.34;
        g.save(); g.translate(fx, fy); g.rotate(0.7);
        g.beginPath(); g.ellipse(0, 0, 0.3, 0.13, 0, 0, 7); g.stroke();
        g.beginPath(); g.moveTo(-0.3, 0); g.lineTo(0.32, 0); g.stroke(); g.restore();
      }
      g.beginPath(); // one big chalk feather
      g.save(); g.translate(w / 2 - 2.2, base + 1.5); g.rotate(-0.5);
      g.beginPath(); g.ellipse(0, 0, 1.25, 0.42, 0, 0, 7); g.stroke();
      g.beginPath(); g.moveTo(-1.2, 0); g.lineTo(1.3, 0); g.stroke(); g.restore();
    });
    P.marks('dot', { color: P2.rgba('#ffffff', 0.4), alpha: 0.25, size: 0.05, density: 0.3, region: { x0: -w / 2 + 0.3, y0: base + 0.3, x1: w / 2 - 0.3, y1: base + h - 0.2 } });
  };
  return [pts, paint];
}
export function windowPiece(w = 4.8, h = 6.2) {
  const base = 2.4, pts = rectPts(w, base + h);
  const paint = (P) => {
    P.gradient(CL.wall, shade(CL.wall, -0.06), 0.3); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = CL.wainscot; g.fillRect(-w / 2, 0, w, 2.1); g.fillStyle = CL.wainscotLine; g.fillRect(-w / 2, 2.1, w, 0.14);
      const y0 = base, y1 = base + h;
      const grad = g.createLinearGradient(0, y0, 0, y1); grad.addColorStop(0, '#fbeec4'); grad.addColorStop(1, '#eccf92');
      g.fillStyle = CL.deskWoodDark; g.fillRect(-w / 2 - 0.18, y0 - 0.18, w + 0.36, h + 0.36);
      g.fillStyle = grad; g.fillRect(-w / 2 + 0.15, y0 + 0.15, w - 0.3, h - 0.3);
      // bamboo leaves outside the glass (dark green silhouettes, layered)
      g.fillStyle = P2.rgba('#4a6b3a', 0.75);
      for (let i = 0; i < 9; i++) {
        const lx = -w / 2 + 0.5 + (i % 3) * (w - 1) / 2 + Math.sin(i * 7) * 0.3, ly = y0 + 0.7 + Math.floor(i / 3) * h * 0.3;
        g.save(); g.translate(lx, ly); g.rotate(-0.6 + (i % 4) * 0.35);
        g.beginPath(); g.ellipse(0, 0, 0.85, 0.2, 0, 0, 7); g.fill(); g.restore();
      }
      g.strokeStyle = '#6e4f2c'; g.lineWidth = 0.12; // mullions
      g.beginPath(); g.moveTo(0, y0 + 0.15); g.lineTo(0, y1 - 0.15); g.moveTo(-w / 2 + 0.15, y0 + h / 2); g.lineTo(w / 2 - 0.15, y0 + h / 2); g.stroke();
      g.fillStyle = CL.deskWood; g.fillRect(-w / 2 - 0.3, y0 - 0.38, w + 0.6, 0.22); // sill
      // teal curtains at both sides
      for (const sx of [-1, 1]) {
        g.fillStyle = '#4a7d78'; g.fillRect(sx > 0 ? w / 2 - 0.85 : -w / 2, y0 - 0.1, 0.85, h + 0.2);
        g.strokeStyle = P2.rgba('#2e524e', 0.7); g.lineWidth = 0.07;
        for (let fx = 0.2; fx < 0.85; fx += 0.22) { const x0 = sx > 0 ? w / 2 - fx : -w / 2 + fx; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + sx * 0.04, y1); g.stroke(); }
      }
    });
  };
  return [pts, paint];
}
export function flagPiece() {
  // pole strip from the floor + the red flag with a gold star at the top (ground-anchored flat)
  const pts = [[-1.75, 0], [-1.48, 0], [-1.48, 7.7], [1.85, 7.7], [1.85, 9.75], [-1.75, 9.75]];
  const paint = (P) => {
    P.gradient(CL.wall, shade(CL.wall, -0.05), 0.3); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = CL.wainscot; g.fillRect(-1.75, 0, 3.6, 2.1); g.fillStyle = CL.wainscotLine; g.fillRect(-1.75, 2.1, 3.6, 0.14);
      g.fillStyle = '#6e4f2c'; g.fillRect(-1.75, 0, 0.27, 9.75); // pole
      g.fillStyle = C.gold; g.beginPath(); g.arc(-1.62, 9.85, 0.13, 0, 7); g.fill();
      g.fillStyle = '#c03a2c'; g.fillRect(-1.48, 7.7, 3.33, 2.05); // flag cloth
      g.strokeStyle = P2.rgba('#8a2418', 0.6); g.lineWidth = 0.06;
      for (let x = -1.2; x < 1.8; x += 0.4) { g.beginPath(); g.moveTo(x, 7.7); g.lineTo(x - 0.08, 9.75); g.stroke(); } // cloth folds
      g.fillStyle = '#e9b93a'; star5(g, 0.35, 8.72, 0.62);
      g.fillStyle = '#e9b93a'; for (let x = -1.35; x < 1.8; x += 0.22) g.fillRect(x, 7.7, 0.1, 0.18); // fringe
    });
  };
  return [pts, paint];
}
export function bulletinPiece(w = 5.4, h = 3.2) {
  const base = 2.2, pts = rectPts(w, base + h);
  const paint = (P) => {
    P.gradient(CL.wall, shade(CL.wall, -0.06), 0.3); P.felt(0.7);
    P.draw((g) => {
      g.fillStyle = CL.wainscot; g.fillRect(-w / 2, 0, w, 2.1); g.fillStyle = CL.wainscotLine; g.fillRect(-w / 2, 2.1, w, 0.14);
      g.fillStyle = CL.deskWoodDark; g.fillRect(-w / 2 - 0.15, base - 0.15, w + 0.3, h + 0.3);
      g.fillStyle = '#c9a878'; g.fillRect(-w / 2 + 0.12, base + 0.12, w - 0.24, h - 0.24); // cork
    });
    P.draw((g) => { // pinned essays + a Đông Sơn drum poster
      const papers = [[-w / 2 + 0.5, base + h - 1.15, 1.15, 0.95, '#f4ecd8'], [-w / 2 + 1.95, base + h - 0.6, 1.0, 0.8, '#efe4cc'], [-w / 2 + 2.15, base + 0.45, 1.1, 0.9, '#f4ecd8']];
      for (const [px, py, pw, ph, pc] of papers) {
        g.fillStyle = pc; g.fillRect(px, py, pw, ph);
        g.strokeStyle = CL.essayRed; g.lineWidth = 0.05; g.strokeRect(px + 0.07, py + 0.07, pw - 0.14, ph - 0.14);
        g.strokeStyle = P2.rgba('#3a3644', 0.65); g.lineWidth = 0.035;
        for (let yy = py + ph - 0.28; yy > py + 0.22; yy -= 0.13) { g.beginPath(); g.moveTo(px + 0.18, yy); g.lineTo(px + pw - 0.2 - (yy % 0.4) * 0.2, yy); g.stroke(); }
        g.fillStyle = '#b03a2c'; g.beginPath(); g.arc(px + pw / 2, py + ph - 0.02, 0.06, 0, 7); g.fill();
      }
      const dx = w / 2 - 1.05, dy = base + h / 2 + 0.35; // drum poster stamp
      g.fillStyle = C.bronzeDark; g.beginPath(); g.arc(dx, dy, 0.78, 0, 7); g.fill();
      g.fillStyle = shade(C.bronzeDark, 0.2); g.beginPath(); g.arc(dx, dy, 0.62, 0, 7); g.fill();
      g.fillStyle = C.bronzePale; sunStar(g, dx, dy, 0.3, 14);
      g.fillStyle = C.bronzeDark; g.beginPath(); g.arc(dx, dy, 0.1, 0, 7); g.fill();
      g.fillStyle = C.bronzePale;
      for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2 + 0.4; bird(g, dx + Math.cos(a) * 0.47, dy + Math.sin(a) * 0.47, 0.1, a + Math.PI / 2); }
    });
  };
  return [pts, paint];
}
export function makeCabinet(H, { seed = 3 } = {}) {
  const g = new H.THREE.Group(), s = seed * 37 + 5;
  addCard(H, g, [rectPts(5.2, 2.5), (P) => {
    P.gradient(CL.deskWoodDark, shade(CL.deskWoodDark, -0.2), 0.4); P.felt(0.7);
    P.draw((ctx) => {
      ctx.strokeStyle = P2.rgba('#e8d9b0', 0.8); ctx.lineWidth = 0.06;
      for (const dx of [-1.7, 0, 1.7]) { ctx.strokeRect(dx - 0.72, 0.35, 1.44, 1.8); ctx.beginPath(); ctx.arc(dx, 1.25, 0.09, 0, 7); ctx.fillStyle = C.gold; ctx.fill(); }
    });
  }], s + 1, { y: 0.05, z: 0.3, name: 'cabinet front' });
  addCard(H, g, [rectPts(5.4, 1.15), (P) => { P.gradient(CL.deskWood, shade(CL.deskWood, -0.15), 0.35); }], s + 2, { y: 2.56, z: 0.85, rx: -Math.PI / 2, back: 'kraft', name: 'cabinet top' });
  const cols = ['#b03a2c', '#3f6b8a', '#3f7d5a', '#c98a3a', '#7a4a8a', '#54648a', '#8a5a3a'];
  cols.forEach((bc, i) => {
    addCard(H, g, [rectPts(0.42, 1.15 + (i % 3) * 0.12), (P) => {
      P.gradient(bc, shade(bc, -0.22), 0.4); P.felt(0.6);
      P.draw((ctx) => { ctx.fillStyle = '#f4ecd8'; ctx.fillRect(-0.12, 0.45, 0.24, 0.5); ctx.fillStyle = shade(bc, 0.3); ctx.fillRect(-0.21, 0.95, 0.42, 0.08); });
    }], s + 10 + i, { x: -2.2 + i * 0.5, y: 2.56, z: 0.05, rz: i === 6 ? -0.14 : 0, name: 'shelf book' });
  });
  addCard(H, g, drumPiece(0.62), s + 20, { x: 1.85, y: 2.56, z: -0.05, name: 'mini bronze drum' });
  return g;
}

// ============================================================================
// POTTED PLANTS — areca palm / bamboo / banana in terracotta pots with a
// Đông Sơn band (Vietnamese planting, even indoors at the classroom corners).
// ============================================================================
export function makePottedPlant(H, { seed = 1, kind = 'areca', s: scale = 1 } = {}) {
  const g = new H.THREE.Group(), pivots = [], sd = seed * 43 + 2;
  const potPaint = (P) => {
    P.gradient('#a85f3f', '#7d4230', 0.4); P.felt(0.75);
    P.draw((ctx) => {
      ctx.fillStyle = C.bronzePale; for (let x = -0.42; x <= 0.42; x += 0.28) { ctx.beginPath(); ctx.arc(x, 0.62, 0.075, 0, 7); ctx.fill(); }
      ctx.fillStyle = '#5a2e20'; ctx.fillRect(-0.52, 0.86, 1.04, 0.14);
      ctx.fillStyle = shade('#a85f3f', 0.3); ctx.fillRect(-0.52, 0.98, 1.04, 0.08);
    });
  };
  addCard(H, g, [trap(1.0, 1.18, 0, 1.05), potPaint], sd + 1, { name: 'pot front' });
  addCard(H, g, [trap(1.0, 1.18, 0, 1.05), potPaint], sd + 2, { z: -0.35, ry: -Math.PI / 2, name: 'pot side' });
  addCard(H, g, [ell(0, 0, 0.55, 0.2, 18), (P) => { P.gradient('#4a3826', '#33241a', 0.4); }], sd + 3, { y: 1.02, z: -0.17, rx: -Math.PI / 2, name: 'soil' });
  const leafPaint = (P) => {
    P.gradient('#5d7d42', '#3c552c', 0.4); P.felt(0.7);
    P.draw((ctx) => { ctx.strokeStyle = '#33491f'; ctx.lineWidth = 0.06; ctx.beginPath(); ctx.moveTo(0, 0.05); ctx.lineTo(0, 2.5); ctx.stroke(); });
    P.marks('tick', { color: shade('#5d7d42', 0.35), alpha: 0.45, size: 0.09, angle: 0.85 });
  };
  if (kind === 'bamboo') {
    const stalkPaint = (P) => {
      P.gradient('#6d8a4e', '#4c6636', 0.7); P.felt(0.7);
      P.draw((ctx) => { ctx.fillStyle = '#c9bd8a'; for (let yy = 0.5; yy < 3.4; yy += 0.72) ctx.fillRect(-0.11, yy, 0.22, 0.08); });
    };
    const tuft = [[-0.9, 0], [-0.35, 0.35], [-0.55, 0.62], [0, 0.85], [0.55, 0.62], [0.35, 0.35], [0.9, 0]];
    [[-0.3, 3.6, 0.1, 0], [0.05, 4.3, -0.04, 0.5], [0.38, 3.1, -0.13, 1.0]].forEach(([ox, hh, lean, ry], i) => {
      const piv = new H.THREE.Group(); piv.position.set(ox, 1.0, i * 0.14 - 0.14); piv.rotation.set(0, ry, lean); g.add(piv); pivots.push(piv);
      addCard(H, piv, [trap(0.3, 0.19, 0, hh), stalkPaint], sd + 10 + i * 2, { back: 'kraft', name: 'bamboo stalk' });
      addCard(H, piv, [tuft, leafPaint], sd + 11 + i * 2, { y: hh - 0.25, name: 'bamboo leaves' });
      addCard(H, piv, [tuft, leafPaint], sd + 12 + i * 9, { y: hh * 0.62, z: 0.08, ry: 0.7, name: 'bamboo leaves low' });
    });
  } else if (kind === 'banana') {
    const banPaint = (P) => {
      P.gradient('#6d8f4a', '#476332', 0.4); P.felt(0.7);
      P.draw((ctx) => { ctx.strokeStyle = '#38502a'; ctx.lineWidth = 0.09; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 2.6); ctx.stroke(); ctx.strokeStyle = P2.rgba('#38502a', 0.55); ctx.lineWidth = 0.04; for (let yy = 0.4; yy < 2.4; yy += 0.32) { ctx.beginPath(); ctx.moveTo(0, yy); ctx.lineTo(0.3, yy + 0.18); ctx.moveTo(0, yy); ctx.lineTo(-0.3, yy + 0.18); ctx.stroke(); } });
    };
    const leaf = [[0, 0], [0.44, 0.8], [0.36, 1.9], [0, 2.7], [-0.36, 1.9], [-0.44, 0.8]];
    for (let i = 0; i < 5; i++) {
      const piv = new H.THREE.Group(); piv.position.set(0, 1.05, 0); piv.rotation.y = i / 5 * Math.PI * 2 + 0.4; g.add(piv); pivots.push(piv);
      const tilt = new H.THREE.Group(); tilt.rotation.z = -0.95 - (i % 3) * 0.25; piv.add(tilt);
      addCard(H, tilt, [leaf, banPaint], sd + 20 + i, { name: 'banana leaf' });
    }
    addCard(H, tiltLeafHack(pivots), [ell(0, 0, 0.16, 0.16, 12), (P) => { P.gradient('#8a9a4a', '#5f6d34', 0.4); }], sd + 30, { x: 0.2, y: -0.1, z: 0.12, name: 'banana bunch' });
  } else { // areca
    const trunkPaint = (P) => {
      P.gradient('#8a7350', '#66522f', 0.7); P.felt(0.8);
      P.draw((ctx) => { ctx.fillStyle = '#4c3a20'; for (let yy = 0.3; yy < 2.2; yy += 0.42) ctx.fillRect(-0.2, yy, 0.4, 0.08); });
    };
    const frond = [[0, 0], [0.27, 0.6], [0.18, 1.6], [0, 2.3], [-0.18, 1.6], [-0.27, 0.6]];
    for (let i = 0; i < 3; i++) {
      const piv = new H.THREE.Group(); piv.position.set(-0.18 + i * 0.18, 1.0, (i - 1) * 0.16); piv.rotation.set(0, i * 1.1, (i - 1) * 0.14); g.add(piv); pivots.push(piv);
      addCard(H, piv, [trap(0.42, 0.24, 0, 2.5), trunkPaint], sd + 40 + i * 3, { back: 'kraft', name: 'areca trunk' });
      for (let k = 0; k < 5; k++) {
        const fp = new H.THREE.Group(); fp.position.set(0, 2.45, 0); fp.rotation.y = k / 5 * Math.PI * 2 + i; piv.add(fp);
        const tilt = new H.THREE.Group(); tilt.rotation.z = -0.8 - (k % 3) * 0.2; fp.add(tilt);
        addCard(H, tilt, [frond, leafPaint], sd + 41 + i * 7 + k, { name: 'areca frond' });
      }
    }
  }
  g.scale.setScalar(scale);
  g.userData.parts = { pivots };
  return g;
}
function tiltLeafHack(pivots) { return pivots[0] || null; }
