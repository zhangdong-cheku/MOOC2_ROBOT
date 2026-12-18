# MOOC2-ROBOT Desktop Embodied Robotic Arm — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**MOOC2-ROBOT Desktop Embodied Robotic Arm (`MOOC2_ROBOT`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>software/mooc2_arm_sdk.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: Compact desktop 5-DOF arm + quick-swap tool flange (`130 mm` footprint, `430 mm` upright height, ~`335 mm` reach), fully parametrized in [`mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad) for `AISCAD`.
- **Parametric CAD Add-on**: [`cad/parametric/mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad) (Parametric 5-DOF desktop arm kinematic assembly synced with Python SDK & ready for AISCAD simulation)
- **Fabrication Profile**: `PLA+ | 0.4 mm 喷嘴 | 层高 0.20 mm | 4 层壁 | 连杆 35% 陀螺填充，底座 50%`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: Supports two electronics tiers: (A) Lightweight desktop: ESP32-S3 + 6× serial bus servos (`STS3215`, 12V 5A); (B) Research FOC tier: reuse `6-DOF_Articulated_Robot_ArmV1` 2-FOC + 5010 actuators.
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: Unified Python SDK targeting USB serial (`115200` / `1M bps`) or BLE for STEM Python lessons and ROS 2.
- **Reference Python SDK**: [`software/mooc2_arm_sdk.py`](../software/mooc2_arm_sdk.py)
- **Automated Test Suite**: [`tests/test_mooc2_arm_sdk.py`](../tests/test_mooc2_arm_sdk.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
