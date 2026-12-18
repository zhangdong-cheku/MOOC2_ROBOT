"""MOOC2-ROBOT Desktop Embodied Robotic Arm — Kinematics & Trajectory SDK."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Sequence, Tuple

DESKTOP_LINK_MM = (95.0, 145.0, 135.0, 55.0)  # base, upper, forearm, tool
DESKTOP_LIMITS_DEG: Tuple[Tuple[float, float], ...] = (
    (-170.0, 170.0),
    (-85.0, 85.0),
    (-130.0, 130.0),
    (-180.0, 180.0),
    (-95.0, 95.0),
)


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
