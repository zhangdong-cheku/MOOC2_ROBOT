# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/MOOC2_Desktop_Arm_AISCAD_Sim.scadz`](./aiscad/MOOC2_Desktop_Arm_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/mooc2_desktop_arm_aiscad_sim.gif`](./aiscad/mooc2_desktop_arm_aiscad_sim.gif)。
- 定型 v1 硬件基线为 **6× 飞特 STS3215 (12V, 30 kg·cm, 12-bit 磁编码串口总线舵机) + Ø44 mm 快换末端法兰**，发布选型报告 [`docs/HARDWARE_SELECTION.md`](./docs/HARDWARE_SELECTION.md)。
- 将示意模型升级为可直接切片打印的配重底座、STS3215 U 型架、镂空连杆与 Ø44 mm 快换法兰套件 [`cad/stl/mooc2_desktop_arm_kit.stl`](./cad/stl/mooc2_desktop_arm_kit.stl) 及 [`urdf/mooc2_robot.urdf`](./urdf/mooc2_robot.urdf)。
- 新增 ESP32-S3 单总线驱动固件 [`firmware/mooc2_sts3215_bus/mooc2_sts3215_bus.ino`](./firmware/mooc2_sts3215_bus/mooc2_sts3215_bus.ino)（编译 CI 覆盖）、SDK 逆运动学与 3 个独立 STEM 教学课程脚本（[`examples/`](./examples/)）。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：新增桌面具身机械臂运动学与任务规划 SDK [`software/mooc2_arm_sdk.py`](./software/mooc2_arm_sdk.py)：内置紧凑桌面臂连杆几何（`95 / 145 / 135 / 55 mm`）、关节软限位保护、正运动学解算与 6 步标准抓放状态机（`plan_pick_and_place`）。
- **代码优化**：新增 2 项 `pytest` 单元测试 [`tests/test_mooc2_arm_sdk.py`](./tests/test_mooc2_arm_sdk.py) 验证直立高度（`430 mm`）、限位截断与抓放流程。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad/parametric/mooc2_desktop_arm.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 重构中英文双语文档（`README.md` / `README_EN.md`），梳理应用场景矩阵、系统架构图、AISCAD 参数化建模协同入口与分阶段开源路线图。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **木克兔具身机械臂 (MOOC2-ROBOT)** 初始版本开源归档与基础文档发布。
