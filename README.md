<div align="center">

# MOOC2-ROBOT（木克兔具身机械臂）

**面向创客、科研实验室与 STEM 教育的开源桌面级具身机械臂计划**  
紧凑桌面部署 · 模块化末端拓展 · 视觉与具身算法实物验证 · 与 AISCAD 参数化建模仿真深度协同

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-Roadmap%20%26%20Incubation-2563eb.svg)](#系统定位与开源路线图)
[![Studio](https://img.shields.io/badge/Parametric%20CAD-AISCAD-0f766e.svg)](https://github.com/zhangdong-cheku/AISCAD)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

## 项目简介

**MOOC2-ROBOT（木克兔具身机械臂）** 是由 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 发起的轻量级桌面具身机械臂开源项目（基于 **MIT 协议** 开源）。

本项目聚焦 **“低门槛、高扩展、桌面级即插即用”** 的具身机械臂设计理念，面向个人创客工作室、高校机器人教学、实验室自动化测试与具身智能策略实物部署。

> [!NOTE]
> **项目当前状态**：本仓库作为 MOOC2-ROBOT 桌面具身机械臂系列的总体规划与后续迭代归档仓库。如需立即复刻已发布的完整机械臂 CAD、BOM 与 ESP32 FOC 固件，请先前往我们的成熟硬件版本 **[`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1)**，或使用 **[`AISCAD`](https://github.com/zhangdong-cheku/AISCAD)** 进行参数化机械臂结构设计与 MuJoCo/Rapier 运动仿真。

---

## 桌面机械臂核心应用场景

| 应用领域 | 典型落地场景 | 关键能力需求 |
|---|---|---|
| **创客与小型工作室** | PCB 元器件辅助插件、3D 打印成品取件/清理、小批量五金饰品视觉分拣摆盘 | 高重复定位精度、紧凑桌面占地 |
| **科研与实验室测试** | 电子按键/USB 插拔寿命测试、样品管移液搬运、显微镜下精密辅助定位 | 可编程脚本循环、可换防腐蚀/柔性夹具 |
| **STEM 教育与算法验证** | 运动学/逆解教学、Scratch/Python 编程入门、路径规划/避障/手眼视觉算法验证 | 开源可控底层接口、低成本易维护 |
| **办公生活与创意互动** | 自动盖章归档、桌面整理、咖啡冲泡联动、展会互动写字/绘画/激光雕刻 | 安全低负载运行、多末端快换接口 |
| **小型电商辅助打包** | 小件饰品/美妆装袋、面单与封口贴自动粘贴 | 稳定节拍、易部署调试 |

---

## 系统定位与开源路线图

```mermaid
flowchart LR
    CAD["AISCAD<br/>参数化建模 + 物理仿真 + FEM"] --> ARM["MOOC2-ROBOT<br/>桌面具身机械臂本体"]
    ARM --> EE["末端执行器快换<br/>Rotary_Gripper_EE / 灵巧手 / 吸盘 / 画笔"]
    TELEOP["Embodied_Learning_Operator<br/>主从遥操作与示范数据采集"] --> ARM
    VISION["视觉感知模块<br/>手眼标定与目标识别"] --> ARM
```

- [x] 发布参数化 CAD 与物理仿真工作台 [`AISCAD`](https://github.com/zhangdong-cheku/AISCAD)
- [x] 发布第一代开源六自由度机械臂 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) 与 225:1 双摆线关节 [`3D-Printed-Cycloidal-Drive-V2`](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2)
- [ ] 发布 MOOC2-ROBOT 桌面紧凑版参数化 `.scadz` / `.STEP` 结构模型与 BOM
- [ ] 发布 Python / ROS 2 SDK 与典型教学案例集

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad/parametric/mooc2_desktop_arm.scad`](./cad/parametric/mooc2_desktop_arm.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`bom/BOM.csv`](./bom/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`software/mooc2_arm_sdk.py`](./software/mooc2_arm_sdk.py) · [`tests/test_mooc2_arm_sdk.py`](./tests/test_mooc2_arm_sdk.py) | 运行 `pytest -v tests/test_mooc2_arm_sdk.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 机械臂与关节 | **[MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT)** | **本项目**：木克兔桌面具身机械臂总体规划与生态入口 |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 已发布的低成本 3D 打印六自由度关节式机械臂（含完整 CAD & FOC 固件） |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 行星摆线复合减速机与精度测试数据 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 双摆线关节执行器（SimpleFOC + BLE 上位机） |
| 末端执行器 | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10 舵机五指灵巧操作手 |
| 末端执行器 | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 旋转手腕开合夹爪末端执行器 |
| 感知与遥操作 | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 仿生多舵机具身感知头 |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器 |
| 感知与遥操作 | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | 手部视觉姿态感知系统 |
| 感知与遥操作 | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | 机械臂远程遥操作系统 |
| 移动与整机平台 | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | 垂直滑台自主机器人小车 |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机路线图 |

---

## 致谢与社区

感谢项目组成员 **任明星** 在项目迭代与数据处理中做出的贡献，感谢 **张冬老师** 在项目方案上的精准指导，也感谢项目组其他成员的通力协作。

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="280"/>
</p>

## 开源协议

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 参数化 CAD (`.scadz`) 与物理运动仿真 (v1.3.0)

> **专用打开与物理仿真软件**：本仓库所有参数化 CAD 资产及整机多体运动机构均已提供原生 **`.scadz`** 工程包，需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、调参拆解并运行刚体物理仿真（已通过 Manifold 几何编译与 `Rapier3D` `16` 刚体节点动态仿真测试）。

<p align="center">
  <img src="./aiscad/mooc2_desktop_arm_aiscad_sim.gif" alt="MOOC2_ROBOT AISCAD 物理运动仿真动画" width="680"/>
</p>

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/MOOC2_Desktop_Arm_AISCAD_Sim.scadz`](./aiscad/MOOC2_Desktop_Arm_AISCAD_Sim.scadz)** | **⚡ 多部件物理运动仿真总装包** (`assembly` + `sim.rigid`) | 用 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 运动（详细说明见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/mooc2_desktop_arm.scadz`](./aiscad/mooc2_desktop_arm.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad/parametric/mooc2_desktop_arm.scadz`](./cad/parametric/mooc2_desktop_arm.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

### v1.3.0 工程升级要点
- 定型 v1 硬件基线为 **6× 飞特 STS3215 (12V, 30 kg·cm, 12-bit 磁编码串口总线舵机) + Ø44 mm 快换末端法兰**，发布选型报告 [`docs/HARDWARE_SELECTION.md`](./docs/HARDWARE_SELECTION.md)。
- 将示意模型升级为可直接切片打印的配重底座、STS3215 U 型架、镂空连杆与 Ø44 mm 快换法兰套件 [`cad/stl/mooc2_desktop_arm_kit.stl`](./cad/stl/mooc2_desktop_arm_kit.stl) 及 [`urdf/mooc2_robot.urdf`](./urdf/mooc2_robot.urdf)。
- 新增 ESP32-S3 单总线驱动固件 [`firmware/mooc2_sts3215_bus/mooc2_sts3215_bus.ino`](./firmware/mooc2_sts3215_bus/mooc2_sts3215_bus.ino)（编译 CI 覆盖）、SDK 逆运动学与 3 个独立 STEM 教学课程脚本（[`examples/`](./examples/)）。

---
<!-- AISCAD_SECTION_END -->
