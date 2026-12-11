# Brief gphotosfix: make gphotos_upload.py reliable, then upload the v11 review set

Project root: `C:/Users/tukum/Downloads/motion-bits`. Tool: `productions/tuong-gioi-storyboard/review/gphotos_upload.py` (+ `review/NOTES.md` from the lane that wrote it).

## Goal
The tool passed its own test but failed on Claude's first real run (5 files) on the first upload:
`RuntimeError: browse upload --tab 1960418655 failed: clicked menuitem "Import photos from your computer": it isn't a file input or its label, and it opened no file chooser`
Make it reliable, then run it on the review set below until all five are in the "TG review" album.

## Why
This tool is now the user's way of reviewing visuals on their phone; it must work every time.

## Tasks
1. Find the root cause (menu ref vs the real hidden `input[type=file]`; timing; the menu item ref changing between snapshot and click). Prefer targeting the hidden file input directly (browse `upload` with a CSS selector, or setting files on the input) with the menu as a fallback, and retry each file up to 2 times. Upload all files in one input call if Photos accepts multiple.
2. Run: `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" productions/tuong-gioi-storyboard/v11/pilot/lanes/v11sheets/sheet.png productions/tuong-gioi-storyboard/v11/design/sheet_son_tinh.png productions/tuong-gioi-storyboard/v11/design/sheet_thuy_tinh.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_start.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png`
3. Run it a second time with the same files to show the re-run is safe (no duplicates added, exit 0).

## Constraints
Same safety rules as the original brief `review/briefs/gphotos.md`: personal account only, no sign-in or account switcher, no sharing, one Helium tab closed in a finally. Tool stays ≤ 200 lines. Write only in `productions/tuong-gioi-storyboard/review/`.

## Done when
Both runs exit 0; the album has the original 2 + these 5 items (screenshot `review/gphotos_album.png` refreshed, opened); root cause and fix noted at the top of `review/NOTES.md`.

## Report-back (mandatory last action)
`hc send t1m0 "gphotosfix finished: <ok|failed>, album now <n> items, cause: <short>"`
