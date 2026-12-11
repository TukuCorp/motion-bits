# Brief gphotos: test uploading review images and videos to the user's personal Google Photos

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Prove that an agent lane can put review files into the user's **personal** Google Photos (not the work account) through the `browse` tool driving Helium, so the user can review visuals on their phone from now on. Leave behind a reusable uploader that later lanes call with a list of files and an album name.

## Why
Today the user reviews via Unlisted YouTube and artifact pages. Google Photos syncs to their phone app, so uploads land where they look at pictures anyway.

## Test files
- Image: `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3/sheet.png`
- Video: `productions/tuong-gioi-storyboard/v10/pilot/tuong-gioi-v10-pilot.mp4` (about 24 MB)

## Tasks
1. Load the browse skill notes (`.claude/skills/browse/SKILL.md`) for tab and file-upload rules. Open ONE tab: `browse tabs --action new --browser helium --url https://photos.google.com/u/1/`.
2. **Check the account before anything else:** read the signed-in account email in the page (avatar menu or account chip). It must be the personal Gmail account (the same one Flow uses at `/u/1`), NOT <work-account>. If `/u/1` is the work account, try `/u/0` and `/u/2` by opening those URLs in your tab (never Google's in-page account switcher). If no personal account is signed in, stop and report: the user must sign in themselves.
3. Upload both test files through the page's own upload control (the hidden file input behind "Upload" → "Computer"), the way browse supports file inputs (see the browse skill; it caps uploads at about 50 MB). Wait until Photos shows both as uploaded (thumbnails present, the video processed or processing).
4. Put both into an album named `TG review` (create it if missing). Record the album URL.
5. Verify in-page: the album shows 2 items with the right file names or dates; the video plays or shows a processing state. Take one screenshot of the album to `productions/tuong-gioi-storyboard/review/gphotos_album.png`.
6. Write the reusable tool `productions/tuong-gioi-storyboard/review/gphotos_upload.py` (+ any JS it needs): `python -X utf8 gphotos_upload.py --album "TG review" <files...>` that does steps 1-5 and prints the album URL. Keep it ≤ 200 lines; put the account check first and make it refuse to upload when the page shows the work account.
7. Run the tool once more with only the image to prove it works on its own (Photos may skip a duplicate: report what happened).

## Constraints
- Never sign in, accept new terms, pass 2FA or captcha, or use Google's account switcher: stop and report instead.
- Never upload to the work account. Never share the album or make a link public; the user sees it in their own Photos app.
- ONE Helium tab, yours only, closed in a `finally`. Files over 50 MB: report the limit; don't re-encode in this test.
- Write only in `productions/tuong-gioi-storyboard/review/`.

## Out of scope
Deleting anything from Photos, other Google services, publishing.

## Done when
1. Both files appear in the `TG review` album of the personal account (album URL + screenshot).
2. gphotos_upload.py exists and its second run's result is noted.
3. `review/NOTES.md` starts with ≤ 8 summary lines: account used (email masked like t***@gmail.com), which `/u/N`, upload method, time per file, any limits seen, album URL.

## Report-back (mandatory last action)
`hc send t1m0 "gphotos finished: <ok|failed: reason>, album <url>, tool review/gphotos_upload.py"`
