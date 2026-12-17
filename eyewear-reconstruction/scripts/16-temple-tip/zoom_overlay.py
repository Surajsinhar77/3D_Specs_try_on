"""Full-resolution crop (2x) of one tip overlay around its drop. Arg: spec file stem (e.g. Black_Cat-Eye_Glasses_2025621)."""
import sys, json, pathlib
import cv2

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/16-temple-tip"
stem = sys.argv[1]
iso = {r["spec"].replace(" ", "_").replace("#", ""): r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
t = iso[stem]["temples"]["single"]; bx, by = t["bend_px"]; ex, ey = t["end_px"]
im = cv2.imread(str(D / f"{stem}_tip.jpg"))
c = im[int(by) - 40:int(ey) + 40, int(bx) - 20:int(bx) + 260]
cv2.imwrite(str(D / f"zoom_{stem}.jpg"), cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))
print("ok")
