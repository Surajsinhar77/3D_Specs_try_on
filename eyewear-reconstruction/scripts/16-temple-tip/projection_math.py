"""Math check (2026-12-16) of the claim "the 3/4 taper ratio divides two different physical sizes". New script; nothing
existing is changed. Pure geometry, no photos.
Arm cross-section = rectangle: height h (direction n_h, in the arm's vertical plane, perpendicular to its axis) and
side-to-side thickness d (direction n_d = across, x). Orthographic view from direction p (object -> camera).
Image width across the arm's projected axis: w = h |n_h . u| + d |n_d . u|, u = unit image vector perpendicular to the
projected axis (support width of a rectangle projected onto u).
World: x across (+ = wearer's left), y up, z backwards (front face at z = 0, facing -z). Near arm on the wearer's right.
Camera in front-right-above: p = (-sin(yaw) cos(el), sin(el), -cos(yaw) cos(el)).
Straight part axis t = (0, 0, 1); drop axis t = (0, -sin a, cos a) with tip angle a (side view, measured 26.5-31.5 deg).
Test arm with NO taper (h_tip = h_pre): if the 3/4 ratio w_tip / w_pre stayed about 1, the claim would be wrong."""
import numpy as np


def width(t, n_h, n_d, p, h, d):
    t = t / np.linalg.norm(t); p = p / np.linalg.norm(p)
    tp = t - np.dot(t, p) * p; tp /= np.linalg.norm(tp)
    u = np.cross(p, tp); u /= np.linalg.norm(u)
    return h * abs(np.dot(n_h, u)) + d * abs(np.dot(n_d, u))


a = np.radians(29.0); h, d = 6.0, 4.0
t_s, nh_s = np.array([0, 0, 1.0]), np.array([0, 1.0, 0])
t_d, nh_d = np.array([0, -np.sin(a), np.cos(a)]), np.array([0, np.cos(a), np.sin(a)])
n_d = np.array([1.0, 0, 0])
print("no-taper arm (h 6, d 4, tip angle 29): ratio w_tip / w_pre over camera yaw (rows) and elevation (columns)")
els = [0, 10, 20, 30]
print("yaw\\el " + " ".join(f"{e:6d}" for e in els))
for yaw in (20, 30, 40, 50, 60, 70):
    row = []
    for el in els:
        y, e = np.radians(yaw), np.radians(el)
        p = np.array([-np.sin(y) * np.cos(e), np.sin(e), -np.cos(y) * np.cos(e)])
        row.append(width(t_d, nh_d, n_d, p, h, d) / width(t_s, nh_s, n_d, p, h, d))
    print(f"{yaw:6d} " + " ".join(f"{v:6.2f}" for v in row))
print("\nsame, d = 3 mm and d = 5 mm at yaw 45, el 15 (does the ratio depend on d?):")
for dd in (3.0, 4.0, 5.0):
    y, e = np.radians(45), np.radians(15)
    p = np.array([-np.sin(y) * np.cos(e), np.sin(e), -np.cos(y) * np.cos(e)])
    print(f"  d {dd}: ratio {width(t_d, nh_d, n_d, p, h, dd) / width(t_s, nh_s, n_d, p, h, dd):.3f}")
print("\nhow much of each width is height h vs thickness d (yaw 45, el 15):")
for name, t, nh in (("pre-bend", t_s, nh_s), ("drop", t_d, nh_d)):
    tt = t / np.linalg.norm(t); tp = tt - np.dot(tt, p) * p; tp /= np.linalg.norm(tp); u = np.cross(p, tp); u /= np.linalg.norm(u)
    print(f"  {name:8s}: h x {abs(np.dot(nh, u)):.2f} + d x {abs(np.dot(n_d, u)):.2f}")
