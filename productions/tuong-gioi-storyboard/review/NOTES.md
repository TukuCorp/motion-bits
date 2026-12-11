## gphotosfix (2026-12-11): unreliable menu-ref upload fixed; v11 review set added

- Root cause: Photos has NO file input in the DOM until "Import photos from your computer" is clicked (then a hidden `input[type=file][multiple]`, jsname=G1bupd, appears). The old code passed the menuitem ref to browse `upload`, which clicks it and expects a native file chooser; clicked mid menu-render (snapshot taken instantly after opening the menu, element still moving/re-rendering) it often missed Photos' handler: `clicked menuitem ... opened no file chooser`. The same instant-snapshot race made label lookups miss.
- Fix (`gphotos_upload.py`, 192 lines): `click_label` polls snapshots (15×1s); `open_import` checks whether the menu is already open (clicking Create again toggles it shut), waits for the menuitem in the DOM plus an 800ms settle, plain-clicks Import and polls for the input; files go up via `--selector 'input[type=file]'` in ONE JSON-array call (the input is `multiple`), menu-ref kept only as fallback; batch retry ×2 with a navigate-reset to the account base on failure, then per-file ×2. Picker fixed too: poll in place 25s before scrolling (items load async and the list is virtualized — jumping to the bottom unmounted the newest items, the old sheet.png miss), then incremental scroll and click via the polling `click_label`. Tab close in `finally` retries ×3 (the close confirm can time out even though the tab did close).
- Result: the 5 v11 files were added ("5 items added to album"); album now has 7 items (original 2 + these 5): https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK — "TG review", not shared. Two clean re-runs exit 0 (48.7s with one retry, then 21.1s first-try; Photos deduped, picker skipped as already-in-album, 7 items re-verified, screenshot refreshed and opened).

- Account: t***@gmail.com (personal, not <work-account>), via /u/1/ — verified from the account chip before any upload.
- Upload method: browse `upload` on the hidden file input behind Create → "Import photos from your computer" (via `copy`, from browse's Temp file root; the tool copies inputs there preserving mtime, which Photos uses as the item date).
- sheet.png (1.1 MB): files set in 1.4s, "You've backed up one item" toast within ~8s; standalone tool re-run measured 4.5s upload→toast.
- tuong-gioi-v10-pilot.mp4 (24 MB): files set in 5.0s, backed-up toast ~10s later; opens in the viewer and plays (frame rendered, 0:23, not a processing placeholder).
- Album: https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK — "TG review", originally 2 items (now 7, see gphotosfix note at top), not shared/made public. Screenshot: gphotos_album.png.
- Limits seen: browse copies uploads in at ≤50 MB per call (tool refuses larger files, no re-encode); browse only accepts paths inside its file roots (Temp) — project paths are rejected until copied there; picker checkbox `aria-checked` lags the click by seconds (tool polls it).
- Second run (tool, image only): succeeded end-to-end — account check, existing album found, upload toast in 4.5s, picker skipped as already in album, 2 items re-verified. Photos deduped the duplicate: still exactly one "11 Dec 2026, 14:52:43" photo in the library.

## Tool

`gphotos_upload.py` (192 lines): `python -X utf8 gphotos_upload.py --album "TG review" <files...>`

Opens one Helium tab at /u/1/, checks the signed-in account on /u/1, /u/0, /u/2 (by URL
only, never Google's switcher) and refuses the work account or a signed-out browser;
opens Import to create the hidden file input and uploads all files in one selector call (menu-ref fallback, retries), waiting for the backed-up toast;
finds the named album in Albums (scrolling to load more) or creates it and sets the
title; ticks the picker checkboxes matching each file's local-mtime timestamp
(skipping files already in the album), verifying by album contents; saves
`gphotos_album.png` beside the script and prints `ALBUM_URL <url>` last. The tab is
closed in a `finally` and the staged temp copies removed.

## First (manual) run, for the record

1. Tab on https://photos.google.com/u/1/ in Helium; account chip showed the personal
   Gmail — no need to try /u/0 or /u/2, and nothing was signed into or switched.
2. Image then video uploaded one at a time; both appeared as the top two "Today"
   items (timestamps 14:52:43 and 12:08:48, matching the files' mtimes).
3. Albums → Create album → title "TG review" → Select photos → ticked both items →
   Done ("2 items added to album"). Video viewer shows the playing frame.
4. During development the CLI `eval` return shape (raw value, not `{value}`) and
   snapshot-ref parsing (`[ref=e4 expanded=false]`) needed two fixes; both are in
   the tool and were exercised by the successful standalone re-run above.
