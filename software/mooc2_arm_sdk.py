"""MOOC2-ROBOT Desktop Embodied Robotic Arm — Kinematics, IK & STS3215 Bus SDK (v1.3.0)."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Sequence, Tuple

DESKTOP_LINK_MM = (95.0, 145.0, 135.0, 55.0)  # base d1, upper l2, forearm l3, quick-swap tool l4
DESKTOP_LIMITS_DEG: Tuple[Tuple[float, float], ...] = (
    (-170.0, 170.0),
    (-85.0, 85.0),
    (-130.0, 130.0),
    (-180.0, 180.0),
    (-95.0, 95.0),
)

STS3215_CENTER_STEPS = 2048
STS3215_STEPS_PER_REV = 4096


@dataclass(frozen=True)
class EndEffectorPose:
    x_mm: float
    y_mm: float
    z_mm: float


def clamp_desktop_joints(q_deg: Sequence[float]) -> List[float]:
    if len(q_deg) != 5:
        raise ValueError("MOOC2-ROBOT expects 5 joint angles")
    return [max(lo, min(hi, float(v))) for v, (lo, hi) in zip(q_deg, DESKTOP_LIMITS_DEG)]


def fk_desktop_arm(q_deg: Sequence[float]) -> EndEffectorPose:
    q = [math.radians(a) for a in clamp_desktop_joints(q_deg)]
    d1, l2, l3, l4 = DESKTOP_LINK_MM
    r = l2 * math.sin(q[1]) + l3 * math.sin(q[1] + q[2]) + l4 * math.sin(q[1] + q[2] + q[4])
    z = d1 + l2 * math.cos(q[1]) + l3 * math.cos(q[1] + q[2]) + l4 * math.cos(q[1] + q[2] + q[4])
    return EndEffectorPose(round(r * math.cos(q[0]), 2), round(r * math.sin(q[0]), 2), round(z, 2))


def ik_desktop_arm(x_mm: float, y_mm: float, z_mm: float, tool_pitch_deg: float = 90.0) -> List[float]:
    """Analytical 5-DOF desktop IK (default tool_pitch_deg=90 -> horizontal/downward approach)."""
    d1, l2, l3, l4 = DESKTOP_LINK_MM
    q0 = math.atan2(y_mm, x_mm)
    r_tot = math.hypot(x_mm, y_mm)
    pitch = math.radians(tool_pitch_deg)
    r_wc = r_tot - l4 * math.sin(pitch)
    z_wc = (z_mm - d1) - l4 * math.cos(pitch)
    dist_sq = r_wc * r_wc + z_wc * z_wc
    dist = math.sqrt(dist_sq)
    if dist > (l2 + l3) or dist < abs(l2 - l3):
        raise ValueError(f"Target ({x_mm}, {y_mm}, {z_mm}) outside desktop workspace")
    cos_q2 = max(-1.0, min(1.0, (dist_sq - l2 * l2 - l3 * l3) / (2.0 * l2 * l3)))
    q2 = math.acos(cos_q2)
    q1 = math.atan2(r_wc, z_wc) - math.atan2(l3 * math.sin(q2), l2 + l3 * math.cos(q2))
    q4 = pitch - q1 - q2
    return clamp_desktop_joints([math.degrees(q0), math.degrees(q1), math.degrees(q2), 0.0, math.degrees(q4)])


def deg_to_sts3215_steps(angle_deg: float) -> int:
    """Convert [-180..+180] deg into STS3215 12-bit position [0..4095] centered at 2048."""
    raw = int(round(STS3215_CENTER_STEPS + (float(angle_deg) / 360.0) * STS3215_STEPS_PER_REV))
    return max(0, min(4095, raw))


def encode_sts3215_write_pos(servo_id: int, angle_deg: float, move_time_ms: int = 400, speed_steps_s: int = 1200) -> bytes:
    """Build Feetech STS3215 binary UART WRITE_DATA (0x03) packet to REG_GOAL_POSITION (0x2A)."""
    if not (1 <= servo_id <= 253):
        raise ValueError("servo_id must be 1..253")
    pos = deg_to_sts3215_steps(angle_deg)
    t_val = max(0, min(30000, int(move_time_ms)))
    spd = max(0, min(4095, int(speed_steps_s)))
    params = [
        0x2A,
        pos & 0xFF,
        (pos >> 8) & 0xFF,
        t_val & 0xFF,
        (t_val >> 8) & 0xFF,
        spd & 0xFF,
        (spd >> 8) & 0xFF,
    ]
    length = len(params) + 2
    inst = 0x03
    chk = (~(servo_id + length + inst + sum(params))) & 0xFF
    return bytes([0xFF, 0xFF, servo_id, length, inst, *params, chk])


def format_usb_joint_command(q_deg: Sequence[float], gripper_pct: int = 100) -> str:
    clamped = clamp_desktop_joints(q_deg)
    g = max(0, min(100, int(gripper_pct)))
    vals = ",".join(f"{v:.1f}" for v in clamped)
    return f"J:{vals},{g}\n"


def plan_pick_and_place(
    pick_q: Sequence[float],
    place_q: Sequence[float],
    lift_offset_j2_deg: float = -20.0,
) -> List[Tuple[str, List[float]]]:
    """Generate a safe 6-step desktop pick-and-place state sequence."""
    p_pick = clamp_desktop_joints(pick_q)
    p_place = clamp_desktop_joints(place_q)
    pre_pick = clamp_desktop_joints([p_pick[0], p_pick[1] + lift_offset_j2_deg, p_pick[2], p_pick[3], p_pick[4]])
    pre_place = clamp_desktop_joints([p_place[0], p_place[1] + lift_offset_j2_deg, p_place[2], p_place[3], p_place[4]])
    return [
        ("MOVE_PRE_PICK", pre_pick),
        ("DESCEND_PICK", p_pick),
        ("GRASP_CLOSE", p_pick),
        ("LIFT_PRE_PLACE", pre_place),
        ("DESCEND_PLACE", p_place),
        ("GRASP_OPEN", p_place),
    ]
