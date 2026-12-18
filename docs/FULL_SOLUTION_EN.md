# MOOC2-ROBOT Desktop Embodied Robotic Arm — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../bom/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 桌面总线舵机版约 ¥800 ~ ¥950
- **Machine-Readable BOM**: [`../bom/BOM.csv`](../bom/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 执行器 | STS3215 串口总线舵机（或 2-FOC 方案） | 12V 30kg 磁编码总线舵机 | 6 | ¥95 | 轻量桌面推荐配置 |
| 主控 | ESP32-S3 + 总线舵机驱动扩展板 | 支持 USB/Wi-Fi/BLE | 1 | ¥65 | 单线串联走线极简 |
| 电源 | 12V 5A 直流电源适配器 | DC 5.5x2.1 | 1 | ¥35 | 桌面即插即用 |
| 结构 | 3D 打印桌面臂件 + 底座配重 | PLA+ 约 0.8 kg | 1套 | ¥65 | 由 mooc2_desktop_arm.scad 导出 |
| 末端 | Rotary_Gripper_EE 或两指微型夹爪 | Ø44 mm 法兰 | 1 | ¥90 | 支持快换拓展 |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad/parametric/mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `PLA+ | 0.4 mm 喷嘴 | 层高 0.20 mm | 4 层壁 | 连杆 35% 陀螺填充，底座 50%`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: Supports two electronics tiers: (A) Lightweight desktop: ESP32-S3 + 6× serial bus servos (`STS3215`, 12V 5A); (B) Research FOC tier: reuse `6-DOF_Articulated_Robot_ArmV1` 2-FOC + 5010 actuators.
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_mooc2_arm_sdk.py
   ```
3. Reference SDK module: [`../software/mooc2_arm_sdk.py`](../software/mooc2_arm_sdk.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 运行 `pytest tests/test_mooc2_arm_sdk.py` 全部通过（2/2）。
- [ ] 在 `AISCAD` 打开 `cad/parametric/mooc2_desktop_arm.scad` 验证多零件拆解与 `q1..q5` 参数联动。
- [ ] 桌面满臂展抓取 200 g 负载执行 10 次抓放循环无底座翘起与舵机过温。
