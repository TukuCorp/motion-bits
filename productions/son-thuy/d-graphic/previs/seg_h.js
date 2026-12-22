// H: the last shot of D alone, whole body in frame so the water stays ankle deep. 4 s.
import { Fighter, SON } from './rig.js';
const PI = Math.PI;
export default {
  dur: 4, shakes: [{ t: 1.75, a: 0.05 }],
  shots: [{ t0: 0, cam: [{ t: 0, pos: [0.0, 1.0, 5.6], look: [0.35, 0.95, 0], fov: 36 }, { t: 4, pos: [-0.1, 1.05, 7.4], look: [0.45, 1.1, 0], fov: 36 }] }],
  build(S) {
    const s = new Fighter(S.scene, SON); S.fighters.push(s);
    s.key(0, { p: [0, 0], yaw: PI - 0.25, y: 0.88, cb: 0.05, lf: [0.28, 0, 0.08], rf: [0.28, 0, -0.08], lh: [0.12, -0.6, 0.08], rh: [0.12, -0.6, 0.08] });
    s.key(0.6, { y: 0.9, cb: -0.12, hp: -0.1 }); s.key(1.2, { y: 0.84, cb: 0.22, hp: 0.15 });
    s.key(1.75, { p: [0, 0.3], y: 0.2, pitch: -0.2, cb: 0.35, lf: [0.4, 0, 0.75], rf: [0.35, 0, 0.55], lh: [0.12, -0.32, 0.36], rh: [0.12, -0.3, 0.3] });
    s.key(2.1, { y: 0.23, cb: 0.3 }); s.key(3, { y: 0.215, cb: 0.36 }); s.key(4, { y: 0.225, cb: 0.31 });
    S.splash(1.75, 0, 0.2, 1.0, [0, 0], 40);
  },
};
