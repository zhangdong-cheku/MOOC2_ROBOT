"""Lesson 03 — Vision Centroid -> 6-Step Desktop Color Block Pick-and-Place."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software"))
from mooc2_arm_sdk import format_usb_joint_command, ik_desktop_arm, plan_pick_and_place

if __name__ == "__main__":
    pick_q = ik_desktop_arm(190.0, 40.0, 95.0, tool_pitch_deg=110.0)
    place_q = ik_desktop_arm(170.0, -60.0, 95.0, tool_pitch_deg=110.0)
    for stage, q in plan_pick_and_place(pick_q, place_q):
        grip = 20 if stage in ("GRASP_CLOSE", "LIFT_PRE_PLACE", "DESCEND_PLACE") else 95
        print(stage, "->", format_usb_joint_command(q, grip).strip())
