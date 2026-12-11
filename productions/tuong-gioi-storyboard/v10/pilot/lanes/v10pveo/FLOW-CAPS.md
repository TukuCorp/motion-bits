# Flow capability probe (v10pveo) — read-only UI observations, 2026-12-11

Probed on both accounts, spending nothing for the probe itself (live quotes below come from
`confirm_probe` reads; a **Reject** spend is 0). Screenshots: `caps_models.png` (Personal
Video-defaults model selector), `caps_models_work.png`, `caps_editor_b06.png`,
`caps_editor_scene.png`, `caps_agent_settings.png`, `caps_video_defaults.png` (Work) in this lane.

## Model selector (Agent settings → Video defaults, radiogroup "Model")

Path in both accounts: project page → session panel gear **Agent settings** →
**Video defaults**. The panel also offers Aspect ratio (16:9 / 9:16) and Number of
outputs (x1–x4). Agent settings text: "Your go-to models and settings. You can still
ask the agent for different options at any time." and "Confirm before generating:
Always / Never" (left on **Always**; the two-step confirm was followed).

| account | models offered in the selector |
|---|---|
| Work `/u/0` (<work-account>, 50 cr) | **Omni 1.2 Flash** (default), **Veo 3.1 - Lite** |
| Personal Pro `/u/1` (<personal-account>, PRO, 940 cr) | **Omni 1.2 Flash** (default), **Veo 3.1 - Lite** |

**Veo 3.1 - Fast and Veo 3.1 Quality do not appear in this selector on either account**
(verified by screenshot `caps_models.png` on Personal, `caps_video_defaults.png` on Work).
No other selector was found: the header **Settings** gear opens only View settings
(Grid/Batch, grid size S/M/L, Sound on hover, Return silent videos, Show tile details,
Clear prompt on submit, Detect objects toggles); the project **Add media menu** (+) offers
only Upload / New collection / Create character / New scene; the scene editor's edit-prompt
chip reads "Omni 1.2 Flash" and is inactive until a clip is selected ("Select a clip to
edit"). Fast/Quality are therefore only reachable by asking the agent in the prompt
(the sanctioned route per the Agent-settings text), gated by the live confirmation quote.
That route was tested for b11 on Personal Pro (see below): the agent answered
**"Veo 3.1 Fast isn't available in your current model list."**

## Credit prices per 8 s video (live agent quotes / agent price list, 2026-12-11)

Agent reply on Personal `/u/1` (session for `b11`, probe timed out waiting for radios
because the agent asked "Which model would you like to use?" instead of offering Approve):

> Veo 3.1 Fast isn't available in your current model list. For an 8-second
> Frames-to-Video generation using your start and end frames, you can use one of
> these available models instead: Veo 3.1 - Lite (8s, 720p — 10 credits),
> Omni 1.2 Flash (8s, 720p — 24 credits, or 360p — 8 credits).

Follow-up read-only agent question ("…is Veo 3.1 Quality available…?") answered:

> No, Veo 3.1 Quality is not available in your current model list for an 8-second
> Frames-to-Video generation. … Omni 1.2 Flash: 720p: 24 credits, 360p: 8 credits.
> Veo 3.1 - Lite: 720p: 10 credits. (Upsamplers: Veo 3.1 - Upsampler 1080P and
> Omni - Upsampler 360p are also available and are Free for 8-second clips.)

Evidence: `probe_b11_agent.json` in this lane (caps dump holding both agent replies).

| model | offered? | price / 8 s | source |
|---|---|---|---|
| Veo 3.1 - Lite | yes (both accounts) | **10 cr** (720p) | b06 live quote on Work + agent price list on Personal |
| Veo 3.1 Fast | **no** (neither selector; agent on Pro) | — | agent reply quoted above |
| Veo 3.1 Quality | **no** (neither selector; agent on Pro) | — (brief's ~100 cr figure does not apply here; not offered at all) | agent reply quoted above |
| Omni 1.2 Flash | yes (both accounts) | **24 cr** (720p) / **8 cr** (360p) | agent price list |
| Veo 3.1 - Upsampler 1080P | yes (agent-stated) | **Free** for 8 s clips | agent price list (editor menu showed 1080p Upscaled disabled on Work) |
| Omni - Upsampler 360p | yes (agent-stated) | **Free** for 8 s clips | agent price list |

Consequence for this pilot: **b11 was not shot** — the brief forbids shooting b11 when
Fast is not offered, and the only substitutes (Lite 10 cr, Omni 720p 24 cr) are the
wrong assigned model (Omni 720p would also have breached the cap: 10 + 24 > 30).

## Video editor / scene editor (the `/edit/` and `/scene/` pages)

Observed on the b06 Work editor and on a fresh Personal scene:

- Timeline with numbered second cells (00–11), **Add clip** (+), trim handle
  ("Move the playhead away from the clip edge"), Zoom in/out; player with
  Play, skip prev/next, time/total duration (00:08:00), fullscreen, loop toggle,
  **Mute** (volume) button; **Toggle aspect ratio** (16:9) in the scene editor.
- Top bar: Favorite, Share, **Download media**, Delete/Move to trash, History,
  More options, **Done editing scene**.
- Bottom edit prompt: "Describe how to edit this video…" / "Select a clip to edit"
  with **Add ingredients to the prompt box** (+) and Start generation; a hidden
  **Settings trigger** button labelled "8s" sits in the prompt box (duration 8 s).
- **Extend**: no button labelled "Extend" in the editor, scene editor, or menus seen.
- **Scene Builder**: no button with that label; the equivalent surfaces are the
  sidebar **Scenes** nav, Add media menu → **New scene**, and the scene editor
  timeline with Add clip (0 cr to create an empty scene; no generation price shown).
- **Ingredients**: yes — prompt-box "+" attaches uploaded media / project media
  (start+end frames attach as two Ingredient entries; verified `ingredients=2`).
- **Camera control**: no camera-control button/panel seen in the prompt box or
  editor (camera moves are prompt-driven only).
- **Audio toggle**: playback **Mute** in the player; project View settings has a
  "Return silent videos" toggle. Veo takes from the agent include an AAC track.

## Download resolutions (editor "Download media" menu)

Seen on the b06 Work editor: **720p Original size** (used, native 1280x720),
270p Animated GIF, 1080p Upscaled (disabled), 4K Upscaled (disabled).

## Durations / aspect (generation)

Agent generations are fixed **8-second** clips (both live quotes say eight-second);
durations are not selectable in the selector panel. Aspect ratio 16:9 or 9:16 in
Video defaults (16:9 used). Outputs x1–x4 selectable there (x1 used).
