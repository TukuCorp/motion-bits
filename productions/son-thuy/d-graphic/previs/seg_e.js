// E: replacement for the opening wide shot of A, closer, so the restyle can see both whole bodies. 4 s.
import { Fighter, SON, THUY } from './rig.js';
const E = Math.PI / 2;
export default {
  dur: 4, shots: [{ t0: 0, cam: [{ t: 0, pos: [0.0, 0.8, 9.2], look: [0, 1.35, 0], fov: 32 }, { t: 4, pos: [0.0, 0.8, 7.4], look: [0, 1.25, 0], fov: 32 }] }],
  build(S) {
    const s = new Fighter(S.scene, SON), t = new Fighter(S.scene, THUY); S.fighters.push(s, t);
    s.key(0, { p: [-2.3, 0], yaw: E - 0.25, y: 0.88, lf: [0.28, 0, 0.05], rf: [0.28, 0, -0.05], lh: [0.12, -0.6, 0.06], rh: [0.12, -0.6, 0.06], hp: 0.05 });
    s.key(1.5, { y: 0.9, cb: -0.06 }); s.key(3.0, { y: 0.88, cb: 0.04 }); s.key(4, { y: 0.885, cb: 0 });
    t.key(0, { p: [2.3, 0], yaw: -E + 0.25, y: 1.13, lf: [0.13, 0, 0.12], rf: [0.13, 0, -0.1], lh: [0.06, -0.68, 0.05], rh: [0.08, -0.66, 0.02], roll: 0.03 });
    t.key(1.8, { y: 1.14, tw: 0.1, roll: -0.02 }); t.key(4, { y: 1.13, tw: 0, hp: 0.06 });
  },
};
