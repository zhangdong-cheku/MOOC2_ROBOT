"""Lesson 02 — Planar Inverse Kinematics Circle Drawing on Desktop."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software"))
from mooc2_arm_sdk import fk_desktop_arm, ik_desktop_arm

if __name__ == "__main__":
    for k in range(8):
        ang = 2 * math.pi * k / 8
        tx, ty, tz = 180.0 + 25.0 * math.cos(ang), 25.0 * math.sin(ang), 120.0
        q = ik_desktop_arm(tx, ty, tz, tool_pitch_deg=90.0)
        fk = fk_desktop_arm(q)
        print(f"pt{k}: target=({tx:.1f},{ty:.1f},{tz:.1f}) -> q={q} -> fk=({fk.x_mm},{fk.y_mm},{fk.z_mm})")
