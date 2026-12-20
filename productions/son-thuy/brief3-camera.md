# Camera brief (2026-12-19 evening): replaces every camera rule in brief2-common.md

**Goal:** a fight filmed by a flying 3D action camera, as in top anime fight cuts, Avatar bending duels and Hong Kong wire-fu.
**Why:** the user looked at the new takes and asked: "why the boring fixed camera 2d angle". They are right. Both men stand left and right at equal size, side-on, like a 2D fighting game, and our prompts told Veo to hold the camera ("keep the camera exactly as in the first frame", "stays fixed and wide", "side-on", "holds").

## New rules for every fight take
1. **Delete all camera locks.** LOCK covers style, faces, clothes, weather and place only. Banned about the camera: keep, hold, same, fixed, still, steady, static, side-on, locked, "stays".
2. **The camera move opens the MOTION text** and has a path: where it starts, what it passes, where it ends, at speed. The background must slide past with strong parallax, and the view must turn by at least 60 degrees or travel at least 15 m.
3. **Stage in depth, not left against right.** One fighter large in the foreground, the other small and deep, with the attack travelling toward or away from the lens. Foreshortened fists, feet, staff and water. Foreground rock, spray or bamboo passing close to the lens. The old rule "Sơn Tinh always left, Thủy Tinh always right" is cancelled; costume colour tells them apart.
4. **Use an end frame.** `banana.py video` accepts `--end <image>` as well as `--start`. Make an end frame of the same place and moment a few seconds later from a clearly different camera position (for example start low behind Sơn Tinh, end high over Thủy Tinh's shoulder), so Veo must move the camera between them. Same clothes, weather and light in both. Run `--dry-run` once first: if the price with an end frame is not 10, or the model refuses it, use the start frame alone and say so.
5. **Each fight take uses a different move.** Pick from: half orbit around the clash; chase cam low behind a runner; camera rides the wave or flying rock to its target; crane dive from the sky to ground level; whip from attacker to defender; fall beside the falling man; under-the-leap worm's-eye pass; fast pull-back revealing the giant scale; spiral up the mountain as it rises.
6. Keep one exchange per take, full-speed bodies in close contact, and no warps. A camera move must not become a slow push-in.
7. Opening and closing takes may be calmer, but they also travel (crane, glide or orbit).

## Do this now
1. Stop the takes you planned. Sort your start frames: keep those with depth and a strong angle, remake the side-on ones (at most 10 more image calls; the 14-call limit is lifted by that much). Existing takes may be used only for their best 1-2 seconds.
2. Rewrite all video prompts to these rules. Make lint_film.py fail on the banned camera words and on two fight takes with the same move.
3. **One camera test: a single new take (10 credits)** of your most spectacular exchange, start + end frame. It counts toward your cap of 10 new takes, which has not changed.
4. Measure it: frames at 0, 2, 4, 6 and 7.5 s in one strip, `film/camtest.jpg`, 1600 px wide. The background must be clearly different in each. If the camera barely moved, say so honestly.
5. Report: hc send t1y2 "<lane> camtest: file, move used, end frame yes/no, moved or not, worst flaw". **Then stop and wait for GO.** This cancels the earlier "go straight through" message. Everything else in brief2-common.md still applies.
