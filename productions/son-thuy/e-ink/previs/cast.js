// The two gods, the villagers and the poses the shots share.
import { SON as S0, THUY as T0 } from '../../d-graphic/previs/rig.js';
import { FOLK } from './world.js';
export const E = Math.PI / 2;
export const SON = { ...S0, tunic: '#c8782f', trousers: '#4a3b2c', bare: false, skin: '#c98a5a', shW: 0.74, dep: 0.32, armR: 0.095, foreR: 0.09, fist: 0.1, legR: 0.11 };
export const THUY = { ...T0, tunic: '#2f4a5c', trousers: '#20262e', skin: '#c48f68', accent: '#4a4a3a', shW: 0.56, hipW: 0.34, dep: 0.26, armR: 0.075, foreR: 0.065, fist: 0.075, legR: 0.09, sleeve: false, tail: 6, tailR: 0.115, loose: true, hip: 0.98, th: 0.48, sh: 0.48 };
export const P = {
  stand: { y: 0.84, pitch: 0, cb: 0, tw: 0, hp: 0, lf: [0.24, 0, 0.12], rf: [0.24, 0, -0.18], lh: [0.14, -0.5, 0.16], rh: [0.14, -0.5, 0.16] },
  wide: { y: 0.7, pitch: 0.12, cb: 0.1, lf: [0.34, 0, 0.45], rf: [0.36, 0, -0.45], lh: [0.2, -0.15, 0.5], rh: [0.2, -0.2, 0.35] },
  over: { y: 0.86, pitch: -0.12, cb: -0.2, hp: -0.25, lh: [-0.05, 0.6, 0.1], rh: [0.1, 0.62, -0.1], lf: [0.3, 0, 0.3], rf: [0.3, 0, -0.35] },
  slam: { y: 0.56, pitch: 0.55, cb: 0.35, hp: -0.3, lh: [-0.12, -0.5, 0.42], rh: [-0.02, -0.25, 0.4], lf: [0.36, 0, 0.55], rf: [0.36, 0, -0.5] },
  up: { y: 0.94, pitch: -0.1, cb: -0.15, hp: -0.15, lh: [0.35, 0.6, 0.12], rh: [0.35, 0.6, 0.12] },
  low: { y: 0.66, pitch: 0.35, cb: 0.3, hp: -0.1, lf: [0.36, 0, 0.35], rf: [0.36, 0, -0.35], lh: [0.35, -0.6, 0.1], rh: [0.35, -0.6, 0.1] },
  tuck: { pitch: 0.4, cb: 0.4, lh: [0.05, -0.1, 0.4], rh: [0.05, -0.1, 0.4] },
};
export const air = (y, f = 0.1, b = -0.4) => ({ y, lf: [0.14, y - 0.72, f], rf: [0.14, y - 0.6, b] }); // legs under a jumping body
export const folk = (S, i, x, z, yaw, par) => { const f = S.fighter(FOLK[i % 5], par); f.key(0, { ...P.stand, y: 0.8, p: [x, z], yaw, lf: [0.13, 0, 0.1], rf: [0.13, 0, -0.12] }); return f; };
