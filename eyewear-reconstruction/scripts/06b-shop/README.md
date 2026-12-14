# scripts/06b-shop: shop frame photos + listed sizes (item 6b, internal R&D only)

Owner's decision 2026-12-13 ("Item 6, amended" in docs/03-DECISIONS.md): shop product pages may be
used for internal testing only; never shipped, shared or shown in a report. Output goes to
`data/shop-frames/<shop>/<frame-id>/` (photos + sizes.json) and `data/SOURCES.md`. Write-up:
`research/06b-shop-frames.md`.

Run every script with `C:\Python313\python.exe -I ...` (Pillow is found with -I on this PC), with
TEMP and TMP set to `work\06b-tmp`.

- `render_pages.ps1 LIST.txt`: renders product/listing pages through the project fetcher
  (`try-ON/scripts/fetch_page.py --render`: robots.txt, 4 s pacing, page copy in `try-ON/work/pages/`,
  log in `try-ON/logs/fetch-log.csv`). LIST lines: `URL NAME`.
- `ebd_products.py list|one SAVED.html [ID]`: lists the EyeBuyDirect product records embedded in a
  rendered page (sizes, attrs, frame images).
- `ebd_collect.py SAVED.html ID FRAME_DIR META.json JOB.json`: draft record + download job for one
  EyeBuyDirect frame (only `product_images.frame`; the "model" photos of people are never taken).
- `ebd_batch.ps1 LIST.txt MERGED_JOB.json`: runs ebd_collect.py for lines `PAGE_NAME ID FRAME_ID`.
- `zenni_collect.py SAVED.html SKU FRAME_DIR META.json JOB.json`: same for Zenni (sizes from the page
  text as written; images = every file named after the SKU under static.zennioptical.com, minus any
  name with model/lifestyle/face/worn/person, e.g. `*_Model_*_M.webp`).
- `zenni_batch.ps1 LIST.txt MERGED_JOB.json`: runs zenni_collect.py for lines `SKU`.
- `dl_images.py JOB.json`: polite binary downloader (robots.txt per host with * and $ rules; 404 =
  allowed, other failures stop the host; 4 s between requests per host; skips existing files; one
  line per request in `try-ON/logs/fetch-log.csv`; never retries).
- `imginfo.py FILES...`: format, pixel size, bytes, SHA-256.
- `contact_sheet.py FRAME_DIR OUT.jpg [WIDTH]`: scratch sheet for looking at all photos of a frame.
- `ebd_views.py OUT_DIR`, `zenni_views.py OUT_DIR`: the view labels and notes written after looking at
  every photo.
- `finalize.py META.json FRAME_DIR VIEWS.json HH:MM:SS`: writes sizes.json (pixel size, bytes, SHA-256,
  download time from the fetch log) and appends missing lines to `data/SOURCES.md`.
