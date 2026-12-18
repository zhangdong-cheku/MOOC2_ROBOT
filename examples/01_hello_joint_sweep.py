"""Lesson 01 — Joint-Space Sweep & STS3215 Bus Packet Inspection."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software"))
from mooc2_arm_sdk import encode_sts3215_write_pos, format_usb_joint_command

if __name__ == "__main__":
    for yaw in (-30.0, 0.0, 30.0):
        print(format_usb_joint_command([yaw, 20.0, 45.0, 0.0, 25.0], gripper_pct=80).strip())
        print("  STS3215 ID1 hex:", encode_sts3215_write_pos(1, yaw).hex(" ").upper())
