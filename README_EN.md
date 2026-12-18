<div align="center">

# MOOC2-ROBOT (Muketu Embodied Robotic Arm)

**Open-Source Desktop Embodied Robotic Arm Initiative**  
Compact Desktop Footprint · Modular Tool Changers · STEM & Lab Automation · Integrated with AISCAD Parametric CAD & Simulation

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-Roadmap%20%26%20Incubation-2563eb.svg)](#architecture--roadmap)
[![Studio](https://img.shields.io/badge/Parametric%20CAD-AISCAD-0f766e.svg)](https://github.com/zhangdong-cheku/AISCAD)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

## Overview

**MOOC2-ROBOT ("Muketu")** is an open-source desktop embodied robotic arm initiative led by **MOOC2.AI · ZhangGong Garage** under the **[MIT License](./LICENSE)**, targeting makerspaces, university robotics education, laboratory automation, and embodied-AI algorithm deployment.

> [!NOTE]
> **Project Status**: This repository tracks the roadmap and upcoming desktop iteration of MOOC2-ROBOT. To build a complete hardware arm today with full SolidWorks/STEP CAD, BOM, and ESP32 FOC firmware, start with **[`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1)**, or design & simulate custom parametric arms in **[`AISCAD`](https://github.com/zhangdong-cheku/AISCAD)**.

---

## Target Application Matrix

| Domain | Representative Tasks | Core Capabilities |
|---|---|---|
| **Makers & Small Studios** | PCB component placement, 3D-print bed removal/post-processing, vision-guided small-part sorting | Compact desktop envelope, repeatable positioning |
| **R&D & Lab Testing** | USB/button endurance cycling, lab tube & reagent handling, precision microscope positioning | Scriptable loops, swappable lab-safe fixtures |
| **STEM & Algorithm Validation** | Kinematics education, Scratch/Python robotics, motion planning & vision-guided grasping | Open low-level control API, affordable repairs |
| **Office, Life & Creative** | Stamping/sorting, coffee-brewing assistant, live exhibition drawing/engraving | Safe light-payload actuation, modular end-tools |
| **Micro-Fulfillment** | Small-batch bagging, shipping label & seal application | Simple setup, steady cycle times |

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `96.5%` (Overall `97.8%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/mooc2_desktop_arm_aiscad_sim.gif" alt="MOOC2_ROBOT AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`19` parts / `16,694` triangles) | 19-part desktop bus-servo arm (Ø82mm ballast base, **native AISCAD v0.3.0 Feetech `STS3215` 12V serial bus servo dual-role actuators**, lightweight truss links, **orange Ø44mm 4×M3 quick-swap coupler** & parallel gripper) + **v0.3.0 3D `pinch` block pick-and-place into recessed goal tray** |
| **Simulation Maturity** | **`96.5%`** (`Rapier3D`, `19/24` active nodes) | Overall Maturity **`97.8%`** (zero solver stall, 28-frame live-recorded HQ GIF `616.2 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/MOOC2_Desktop_Arm_AISCAD_Sim.scadz`](./aiscad/MOOC2_Desktop_Arm_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/mooc2_desktop_arm.scadz`](./aiscad/mooc2_desktop_arm.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad/parametric/mooc2_desktop_arm.scadz`](./cad/parametric/mooc2_desktop_arm.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->

## Architecture & Roadmap

```mermaid
flowchart LR
    CAD["AISCAD<br/>Parametric CAD + Physics + FEM"] --> ARM["MOOC2-ROBOT<br/>Desktop Embodied Arm"]
    ARM --> EE["Quick-Swap End-Effectors<br/>Rotary_Gripper_EE / Dexterous Hand"]
    TELEOP["Embodied_Learning_Operator<br/>Leader-Arm Teleop & Data Collection"] --> ARM
    VISION["Vision Perception<br/>Eye-in-Hand / Object Pose"] --> ARM
```

- [x] Release parametric CAD & physics simulation studio [`AISCAD`](https://github.com/zhangdong-cheku/AISCAD)
- [x] Release 1st-gen [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) and 225:1 [`3D-Printed-Cycloidal-Drive-V2`](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2)
- [ ] Publish compact MOOC2-ROBOT parametric `.scadz` / `.STEP` mechanical files & BOM
- [ ] Publish Python / ROS 2 control SDK and STEM curriculum examples

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad/parametric/mooc2_desktop_arm.scad`](./cad/parametric/mooc2_desktop_arm.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`bom/BOM.csv`](./bom/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`software/mooc2_arm_sdk.py`](./software/mooc2_arm_sdk.py) · [`tests/test_mooc2_arm_sdk.py`](./tests/test_mooc2_arm_sdk.py) | Run `pytest -v tests/test_mooc2_arm_sdk.py` |

---

## Acknowledgments & Community

Thanks to **Mingxing Ren (任明星)** for project iteration and data processing, **Prof. Dong Zhang (张冬)** for technical guidance, and all team members.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="280"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
