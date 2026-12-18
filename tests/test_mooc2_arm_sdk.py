import math
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "software"))
from mooc2_arm_sdk import (
    deg_to_sts3215_steps,
    encode_sts3215_write_pos,
    fk_desktop_arm,
    ik_desktop_arm,
    plan_pick_and_place,
)


def test_upright_home_fk():
    pose = fk_desktop_arm([0, 0, 0, 0, 0])
    assert pose.x_mm == 0.0 and pose.y_mm == 0.0 and pose.z_mm == 430.0


def test_ik_fk_roundtrip_and_sts3215_packet():
    q = ik_desktop_arm(185.0, 35.0, 140.0, tool_pitch_deg=95.0)
    fk = fk_desktop_arm(q)
    assert math.isclose(fk.x_mm, 185.0, abs_tol=1.0)
    assert math.isclose(fk.y_mm, 35.0, abs_tol=1.0)
    assert math.isclose(fk.z_mm, 140.0, abs_tol=1.0)

    assert deg_to_sts3215_steps(0.0) == 2048
    pkt = encode_sts3215_write_pos(1, 0.0, move_time_ms=400, speed_steps_s=1200)
    assert pkt[:6] == bytes([0xFF, 0xFF, 0x01, 0x09, 0x03, 0x2A])
    chk = (~sum(pkt[2:-1])) & 0xFF
    assert pkt[-1] == chk


def test_pick_and_place_and_stem_lessons():
    seq = plan_pick_and_place([20, 35, 45, 0, 10], [-30, 40, 40, 0, 10])
    assert len(seq) == 6
    assert seq[0][0] == "MOVE_PRE_PICK" and seq[-1][0] == "GRASP_OPEN"
    for script in sorted((REPO_ROOT / "examples").glob("*.py")):
        res = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=15)
        assert res.returncode == 0
