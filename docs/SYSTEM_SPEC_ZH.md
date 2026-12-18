# 垂直滑台自主机器人小车（VLS-AGV） — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**垂直滑台自主机器人小车（VLS-AGV） (`VLS-AGV`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>软件/xunji/agv_kinematics.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：整机 `680 × 412 × 1121 mm` 五层架构：Ø80 mm 编码器计米主动轮（周长 `250 mm`）+ 2×3 寸刹车万向轮 + 6 根减震双簧 + 14 寸空心转盘（Ø350 mm）+ GX80 双导轨滚珠丝杆垂直滑台（有效行程 `700 mm`）+ 2020 铝型材拓展底座。
- **参数化设计优化件**：[`cad_parametric/agv_cam_and_2020_bracket.scad`](../cad_parametric/agv_cam_and_2020_bracket.scad)（欧标 2020 铝型材可调俯角（35°）ESP32-S3-CAM 视觉巡线安装支架）
- **制造与切片工艺**：相机支架与理线件 PETG（4 层壁，50% 填充）| 主体结构按 视图/*.pdf 与 Bom表.xls 委托加工不锈钢矩形管与铝型材

## 3. 电气与供电系统规范

- **核心电控与配电**：24V 主电池/电源系统 → 2× `HDB545E` 步进驱动 + 2× `2305HS50D8-30` 57 步进电机（右：`STEP=4/DIR=5/EN=6`，左：`STEP=12/DIR=19/EN=14`）+ 1× GX80 升降 57 步进 + 1× 260 kg 转盘舵机 + 双 ESP32-S3（图传 + BLE 控车）。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：视觉流：`ESP32-S3-CAM` HTTP MJPEG（`:81/stream`）→ PC `camera_stream.py` OpenCV HSV 红色地标偏移解算 → BLE `ESP32_Stepper_BLE` 指令（`SPEEDL<l>,R<r>` / `F` / `S` / `STOP`）。
- **核心 Python SDK**：[`软件/xunji/agv_kinematics.py`](../软件/xunji/agv_kinematics.py)
- **自动化验证套件**：[`tests/test_agv_kinematics.py`](../tests/test_agv_kinematics.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
