import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software"))
from mooc2_arm_sdk import clamp_desktop_joints, fk_desktop_arm, plan_pick_and_place


def test_desktop_arm_fk_upright():
    pose = fk_desktop_arm([0, 0, 0, 0, 0])
    assert pose.x_mm == 0.0 and pose.y_mm == 0.0 and pose.z_mm == 430.0


def test_pick_and_place_plan():
    seq = plan_pick_and_place([10, 35, 40, 0, 15], [-45, 30, 45, 0, 15])
    assert len(seq) == 6
    assert seq[0][0] == "MOVE_PRE_PICK"
    assert seq[-1][0] == "GRASP_OPEN"
    assert clamp_desktop_joints([300, -200, 0, 0, 0])[0] == 170.0
