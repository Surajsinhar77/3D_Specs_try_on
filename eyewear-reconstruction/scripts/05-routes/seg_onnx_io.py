"""Item 5 (A6): print the input and output names and shapes of the EfficientSAM ONNX files.
Usage: python seg_onnx_io.py
"""
import os
import sys

import onnxruntime as ort

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402

D = os.path.join(C.ROOT, "models", "efficientsam")
for f in ("efficientsam_ti_encoder.onnx", "efficientsam_ti_decoder.onnx"):
    s = ort.InferenceSession(os.path.join(D, f), providers=["CPUExecutionProvider"])
    print(f)
    for i in s.get_inputs():
        print("  in ", i.name, i.shape, i.type)
    for o in s.get_outputs():
        print("  out", o.name, o.shape, o.type)
