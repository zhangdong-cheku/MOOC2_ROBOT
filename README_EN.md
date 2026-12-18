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

## Acknowledgments & Community

Thanks to **Mingxing Ren (任明星)** for project iteration and data processing, **Prof. Dong Zhang (张冬)** for technical guidance, and all team members.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="280"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
