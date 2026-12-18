# 木克兔桌面具身机械臂（MOOC2-ROBOT） — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**木克兔桌面具身机械臂（MOOC2-ROBOT） (`MOOC2_ROBOT`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>software/mooc2_arm_sdk.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：紧凑桌面级 5-DOF + 快换末端接口（占地直径 `130 mm`，最大直立高度 `430 mm`，工作半径约 `335 mm`），全部连杆已由 [`mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad) 参数化定义，可在 `AISCAD` 中一键修改臂长并导出 `.STL`/`.STEP`。
- **参数化设计优化件**：[`cad/parametric/mooc2_desktop_arm.scad`](../cad/parametric/mooc2_desktop_arm.scad)（完整参数化 5-DOF 桌面具身机械臂结构模型（连杆尺寸与 Python SDK 同步，支持直接导入 AISCAD 拆装仿真））
- **制造与切片工艺**：PLA+ | 0.4 mm 喷嘴 | 层高 0.20 mm | 4 层壁 | 连杆 35% 陀螺填充，底座 50%

## 3. 电气与供电系统规范

- **核心电控与配电**：兼容两条低成本电控路线：(A) 桌面轻量版：ESP32-S3 + 6× 总线舵机（STS3215 / 12V 5A）；(B) 精密科研版：直接复用 `6-DOF_Articulated_Robot_ArmV1` 的 2-FOC + 5010 无刷闭环驱动。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：Python SDK 统一输出关节角向量，底层支持 USB 串口（`115200`/`1000000 bps`）与 BLE，方便衔接 Scratch/Python 教学或 ROS 2 MoveIt。
- **核心 Python SDK**：[`software/mooc2_arm_sdk.py`](../software/mooc2_arm_sdk.py)
- **自动化验证套件**：[`tests/test_mooc2_arm_sdk.py`](../tests/test_mooc2_arm_sdk.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
