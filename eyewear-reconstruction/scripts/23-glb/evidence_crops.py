"""Evidence crops for the GLB evidence register (research/23-glb.md 19), 2026-12-17, owner: "make sure save with evidence
with reason of why, so that in future new data set we know why this test case we have written".
The decisions of 23-glb.md 11-18 were taken on zoomed full-size crops of Bristol's shop photos and of renders; those
scratch crops were deleted. This script re-makes them reproducibly into results/23-glb/evidence/register/ (each crop
zoomed, with a grid every 25 picture pixels), and writes register/index.json with what each crop shows and which register
line uses it. Shop photos: INTERNAL R&D ONLY. Usage: python evidence_crops.py"""
import json, pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/23-glb/evidence/register"; OUT.mkdir(parents=True, exist_ok=True)
B = "data/shop-frames/eyebuydirect/ebd-bristol-matte-black-13603/"
CROPS = [  # name, picture, box (x0, y0, x1, y1), zoom, register line, what it shows
    ("pad-side", B + "pl5143_2.jpg", (300, 300, 760, 760), 2, "GLB-F3",
     "nose pad = black ridge of the front's plastic behind the rim (x 420-520, y 420-680); the light see-through strip beside it is the clear demo LENS seen edge-on"),
    ("pad-threequarter", B + "pl5143_1.jpg", (560, 480, 820, 760), 3, "GLB-F3",
     "same from the three-quarter photo: dark ridge x 650-720 running down from below the bridge; light strip x 720-790 = lens edge"),
    ("arm-wave-side", B + "pl5143_2.jpg", (250, 380, 2200, 850), 0.6, "GLB-F4",
     "near arm: straight from the hinge, lower edge dips (x about 950-1400), then bends down to a rounded tip"),
    ("folded-crossing", B + "pl5143_3.jpg", (150, 300, 1250, 800), 1, "GLB-F6, GLB-F11",
     "folded arms: the wearer's LEFT arm's drop crosses IN FRONT of the right arm and cuts its print after 'BRIST' + part of the next letter"),
    ("folded-brandword", B + "pl5143_3.jpg", (1150, 300, 2250, 800), 1, "GLB-F7, GLB-F10",
     "folded arms: 'EYEBUYDIRECT CE' fully visible on the wearer's left arm; the right arm's drop passes BEHIND it"),
    ("folded-hinge", B + "pl5143_3.jpg", (140, 340, 800, 480), 1.4, "GLB-F9",
     "folded right arm: hinge housing (short, rounded) and the print start 'BRISTO' further from the hinge than the model had it"),
    ("side-far-hinge-print", B + "pl5143_2.jpg", (600, 170, 1400, 310), 1.2, "GLB-F9",
     "side photo, far arm: hinge barrel + long plate, then the print; the camera stands in front, so the far arm shrinks toward the back (why the side photo cannot give the print start in mm)"),
    ("hinge-colour-side", B + "pl5143_2.jpg", (680, 180, 900, 260), 3, "GLB-F1, GLB-F2",
     "silver hinge on the far arm's inner side: the colour the render must reach (about 202,195,188)"),
]


def grid(img, x0, y0, sc):
    d = ImageDraw.Draw(img)
    for gx in range((x0 // 25 + 1) * 25, x0 + int(img.width / sc), 25):
        X = (gx - x0) * sc; d.line([(X, 0), (X, 12 if gx % 100 else 24)], fill=(255, 0, 0))
        if gx % 100 == 0:
            d.text((X + 2, 24), str(gx), fill=(255, 0, 0))
    for gy in range((y0 // 25 + 1) * 25, y0 + int(img.height / sc), 25):
        Y = (gy - y0) * sc; d.line([(0, Y), (12 if gy % 100 else 24, Y)], fill=(255, 0, 0))
        if gy % 100 == 0:
            d.text((26, Y + 2), str(gy), fill=(255, 0, 0))
    return img


index = []
for name, pic, (x0, y0, x1, y1), sc, line, what in CROPS:
    im = Image.open(ROOT / pic).convert("RGB").crop((x0, y0, x1, y1))
    im = grid(im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS), x0, y0, sc)
    out = OUT / f"{name}.png"; im.save(out)
    index.append({"file": out.relative_to(ROOT).as_posix(), "picture": pic, "box": [x0, y0, x1, y1], "zoom": sc, "register": line, "shows": what})
(OUT / "index.json").write_text(json.dumps({"what": __doc__.split("\n")[0], "use": "INTERNAL R&D ONLY", "crops": index}, indent=1), encoding="utf-8")
print(len(index), "evidence crops ->", OUT.relative_to(ROOT).as_posix())
