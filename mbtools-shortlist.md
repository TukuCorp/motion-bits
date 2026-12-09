# Animation tools/skills shortlist (2026-12-09)

Source: 5 necro lanes + pilot on opencode/muse-ember-1.1-free, 45 items (15 repos from https://x.com/0xAlhimik/status/2128500720739725401 + 30 hunts). Full rows: `mbtools-merged.tsv` (42) + `mbtpilot.tsv` (3). Merge: 42/42, no flags.
Spot-checked by the caller via `gh api`: huashu-art-motion, shanshui, anidoodle, line-art-animation, drawn-by-code, puppet-warp, open-bone (stars/date/license match).

## Adopt / trial first
| Rank | Tool | Why for us | Stars · license |
|---|---|---|---|
| 1 | alchaincyf/huashu-art-motion | Claude skill, Chinese ink scene recipe + 36 styles + motion QA gates; closest papercraft analogue for thuy mac | 8463 · MIT |
| 2 | alexgreensh/anidoodle | Skill, 32 hand-drawn code styles incl. sumi-e, deterministic films | 2963 · Apache-2.0 |
| 3 | Leonxlnx/shanshui | WebGL2 ink compositor, 2.5D parallax camera, brush/mist library (fixes "camera too subtle") | 90 · MIT |
| 4 | JDhruv14/line-art-animation | SVG ink figures with gait solver/springs: tweened walks, not snaps | 1576 · MIT |
| 5 | heygen-com/hyperframes ink-bleed-reveal | Ready ink-bleed transition component in our existing render stack | (HyperFrames) |
| 6 | mikecokina/puppet-warp | Scriptable ARAP puppet warp of stills: big-pose in-betweens without new drawings | 61 · GPL-3.0 (tool use only) |
| 7 | illodev/drawn-by-code | Per-style SKILL.md kits (clay, felt, paper-cutout, sumi-e, engraving) | 95 · no license file |
| 8 | three.quarks / tomcreighton/boil / SpriteSmear | Ember-ash particles, line boil, smear frames | 1446 / 6 / 0 |

## Notes and corrections
- TNTwise/rife-ncnn-vulkan: lane said local CPU "yes", but the Windows release is 827 MB (over the 200 MB download cap) and needs Vulkan. Not usable as-is.
- Lakshaaysharma/depth-parallax scored 5 but has 1 star; treat as a reference only.
- shitagaki-lab/see-through (6106★): 23-layer decomposition, needs a GPU; NB3 layer split covers this.
- Google Flow free tier (PARTIAL, lane claim): 50 credits/day, Veo 3.1 Lite 10 credits per 4–8 s 720p clip, about 5 clips/day. Check before using (ASM-002).
- karem505/character-animation-skill: Nano Banana per-frame poses from a base plate, the same approach as DEC-004; worth reading for prompts.
- Low fit for ink teaser: Sakuga VFX (UI buttons), Zdog, Vivus (stale), Lottie, Matter.js.
