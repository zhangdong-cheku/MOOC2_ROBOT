# 设计优化与代码升级报告 / Design & Code Optimization Guide

> 适用项目：**木克兔桌面具身机械臂（MOOC2-ROBOT） (`MOOC2_ROBOT`)** · 开源协议：`MIT` · 参数化 CAD 兼容 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)**

---

## 一、参数化 CAD 设计优化（AISCAD / OpenSCAD 原生兼容）

- **新增参数化模型**：[`../cad/parametric/mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad)
- **解决的工程痛点**：完整参数化 5-DOF 桌面具身机械臂结构模型（连杆尺寸与 Python SDK 同步，支持直接导入 AISCAD 拆装仿真）
- **English Summary**: Parametric 5-DOF desktop arm kinematic assembly synced with Python SDK & ready for AISCAD simulation

> [!TIP]
> 直接在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 中打开 `.scad` 文件，即可实时拖动右侧参数滑块调节公差与尺寸、执行多零件 `.scadz` 拆解与体素 FEM 校核，并一键导出 `.STL` / `.STEP` / `.3MF` 用于 3D 打印。

---

## 二、机械结构、3D 打印 DFM 与电控设计优化（中文）

1. **AISCAD 参数化工作流**：直接用 [`AISCAD`](https://github.com/zhangdong-cheku/AISCAD) 打开 [`mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad)，自定义 `l2_upper` / `l3_fore` 臂长后执行一键体素 FEM 校核与刚体运动仿真。
2. **桌面免打孔防倾覆底座**：底座内部预留配重腔（可填充 M10 螺母/钢珠约 `1.2 kg`）并贴附硅胶防滑垫，无需夹桌即可稳定抓持 `300 g` 桌面物件。
3. **磁吸/燕尾快换末端**：腕部采用 Ø44 mm 标准快换法兰，可在 10 秒内切换两指夹爪、真空吸盘、画笔或轻型激光头。
4. **与 6-DOF V1 清晰分工**：桌面轻量教学与快速原型首选 MOOC2-ROBOT，大负载高精度 FOC 科研首选 `6-DOF_Articulated_Robot_ArmV1`。

### 推荐 3D 打印与加工工艺参数
- `PLA+ | 0.4 mm 喷嘴 | 层高 0.20 mm | 4 层壁 | 连杆 35% 陀螺填充，底座 50%`

---

## 三、Mechanical, DFM & Electrical Optimizations (English)

1. **AISCAD Parametric Workflow**: Open [`mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad) in `AISCAD` to customize link lengths and run instant FEM & rigid-body simulation.
2. **Weighted Non-Clamp Base**: Fill the base cavity with ~`1.2 kg` ballast + silicone feet for stable `300 g` desktop grasping without desk clamps.
3. **Quick-Swap Tool Flange**: Standardized Ø44 mm wrist mount swaps grippers, vacuum cups, or pens in under 10 seconds.
4. **Clear Ecosystem Role**: Compact desktop STEM/maker platform complementing the heavier FOC-driven `6-DOF_Articulated_Robot_ArmV1`.

---

## 四、代码架构与安全优化摘要 / Code Optimization Summary

### 中文
- 新增桌面具身机械臂运动学与任务规划 SDK [`software/mooc2_arm_sdk.py`](../software/mooc2_arm_sdk.py)：内置紧凑桌面臂连杆几何（`95 / 145 / 135 / 55 mm`）、关节软限位保护、正运动学解算与 6 步标准抓放状态机（`plan_pick_and_place`）。
- 新增 2 项 `pytest` 单元测试 [`tests/test_mooc2_arm_sdk.py`](../tests/test_mooc2_arm_sdk.py) 验证直立高度（`430 mm`）、限位截断与抓放流程。

### English
- Added desktop arm kinematics & pick-and-place SDK [`software/mooc2_arm_sdk.py`](../software/mooc2_arm_sdk.py) with compact geometry (`95 / 145 / 135 / 55 mm`), joint clamping, FK, and 6-step pick-and-place planner.
- Added 2 `pytest` unit tests in [`tests/test_mooc2_arm_sdk.py`](../tests/test_mooc2_arm_sdk.py).

### 本地自动化测试命令 / Verification Command
```bash
pytest -v tests/test_mooc2_arm_sdk.py
```
