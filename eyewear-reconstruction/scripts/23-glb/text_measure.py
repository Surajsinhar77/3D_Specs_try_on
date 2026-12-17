"""Text-position measurement shared by the look check (2026-12-17, owner's closed-arm reviews; method from the review test,
research/23-glb.md 16). Same definitions on a shop photo and on a render:
- scale: the frame's dark horizontal extent (pixels darker than 110) = the seller front width (comparison scale, mm);
- letters: runs of bright columns (gap <= 2 px). On a render the part is also drawn ALONE on black with the same camera:
  a letter's visible share = its bright pixels in the whole-model picture / in the alone picture (hidden letters count);
  on a photo only visible letters exist: each run's bright height / the letter height.
- first_mm: where the first letter starts; last_visible_mm: where the last letter part with visible share > 0.05 ends.
Positions in mm from the frame's left outer edge."""
import numpy as np


def scale(gray, rows=None, width_mm=143.82):
    g = gray if rows is None else gray[rows[0]:rows[1]]
    cols = np.where((g < 110).any(axis=0))[0]
    return float(cols.min()), (cols.max() - cols.min()) / width_mm


def runs(mask_cols):
    c = np.where(mask_cols)[0]; out = []
    if not len(c):
        return out
    s = p = c[0]
    for x in c[1:]:
        if x - p > 2:
            out.append((int(s), int(p))); s = x
        p = x
    out.append((int(s), int(p))); return out


def photo_text(gray, box, threshold=170, scale_rows=None):
    left, ppm = scale(gray, scale_rows); x0, y0, x1, y1 = box
    b = gray[y0:y1, x0:x1] > threshold; rows = np.where(b.any(axis=1))[0]; cap = rows.max() - rows.min() + 1
    letters = [{"from_mm": round((x0 + a - left) / ppm, 2), "to_mm": round((x0 + c - left) / ppm, 2),
                "visible_share": round(float(np.ptp(np.where(b[:, a:c + 1].any(axis=1))[0]) + 1) / cap, 2)} for a, c in runs(b.any(axis=0))]
    return summary(letters, ppm)


def render_text(full, solo, threshold=120):
    left, ppm = scale(full); m = solo > threshold; letters = []
    for a, c in runs(m.any(axis=0)):
        own = m[:, a:c + 1]; vis = own & (full[:, a:c + 1] > threshold); vc = np.where(vis.any(axis=0))[0]
        # visible extent of the letter (a partly hidden letter ends where it is cut, as on the photo: same definition)
        letters.append({"from_mm": round((a - left) / ppm, 2), "to_mm": round((c - left) / ppm, 2), "visible_share": round(float(vis.sum() / own.sum()), 2),
                        "visible_from_mm": round((a + vc.min() - left) / ppm, 2) if len(vc) else None,
                        "visible_to_mm": round((a + vc.max() - left) / ppm, 2) if len(vc) else None})
    return summary(letters, ppm)


def summary(letters, ppm):
    # first / last VISIBLE pixel of the text (amended 2026-12-17: the render first used whole-letter ends, which jumps by
    # letters; the photo measures the visible part, so both now use the visible extent)
    vis = [l for l in letters if l["visible_share"] > 0.05]
    first = vis[0].get("visible_from_mm", vis[0]["from_mm"]) if vis else None
    last = vis[-1].get("visible_to_mm", vis[-1]["to_mm"]) if vis else None
    return {"px_per_mm": round(ppm, 3), "first_mm": first, "last_visible_mm": last,
            "letters_mostly_visible": sum(l["visible_share"] >= 0.5 for l in letters), "letters": letters}
