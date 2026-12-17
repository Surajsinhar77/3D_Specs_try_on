"""Part 11 (GLB) pipeline stage 1 (2026-12-17): the arm print images. For every ledger frame whose part 9 temple_print is
readable, draws the text exactly as printed (white on transparent) with Pillow's OWN bundled default font (no download,
no system font). That font has no square sign (U+25A1): it is drawn as a small outline box, never as a wrong glyph.
Output: results/23-glb/prints/<product_id>.png and prints.json {product_id: {text, width_px, height_px}} (the Node build
reads the aspect ratio). Deterministic: same text -> same bytes."""
import json, pathlib, re
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/23-glb/prints"; OUT.mkdir(parents=True, exist_ok=True)
C = json.loads((ROOT / "results/23-glb/render-choices.json").read_text(encoding="utf-8"))["temple_print"]
R = json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8"))["records"]
SQ = "□"; PX = 64                                           # font size in pixels (image resolution only)
font = ImageFont.load_default(size=PX); col = tuple(C["text_colour"]) + (255,)


def draw(text):
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    asc, desc = font.getmetrics(); h = asc + desc + 8
    parts, widths = text.split(SQ), []
    for i, p in enumerate(parts):
        widths.append(probe.textlength(p, font=font))
        if i < len(parts) - 1:
            widths.append(0.62 * asc)                            # the square sign's advance
    w = int(sum(widths)) + 16
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img); x = 8
    for i, p in enumerate(parts):
        d.text((x, 4), p, font=font, fill=col); x += probe.textlength(p, font=font)
        if i < len(parts) - 1:
            s = 0.5 * asc; y0 = 4 + asc - s - 2
            d.rectangle([x + 0.06 * asc, y0, x + 0.06 * asc + s, y0 + s], outline=col, width=max(2, PX // 20))
            x += 0.62 * asc
    return img


index = {}
for r in R:
    tp = r["parts"]["details"]["temple_print"]
    if tp.get("readability") != "readable":
        continue
    pid = r["identity"]["product_id"]; img = draw(tp["value"])
    img.save(OUT / f"{pid}.png", optimize=False)
    index[pid] = {"text": tp["value"], "width_px": img.width, "height_px": img.height}
(OUT / "prints.json").write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(index), "print images")

# Brand word print on the inner arm (added 2026-12-17 after the owner's closed-arm comparison: "EYEBUYDIRECT CE" was
# missing). Drawn ONLY where part 9 recorded the brand as plain words ("<WORD> (word only), wearer's <side> inner
# temple", counted by show_fields.py: 2 of 29); an "icon + word" brand is not drawn (the icon's shape is not recorded),
# nor a partly hidden one. Plain compliance marks of part 9 (e.g. CE) follow the word, as on the frame.
LOGO = re.compile(r"^(\S+) \(word only\), wearer's (left|right) inner temple$")
# Brand word layout (2026-12-17): where the frame's folded photo gave the word / gap / mark LENGTHS (fold-photo-fit.json,
# "brand_word_layout_mm"), each piece is drawn at that length; otherwise the default font as it is. The build turns
# image pixels into mm with cap_height_mm / (0.72 x PX) (frame_builder.mjs addLogo), so a length L mm = L / MM_PER_PX px.
FIT = json.loads((ROOT / "results/23-glb/fold-photo-fit.json").read_text(encoding="utf-8"))["frames"]
CAP_PX = 0.72 * PX; MM_PER_PX = C["cap_height_mm"] / CAP_PX


def glyphs(img):                                            # crop to the drawn columns (alpha > 0)
    cols = [x for x in range(img.width) if any(img.getpixel((x, y))[3] for y in range(img.height))]
    return img.crop((cols[0], 0, cols[-1] + 1, img.height))


def to_mm_width(img, mm):                                   # stretch / squeeze a drawn piece to a length in mm
    return img if mm is None else img.resize((max(1, round(mm / MM_PER_PX)), img.height), Image.LANCZOS)


def compose(word, marks, lay):
    parts = [to_mm_width(glyphs(draw(word)), lay.get("word"))]
    for mk in marks:
        parts.append(to_mm_width(glyphs(draw(mk)), lay.get("marks", {}).get(mk)))
    gap = round(lay["gap"] / MM_PER_PX) if "gap" in lay else round(ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(" ", font=font)); w = sum(p.width for p in parts) + gap * (len(parts) - 1) + 16
    img = Image.new("RGBA", (w, parts[0].height), (0, 0, 0, 0)); x = 8
    for p in parts:
        img.alpha_composite(p, (x, 0)); x += p.width + gap
    return img


logos = {}
for r in R:
    det = r["parts"]["details"]; m = LOGO.match(str(det["brand_logo"]["value"]))
    if not m:
        continue
    marks = det["compliance_marking"]["value"]
    marks = [x for x in marks if re.fullmatch(r"[A-Z]+", x)] if isinstance(marks, list) else []
    # word and marks drawn apart with the frame's gap (amended 2026-12-17: two spaces gave a 3.2 mm gap before CE vs
    # 1.8 mm on the folded photo pl5143_3; one space still left the CE mark too wide, see MARK_WIDTH_PER_CAP)
    text = " ".join([m.group(1)] + marks); pid = r["identity"]["product_id"]; img = compose(m.group(1), marks, FIT.get(pid, {}).get("brand_word_layout_mm", {}))
    img.save(OUT / f"{pid}-logo.png", optimize=False)
    logos[pid] = {"text": text, "side": m.group(2), "width_px": img.width, "height_px": img.height,
                  "source": f"part 9 brand_logo '{det['brand_logo']['value']}' + compliance_marking {det['compliance_marking']['value']}"}
(OUT / "logos.json").write_text(json.dumps(logos, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(logos), "brand word images")
