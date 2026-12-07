// Shot 03 "Lớp Văn Bênh Mỵ Châu / Literature Class Defends Mỵ Châu" — Tuong Gioi papercraft film.
// Paper spec: BRIEF modern Vietnamese classroom 10D4, THPT An Binh Ha Noi, daytime interior (ch.2):
// Linh (shoulder-length hair, white ao dai) stands in the aisle clutching her red essay, defending
// My Chau to the whole class while friends laugh — Phong teasing/pointing, Hieu laughing, Lam
// (chubby, ponytail) shouting support; Co Hoa at the board with the essay. Green chalkboard carries
// a chalk goose-feather trail. PALETTE (row 3): board green #2e5a4c, chalk white, desk wood
// gold-brown, essay red, ink black, on the film warm paper stock + bronze Dong Son accents.
// LIGHT day interior, warm key from the window side, soft fill; dust motes in sun shafts.
// LENS fov 26, push-in dist 58->20 pitch 44->39 down the centre aisle, focus room -> Linh face.
// GROUND printed classroom tiles + woven aisle runner. LAYOUT chalkboard/flag/bulletin/windows on
// the back wall, teacher desk front-left, 4 desk columns x 5 rows, Linh centre-aisle, foreground
// desks cropping bottom corners. MOTION opens already risen (autoOpen, shots after s01): Linh speech
// pulses + raised arm, Phong pointing-wag laugh, Hieu desk-slap, Lam fist pumps, teacher chalk tap +
// head shake, class laugh bobs, fluttering sheets, plant sway. LIFE dust motes, butterflies at pots.
// TYPES stand/sit T-cross figures (local makePerson), folded-card desk units, floor-anchored wall
// flats. SOUND sparse paper flaps on laugh bursts. QA stills 1.2/2.5/4.9 + clip 5s60fps,
// measure --profile storybook vs teardown shot_011 (warm interior).
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { C, sunStar, bird } from '../../shared/pieces.js';
import {
  CL, addCard, makePerson, makeDeskUnit, makeTeacherDesk, classWallPiece, chalkboardPiece,
  windowPiece, flagPiece, bulletinPiece, makeCabinet, makePottedPlant, essayFolderPiece, featherPiece,
} from './local-pieces.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness } from './harness.js';

const LINH = [0.7, -1.7];
const H = createHarness({
  ground: CL.floorBase, stock: '#f3e9d2', mood: 'day',
  bounds: { x0: -42, x1: 42, z0: -36, z1: 46 },
  view: { pitch: 44, dist: 56, fov: 26, target: [0, 2.0, -5] },
  testView: { dist: 19, target: [0.2, 2.4, -0.4] },
  heroHeight: 3.6, autoOpen: true, roam: true, crossTurn: 24, subject: LINH,
});
const { flags } = H;
// "Open already risen" (quality bar 6; pattern from s02): autoOpen:true still springs every hinge
// from flat on restart (the 0.4 s verify frame caught the whole class lying flat), so snap every
// popup handle to its open rest pose on the t=0 cue — the shot opens risen, beats stay on pivots.
const popupHandles = [];
{ const origPopup = H.popup.bind(H); H.popup = (...a) => { const r = origPopup(...a); if (r && typeof r.reset === 'function') popupHandles.push(r); return r; }; }
let seedN = 1300; const ns = () => (seedN += 13);
function nodePopup(group, x, z, hgt, o = {}) { return H.popup(null, null, { node: group, height: hgt, x, z, ...o }); }
const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
const pulse = (t, c, w) => Math.exp(-Math.pow((t - c) / w, 2));

// ---- printed classroom floor: jittered tiles, woven aisle runner, paper scraps ----
function printGround() {
  H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
    g.fillStyle = CL.floorBase; g.fillRect(0, 0, H.bounds.x1 - H.bounds.x0, H.bounds.z1 - H.bounds.z0);
    washes(['#d3c4a4', '#bfb08e', '#dccdac'], {});
    const cell = 4.2, tileCols = ['#d3d2b4', '#c2c6a4', '#b3bfa0', '#d8d4bc'];
    for (let gz = H.bounds.z0; gz < H.bounds.z1; gz += cell) for (let gx = H.bounds.x0; gx < H.bounds.x1; gx += cell) {
      const jx = (rnd() - 0.5) * 0.35, jz = (rnd() - 0.5) * 0.35;
      const checker = (Math.round(gx / cell) + Math.round(gz / cell)) % 2;
      g.fillStyle = P2.rgba(checker ? '#9aa87e' : '#cdd2ae', 0.5 + rnd() * 0.16);
      if (rnd() < 0.18) g.fillStyle = P2.rgba(tileCols[2 + Math.floor(rnd() * 2)], 0.45);
      g.beginPath();
      [[gx + jx, gz + jz], [gx + cell - 0.12 + jx, gz + jz], [gx + cell - 0.12 + jx, gz + cell - 0.12 + jz], [gx + jx, gz + cell - 0.12 + jz]]
        .forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z))));
      g.closePath(); g.fill();
    }
    // woven aisle runner (chieu) down the centre, red-brown with a Dong Son border row
    const ax0 = -1.3, ax1 = 2.7, az0 = -13.5, az1 = 13;
    g.fillStyle = P2.rgba('#9a6a4a', 0.5); g.fillRect(X(ax0), Z(az1), (ax1 - ax0) * ppu, (az1 - az0) * ppu);
    g.strokeStyle = P2.rgba('#7e3b2c', 0.65); g.lineWidth = 0.3 * ppu;
    g.strokeRect(X(ax0 + 0.25), Z(az1 - 0.25), (ax1 - ax0 - 0.5) * ppu, (az1 - az0 - 0.5) * ppu);
    g.fillStyle = P2.rgba('#e8c98a', 0.6);
    for (let zz = az0 + 1.2; zz < az1 - 0.8; zz += 2.2) { g.save(); g.translate(X(0.7), Z(zz)); g.scale(ppu, ppu); sunStar(g, 0, 0, 0.42, 14); g.restore(); }
    g.strokeStyle = P2.rgba('#6e4a26', 0.35); g.lineWidth = 0.08 * ppu;
    for (let zz = az0; zz < az1; zz += 0.55) { g.beginPath(); g.moveTo(X(ax0), Z(zz)); g.lineTo(X(ax1), Z(zz)); g.stroke(); } // weave rows
    // faint Dong Son medallion printed on the tiles by the teacher's desk
    g.save(); g.globalAlpha = 0.3; g.fillStyle = C.bronzeDark;
    g.translate(X(-7.2), Z(-9.2)); g.scale(ppu, ppu); sunStar(g, 0, 0, 1.3, 14); g.restore();
    // dense small print so the sharp band is never bare tile: scuffs, ink dots, dropped paper scraps
    for (let k = 0; k < 1100; k++) {
      const x = -20 + rnd() * 40, z = -16 + rnd() * 30, kind = rnd();
      if (kind < 0.5) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#8a7a5c' : '#d8d2b8', 0.45); g.beginPath(); g.ellipse(X(x), Z(z), (0.07 + rnd() * 0.16) * ppu, (0.05 + rnd() * 0.1) * ppu, rnd() * 3, 0, 7); g.fill(); }
      else if (kind < 0.88) { g.strokeStyle = P2.rgba('#6e5f44', 0.4); g.lineWidth = 0.055 * ppu; g.beginPath(); g.moveTo(X(x), Z(z)); g.lineTo(X(x + (rnd() - 0.5) * 2), Z(z + (rnd() - 0.5) * 2)); g.stroke(); }
      else { g.save(); g.translate(X(x), Z(z)); g.rotate(rnd() * 3); g.fillStyle = P2.rgba('#f2ecd8', 0.55); g.fillRect(-0.2 * ppu, -0.14 * ppu, 0.4 * ppu, 0.28 * ppu); g.restore(); }
    }
    drifts((x, y) => {
      if (rnd() < 0.7) { g.fillStyle = P2.rgba(rnd() < 0.5 ? '#e8dcbc' : '#a08a64', 0.6); g.beginPath(); g.ellipse(x, y, 2 + rnd() * 3, 1.4 + rnd() * 2, rnd() * 3, 0, 7); g.fill(); }
      else { g.strokeStyle = P2.rgba('#fff6e0', 0.5); g.lineWidth = 1.3; g.beginPath(); g.moveTo(x - 3, y); g.lineTo(x + 3, y); g.stroke(); }
    }, { n: 1400 });
    void torn;
  });
}
printGround();

// ---- actors registry (deterministic beats on the fixed clock) ----
const actors = [], sheets = [], plantPivots = [];
function reg(parts, kind, phase = 0, base = {}) {
  parts.base = { hx: 0, hy: 0, bx: 0, aRx: parts.armR.rotation.x, aLx: parts.armL.rotation.x, aRz: parts.armR.rotation.z, ...base };
  actors.push({ parts, kind, phase });
}
function poseLinh(p) {
  p.armL.rotation.set(-1.05, 0, 0.45); // clutching the essay to her chest
  p.armR.rotation.set(-2.35, 0, 0.25); // raised high, speaking to the class
  p.headG.rotation.set(0.16, 0, 0);
  // the red essay folder rides on the BODY (not the arm pivot, which swung it into a diamond):
  // chest-left, page facing the class, goose feather tucked at its top corner
  addCard(H, p.body, essayFolderPiece(1.0, 1.3), ns(), { x: -0.42, y: 0.9, z: 0.36, rx: -0.1, rz: 0.06, name: 'Linh essay folder' });
  addCard(H, p.body, featherPiece(0.8), ns(), { x: -0.78, y: 2.06, z: 0.4, rz: 0.55, name: 'goose feather in folder' });
  reg(p, 'linh', 0, { hx: 0.16 });
}
function poseTeacher(p) {
  p.armR.rotation.set(-1.75, 0, -0.2); // chalk hand raised toward the class
  p.armL.rotation.set(-0.95, 0, 0.35); // holding the essay page
  addCard(H, p.armL, [ [[-0.45, 0], [0.45, 0], [0.42, 0.95], [-0.42, 0.95]], (P) => {
    P.gradient('#f6f1e2', '#e2d6ba', 0.4); P.felt(0.5);
    P.draw((ctx) => { ctx.fillStyle = CL.essayRed; ctx.fillRect(-0.42, 0.82, 0.84, 0.13); ctx.strokeStyle = P2.rgba('#3a3644', 0.7); ctx.lineWidth = 0.04; for (let yy = 0.66; yy > 0.16; yy -= 0.11) { ctx.beginPath(); ctx.moveTo(-0.3, yy); ctx.lineTo(0.28 - (yy % 0.3) * 0.2, yy); ctx.stroke(); } });
  }], ns(), { x: 0.1, y: -1.55, z: 0.28, rx: -0.15, name: 'essay page in teacher hand' });
  reg(p, 'teacher', 0, { hx: 0.1 });
}
function seated(x, zDesk, yaw, cfg, kind, seed) {
  const desk = makeDeskUnit(H, { seed });
  const dh = nodePopup(desk, x, zDesk, 1.7, { yaw: 0.02 * (seed % 3 - 1), solid: 1.1 });
  sheets.push(...desk.userData.parts.sheets.map((s2, i) => ({ piv: s2, phase: seed + i * 2.1 })));
  const fig = makePerson(H, { mode: 'sit', seed, scaleF: cfg.scaleF || 1.06, ...cfg });
  const p = fig.userData.parts;
  nodePopup(fig, x, zDesk + 1.5, 3.3 * (cfg.scaleF || 1.06), { yaw, solid: 0.7 });
  return { desk, dh, fig, p };
}

// ---- build the world (or the ?test cards) ----
let linhP, phongP, hieuP, lamP, teacherP;
if (flags.TEST) {
  const lf = makePerson(H, { seed: 21, scaleF: 1.42, mood: 'linh', hair: 'bob', aoDai: true, blush: true });
  linhP = lf.userData.parts; poseLinh(linhP);
  nodePopup(lf, 0.5, -0.6, 5.0, { yaw: 0.28, solid: 0.9 });
  const lam = seated(-3.4, -1.2, 1.05, { mood: 'support', hair: 'ponytail', hairCol: '#3a241c', chubby: true, aoDai: true, blush: true }, 'lam', 31);
  lamP = lam.p; lamP.armR.rotation.set(-2.25, 0, -0.25); lamP.headG.rotation.set(0.1, -0.35, 0); reg(lamP, 'lam', 0.4, { hx: 0.1, hy: -0.35 });
  const pho = seated(3.5, -1.4, -1.0, { mood: 'tease', hair: 'spiky' }, 'phong', 41);
  phongP = pho.p; phongP.armR.rotation.set(-1.5, 0, 0.15); phongP.headG.rotation.set(0.08, 0.4, 0); reg(phongP, 'phong', 0.9, { hx: 0.08, hy: 0.4 });
  H.popup(...chalkboardPiece(13, 4.4), { x: -0.5, z: -8.5, yaw: 0, res: 0.8 });
  H.popup(...windowPiece(4.4, 5.6), { x: 6.2, z: -8.5, yaw: 0, res: 0.8 });
  const areca = makePottedPlant(H, { seed: 7, kind: 'areca', s: 1.15 });
  plantPivots.push(...areca.userData.parts.pivots);
  nodePopup(areca, -5.6, -3.4, 5.2, { yaw: 0.5, solid: 0.8 });
} else {
  // ---- back wall, chalkboard, flag, bulletin, windows, clock, cabinets ----
  H.popup(...classWallPiece(70, 15), { x: 0, z: -17.5, yaw: 0, res: 0.55 });
  H.popup(...chalkboardPiece(16, 5.0), { x: -2.5, z: -16.9, yaw: 0, res: 0.7 });
  H.popup(...flagPiece(), { x: -14.5, z: -16.8, yaw: 0, res: 0.8 });
  H.popup(...bulletinPiece(5.6, 3.2), { x: -14.2, z: -16.75, yaw: 0, res: 0.8 });
  H.popup(...windowPiece(4.8, 6.2), { x: 9.5, z: -16.85, yaw: 0, res: 0.8 });
  H.popup(...windowPiece(4.8, 6.2), { x: 15.2, z: -16.85, yaw: 0, res: 0.8 });
  { // wall clock above the board (group: cord strip + printed dial)
    const cg = new H.THREE.Group();
    addCard(H, cg, [ [[-0.07, 0], [0.07, 0], [0.07, 8.4], [-0.07, 8.4]], (P) => { P.gradient('#6e4f2c', '#54381f', 0.4); }], ns(), { back: 'kraft', name: 'clock cord' });
    addCard(H, cg, [ [[-0.95, 0], [0.95, 0], [0.95, 1.9], [-0.95, 1.9]], (P) => { P.gradient(CL.wall, CL.wallDark, 0.3); }], ns(), { y: 8.4, name: 'clock mount' });
    addCard(H, cg, [ball(1.0), (P) => {
      P.gradient('#f6f1e2', '#e2d6ba', 0.35); P.felt(0.5);
      P.draw((ctx) => {
        ctx.strokeStyle = '#3a3644'; ctx.lineWidth = 0.06;
        for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; ctx.beginPath(); ctx.moveTo(Math.cos(a) * 0.8, Math.sin(a) * 0.8 + 1.0); ctx.lineTo(Math.cos(a) * 0.66, Math.sin(a) * 0.66 + 1.0); ctx.stroke(); }
        ctx.lineWidth = 0.09; ctx.beginPath(); ctx.moveTo(0, 1.0); ctx.lineTo(0.42, 1.32); ctx.stroke(); // hands ~1:50
        ctx.beginPath(); ctx.moveTo(0, 1.0); ctx.lineTo(-0.3, 0.55); ctx.stroke();
        ctx.fillStyle = CL.essayRed; ctx.beginPath(); ctx.arc(0, 1.0, 0.08, 0, 7); ctx.fill();
      });
    }], ns(), { y: 8.42, z: 0.08, name: 'clock face' });
    function ball(r) { const pts = []; for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; pts.push([Math.cos(a) * r, 1.0 + Math.sin(a) * r]); } return pts; }
    nodePopup(cg, 3.5, -16.6, 10.4, { yaw: 0 });
  }
  const cabL = makeCabinet(H, { seed: 3 }); nodePopup(cabL, -12.5, -15.9, 4.4, { yaw: 0.06, solid: 1.6 });
  const cabR = makeCabinet(H, { seed: 8 }); nodePopup(cabR, 12.3, -15.9, 4.4, { yaw: -0.06, solid: 1.6 });

  // ---- teacher front-left: desk, Co Hoa standing with the essay ----
  const td = makeTeacherDesk(H, { seed: 5 });
  nodePopup(td, -7.0, -10.9, 2.9, { yaw: 0.12, solid: 1.6 }); // desk between teacher and class
  const teacher = makePerson(H, {
    seed: 55, scaleF: 1.52, mood: 'teacher', hair: 'bun', hairCol: '#4a3f42', glasses: true,
    top: CL.teacherDress, trim: CL.teacherTrim, aoDai: true, skin: '#f2cd9f',
  });
  teacherP = teacher.userData.parts; poseTeacher(teacherP);
  nodePopup(teacher, -7.0, -12.4, 5.3, { yaw: 0.18, solid: 0.9 });

  // ---- Linh standing in the centre aisle, mid-distance from the board ----
  const linh = makePerson(H, { seed: 21, scaleF: 1.6, mood: 'linh', hair: 'bob', aoDai: true, blush: true });
  linhP = linh.userData.parts; poseLinh(linhP);
  nodePopup(linh, LINH[0], LINH[1], 5.6, { yaw: 0.22, solid: 0.9 });

  // ---- named classmates twisted round in their chairs toward Linh ----
  const lam = seated(-5.2, -2.2, 0.92, { mood: 'support', hair: 'ponytail', hairCol: '#3a241c', chubby: true, aoDai: true, blush: true, scaleF: 1.16 }, 'lam', 31);
  lamP = lam.p; lamP.armR.rotation.set(-2.5, 0, -0.4); lamP.armL.rotation.set(-0.5, 0, 0.3);
  lamP.headG.rotation.set(0.1, -0.3, 0); reg(lamP, 'lam', 0.4, { hx: 0.1, hy: -0.3 });
  const pho = seated(5.2, -2.2, -1.05, { mood: 'tease', hair: 'spiky', scaleF: 1.16 }, 'phong', 41);
  phongP = pho.p; phongP.armR.rotation.set(-1.9, 0, 0.35); phongP.armL.rotation.set(-0.35, 0, -0.15);
  phongP.headG.rotation.set(0.08, 0.38, 0); reg(phongP, 'phong', 0.9, { hx: 0.08, hy: 0.38 });
  const hie = seated(5.2, -5.9, -0.75, { mood: 'laugh', hair: 'short', hairCol: '#2c1c20', scaleF: 1.14 }, 'hieu', 47);
  hieuP = hie.p; hieuP.armR.rotation.set(-0.85, 0, -0.2); hieuP.armL.rotation.set(-0.45, 0, 0.4);
  hieuP.headG.rotation.set(0.3, 0.25, 0); reg(hieuP, 'hieu', 1.7, { hx: 0.3, hy: 0.25 });

  // ---- the rest of the class: turned to laugh / whisper, and board-facing backs ----
  const extras = [
    // x, zDesk, yaw, cfg, poseKind, seed
    [-5.2, -5.9, 0.85, { mood: 'laugh', hair: 'long', aoDai: true, blush: true }, 'laugh', 61],
    [-9.8, -5.9, 0.5, { mood: 'student', hair: 'short' }, 'laugh', 71],
    [-9.8, -2.2, 0.65, { mood: 'whisper', hair: 'short', hairCol: '#33241a' }, 'whisper', 79],
    [9.8, -5.9, -0.55, { mood: 'laugh', hair: 'ponytail', hairCol: '#241a20', aoDai: true }, 'laugh', 83],
    [9.8, -2.2, -0.4, { mood: 'student', hair: 'spiky', hairCol: '#3a2c1e' }, 'laugh', 89],
    [-5.2, 1.5, 0.35, { mood: 'laugh', hair: 'bob', aoDai: true, hairCol: '#2c1c20' }, 'laugh', 97],
    [5.2, 1.5, -0.3, { mood: 'whisper', hair: 'short', hairCol: '#241a20' }, 'whisper', 103],
    [-9.8, -9.4, 2.85, { mood: 'student', hair: 'short' }, 'still', 109],   // facing the board (back to camera)
    [9.8, -9.4, -2.9, { mood: 'student', hair: 'long', aoDai: true }, 'still', 113],
    [-5.2, -9.4, 3.0, { mood: 'student', hair: 'ponytail', aoDai: true }, 'still', 127],
    [5.2, -9.4, 3.1, { mood: 'student', hair: 'short', hairCol: '#33241a' }, 'still', 131],
    [-9.8, 5.2, 2.6, { mood: 'student', hair: 'short' }, 'still', 137],     // foreground backs, bottom corners
    [9.8, 5.2, -2.7, { mood: 'student', hair: 'bob', aoDai: true }, 'still', 139],
  ];
  for (const [x, zd, yaw, cfg, kind, sd] of extras) {
    const st = seated(x, zd, yaw, cfg, kind, sd);
    const p = st.p;
    if (kind === 'laugh') {
      p.armR.rotation.set(-1.3 - (sd % 3) * 0.3, 0, -0.3); p.armL.rotation.set(-0.5, 0, 0.35);
      p.headG.rotation.set(0.18, (sd % 5 - 2) * 0.12, 0);
      reg(p, 'laugh', sd * 0.37, { hx: 0.18, hy: (sd % 5 - 2) * 0.12 });
    } else if (kind === 'whisper') {
      p.armR.rotation.set(-1.95, 0, 0.55); p.armL.rotation.set(-0.4, 0, 0.2); // hand up by the mouth, gossiping
      p.headG.rotation.set(0.06, yaw > 0 ? 0.55 : -0.55, 0);
      reg(p, 'whisper', sd * 0.29, { hx: 0.06, hy: yaw > 0 ? 0.55 : -0.55 });
    } else {
      p.armR.rotation.set(-0.55, 0, -0.15); p.armL.rotation.set(-0.55, 0, 0.15);
      p.headG.rotation.set(0.08, 0, 0);
      reg(p, 'still', sd * 0.21, { hx: 0.08 });
    }
  }
  // empty foreground desks cropping the bottom corners (blurred macro framing)
  for (const [x, zd, sd] of [[-8.6, 9.2, 151], [8.8, 9.4, 157], [-2.6, 6.4, 163], [3.4, 6.6, 167]]) {
    const d = makeDeskUnit(H, { seed: sd });
    nodePopup(d, x, zd, 1.7, { yaw: (sd % 4 - 1.5) * 0.12, solid: 1.1 });
    sheets.push(...d.userData.parts.sheets.map((s2, i) => ({ piv: s2, phase: sd + i * 2.1 })));
  }

  // ---- potted Vietnamese planting at the wall corners + by the windows ----
  const potDefs = [
    [-17.5, -14.6, 'areca', 1.35, 0.6], [17.5, -14.6, 'bamboo', 1.3, -0.7],
    [-13.8, -6.5, 'banana', 1.15, 0.9], [13.8, -6.5, 'areca', 1.2, -0.9],
    [-17.8, 2.5, 'bamboo', 1.45, 1.2], [17.8, 2.8, 'banana', 1.25, -1.2],
  ];
  potDefs.forEach(([x, z, kind, sc, yaw], i) => {
    const pot = makePottedPlant(H, { seed: 200 + i * 7, kind, s: sc });
    plantPivots.push(...pot.userData.parts.pivots);
    nodePopup(pot, x, z, 5.4 * sc, { yaw, sway: 0.3, solid: 0.9 * sc });
  });
  // coat/backpack hooks rail under the windows, right wall base density
  H.popup(...windowPiece(4.8, 6.2), { x: 21.5, z: -16.85, yaw: 0, res: 0.85 });
}

// ---- life: sun dust motes, butterflies at the plants ----
if (!flags.TEST) {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 97, wind: [0.5, 0.3] });
  life.motes({ count: 38, colors: ['#ffe9b8', '#fff3d0', '#f8ecd0'], size: [0.04, 0.09], speed: [0.15, 0.4], height: [0.4, 5.5], rise: 0.25, glow: 0.4 });
  life.flyers({ count: 6, colors: ['#e8935a', '#7fb0c9', '#f0d48a'], size: 0.15, anchors: [[-13.8, -6.5], [13.8, -6.5], [-9, -12]], roam: 2.0, height: [1.6, 3.2] });
  life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
} else {
  const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: H.heroHeight, seed: 97, wind: [0.5, 0.3] });
  life.motes({ count: 20, colors: ['#ffe9b8'], size: [0.04, 0.09], height: [0.4, 4] });
  life.reset(H.target);
  H.onStep((t, dt) => life.update(dt, H.target));
  H.onRestart(() => life.reset(H.target));
}

// ---- film wiring: push-in down the aisle, focus travelling to Linh, action beats ----
const glide = glideSchedule({ duration: 5, fps: 60, holdStart: 0.2, easeIn: 1.0, easeOut: 1.1, holdEnd: 0.3 });
const camAt = (t) => {
  const u = glide(Math.min(5, Math.max(0, t)));
  // wide room -> close shot on Linh (reviewer fix: she was too small at dist 20): end dist 15,
  // pitch easing to 37 so her face turns up to the lens; Lam/Phong stay sharp at the sides.
  const tgt = [0.2 * u, 2.0 + 1.0 * u, -5 + 3.3 * u];
  const azim = -0.22 + 0.1 * u, dist = 58 - 43 * u, pitch = 44 - 7 * u;
  return { tgt, pos: polarCameraPos({ target: tgt, azim, pitchDeg: pitch, dist, time: t, drift: 0.1 }) };
};
{
  const check = checkContinuity((t) => { const c = camAt(t); const u = glide(Math.min(5, Math.max(0, t))); return { pos: c.pos, dist: 58 - 43 * u, pitchDeg: 44 - 7 * u }; }, { duration: 5, fps: 60 });
  if (!check.ok) console.warn('camera path jumps', check.issues);
}
if (!flags.TEST) H.setCameraController((t, dt, ctx) => {
  const c = camAt(t);
  const u = glide(Math.min(5, Math.max(0, t)));
  ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target);
  ctx.setFocus(0.7 * u, 2.2 + 2.0 * u, -5 + 3.3 * u); // focus travels board -> Linh's face
  ctx.fitShadow(ctx.lights, ctx.target);
});
H.cue(0, () => { for (const h of popupHandles) { try { h.reset(1); } catch (e) { /* handle already settled */ } } }); // already risen: no rise-from-flat
H.cue(1.45, () => H.recordFlap({ size: 0.3, up: true, pan: -0.2, distance: 7, key: 'laugh1' }));
H.cue(2.8, () => H.recordFlap({ size: 0.22, up: true, pan: 0.15, distance: 7, key: 'laugh2' }));
H.cue(4.1, () => H.recordFlap({ size: 0.26, up: true, pan: 0, distance: 6, key: 'laugh3' }));

H.onStep((t) => {
  for (const a of actors) {
    const p = a.parts, b = p.base, ph = a.phase;
    if (a.kind === 'linh') {
      const emph = pulse(t, 1.9, 0.45) + pulse(t, 3.5, 0.45) + pulse(t, 4.55, 0.4);
      p.armR.rotation.x = b.aRx - emph * 0.22 + Math.sin(t * 2.3) * 0.07; // raised arm presses each point home
      p.armR.rotation.z = b.aRz + Math.sin(t * 1.6 + 0.5) * 0.08;
      p.armL.rotation.x = b.aLx + Math.sin(t * 2.3 + 0.4) * 0.04 - emph * 0.06;
      p.headG.rotation.y = Math.sin(t * 0.75) * 0.2; // addressing first one side of the class, then the other
      p.headG.rotation.x = b.hx + Math.sin(t * 1.9) * 0.035 + emph * 0.08;
      p.body.rotation.x = 0.04 + Math.sin(t * 2.3 + 0.6) * 0.025 + emph * 0.05;
      p.body.rotation.y = Math.sin(t * 0.75 + 0.3) * 0.06;
    } else if (a.kind === 'phong') {
      const env = 0.35 + 0.65 * Math.max(pulse(t, 1.4, 0.9), pulse(t, 3.1, 1.0), pulse(t, 4.4, 0.7));
      p.headG.rotation.x = b.hx + Math.abs(Math.sin(t * 4.6 + ph)) * 0.17 * env; // laughing, head bobbing back
      p.headG.rotation.y = b.hy + Math.sin(t * 0.9 + ph) * 0.08;
      p.armR.rotation.z = b.aRz + Math.sin(t * 4.1 + ph) * 0.12 * env; // pointing wag
      p.body.rotation.x = Math.sin(t * 4.6 + ph) * 0.05 * env;
    } else if (a.kind === 'hieu') {
      const env = 0.3 + 0.7 * Math.max(pulse(t, 1.6, 0.9), pulse(t, 3.3, 1.0));
      p.armR.rotation.x = b.aRx + Math.max(0, Math.sin(t * 6.2 + ph)) * 0.24 * env; // slapping the desk
      p.headG.rotation.x = b.hx + Math.sin(t * 5.0 + ph) * 0.1 * env;
      p.body.rotation.x = Math.sin(t * 5.0 + ph + 0.4) * 0.045 * env;
    } else if (a.kind === 'lam') {
      const pump = pulse(t, 2.0, 0.4) + pulse(t, 3.6, 0.4) + pulse(t, 4.6, 0.35);
      p.armR.rotation.x = b.aRx - pump * 0.28 + Math.sin(t * 3.2 + ph) * 0.05; // fist pumps for her friend
      p.headG.rotation.y = b.hy + Math.sin(t * 1.2 + ph) * 0.1;
      p.headG.rotation.x = b.hx + Math.sin(t * 2.6 + ph) * 0.04;
      p.body.rotation.x = 0.05 + pump * 0.05;
      if (p.tail) p.tail.rotation.x = Math.sin(t * 2.8 + ph) * 0.1;
    } else if (a.kind === 'teacher') {
      const env = sm((t - 1.2) / 0.6) * (1 - sm((t - 4.3) / 0.5));
      p.headG.rotation.y = Math.sin(t * 1.1) * 0.14 * env + Math.sin(t * 0.5) * 0.04; // patient head-shake, sighing
      p.headG.rotation.x = b.hx + pulse(t, 2.6, 0.5) * 0.12; // one tired dip
      p.armR.rotation.x = b.aRx + Math.sin(t * 3.1) * 0.06 * env; // chalk taps its point
    } else if (a.kind === 'laugh') {
      const env = 0.4 + 0.6 * Math.abs(Math.sin(t * 0.7 + ph));
      p.headG.rotation.x = b.hx + Math.abs(Math.sin(t * 4.3 + ph)) * 0.13 * env;
      p.headG.rotation.y = b.hy + Math.sin(t * 0.8 + ph) * 0.07;
      p.body.rotation.x = Math.sin(t * 4.3 + ph + 0.5) * 0.04 * env;
      p.armR.rotation.x = b.aRx + Math.sin(t * 4.8 + ph) * 0.1 * env;
    } else if (a.kind === 'whisper') {
      p.headG.rotation.y = b.hy + Math.sin(t * 0.85 + ph) * 0.16; // turning to gossip to a neighbour
      p.headG.rotation.x = b.hx + Math.sin(t * 3.4 + ph) * 0.05;
      p.armR.rotation.x = b.aRx + Math.sin(t * 3.4 + ph) * 0.06;
    } else { // still: board-facing backs, only a breathing sway
      p.headG.rotation.x = b.hx + Math.sin(t * 1.4 + ph) * 0.03;
      p.body.rotation.y = Math.sin(t * 0.6 + ph) * 0.03;
    }
  }
  for (const s2 of sheets) s2.piv.rotation.x = 0.02 + (0.5 + 0.5 * Math.sin(t * 1.6 + s2.phase)) * 0.07; // air-con flutter
  plantPivots.forEach((pv, i) => { pv.rotation.z += 0; pv.rotation.x = Math.sin(t * 0.9 + i * 1.7) * 0.02; });
});

H.start();
