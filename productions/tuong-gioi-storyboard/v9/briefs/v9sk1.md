# Brief v9sk1: SVG thumbnails for beats b01-b06 (v9)

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Draw one SVG thumbnail per beat for b01 b02 b03 b04 b05 b06 into `productions/tuong-gioi-storyboard/v9/sketches/<id>.svg`, following `productions/tuong-gioi-storyboard/v9/sketch-style.md` exactly.

## Why
The v9 storyboard page needs composition thumbnails showing light, layer separation and the camera move for each beat. Another lane draws the other beats; do not touch their files.

## Inputs
- `productions/tuong-gioi-storyboard/v9/beats-v9.json` (read `image_prompt_en`, `camera`, `layers`, `linh` for YOUR beats only)
- `productions/tuong-gioi-storyboard/v9/sketch-style.md`
- Linh reference for the silhouette: `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (if you can open images; otherwise use the description in the style guide)

## Constraints
- Write only your SVG files. Do not edit other files.
- Each SVG matches its beat's `image_prompt_en` composition: where the light pool is, where Linh is, what the foreground/mid/back layers are (use `<g id="fg">`, `<g id="mid">`, `<g id="back">` groups so layers are visible in the source).
- Include the camera dashed arrow and the end-of-move crop rectangle from the beat's `camera`.

## Out of scope
Images, text in the pictures, Flow, browser, editing JSON.

## Done when
1. Every listed SVG exists, is valid XML (`python -X utf8 -c "import xml.dom.minidom,sys;[xml.dom.minidom.parse(f) for f in sys.argv[1:]]" <files>` returns no error), has the three layer groups, and is <= 400 lines.
2. Linh is present in each (a `<g id="linh">` group).
3. Only palette colors from the style guide are used (check with a grep for `#` hex values).

## Report-back (mandatory last action)
`hc send t1m0 "v9sk1 finished: b01 b02 b03 b04 b05 b06 SVGs written and validated"`
