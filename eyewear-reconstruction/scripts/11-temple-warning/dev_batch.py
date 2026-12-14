"""Item 11, DEVELOPMENT ONLY: build11 + side overlay for a list of OLD frames, one after another.
Usage: python dev_batch.py OUT_DIR VARIANT FRAME [FRAME ...]
A failed frame is printed as FAIL and kept on record in OUT_DIR/dev_fail.txt.
"""
import os
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build11  # noqa: E402
import side_overlay  # noqa: E402

out, var = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for fid in sys.argv[3:]:
    if os.path.isdir(os.path.join(build11.FRESH, "eyebuydirect", fid)):
        sys.exit("refused: fresh frame given to the development batch")
    try:
        build11.run(fid, var, out)
        side_overlay.main(fid, var, out)
    except Exception as ex:  # noqa: BLE001
        print(fid, var, "FAIL", ex)
        with open(os.path.join(out, "dev_fail.txt"), "a", encoding="utf-8") as f:
            f.write(f"{fid} {var} {type(ex).__name__}: {ex}\n{traceback.format_exc()[-800:]}\n")
