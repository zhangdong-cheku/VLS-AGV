<div align="center">

# VLS-AGV

**垂直滑台自主机器人小车（Vertical Linear Stage AGV）**  
680 × 412 × 1121 mm 五层模块化架构 · 360° 旋转空心转盘 + 700 mm 滚珠丝杆垂直滑台 · 全套 SolidWorks 装配体与工程图 · 双 ESP32-S3 视觉巡线 & BLE 步进差速控制

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Dimensions](https://img.shields.io/badge/Size-680%C3%97412%C3%971121%20mm-2563eb.svg)](#五层核心机械架构)
[![Software](https://img.shields.io/badge/Control-ESP32--S3%20CAM%20%2B%20OpenCV%20%2B%20BLE-0f766e.svg)](#双-esp32-s3-视觉巡线与-ble-步进控制)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

<p align="center">
  <img src="./pictures/垂直滑台小车.jpg" alt="VLS-AGV 垂直滑台自主机器人小车外观" width="640"/>
</p>

## 项目简介

**VLS-AGV（Vertical Linear Stage AGV）** 是由 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 开源的低成本、可二次开发移动操作底盘方案（基于 **MIT 协议** 开源）。

针对商用 AGV 与移动升降操作平台成本高、封闭难拓展的痛点，VLS-AGV 创新性地融合 **差速移动减震底盘 + 14 寸空心旋转转盘 + 700 mm 有效行程滚珠丝杆垂直滑台 + 2020 工业铝型材机械臂拓展底座**，可直接搭载 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) 或双臂系统，适配仓储货架存取、车间工序转运、实验室样品搬运与具身智能移动操作（Mobile Manipulation）科研教学。

<p align="center">
  <img src="./pictures/垂直滑台小车.gif" alt="VLS-AGV 移动与升降作业演示" width="640"/>
</p>

---

## 五层核心机械架构

整机外形尺寸：**`680 mm × 412 mm × 1121 mm`**（长 × 宽 × 高），由下至上分为五大独立模块：

1. **底盘层（移动与减震）**：双主动编码器包胶计米轮（Ø80 mm，周长 250 mm）由 57 步进电机（`2305HS50D8-30`）驱动，配合 2 枚 3 寸刹车万向从动轮及 6 根加粗双簧减震弹簧，兼顾载重与行驶平稳性。
2. **底座层（承载机架）**：不锈钢圆角矩形管焊接/装配承载框架，承接上部旋转与垂直升降载荷。
3. **回转支承层（左右旋转）**：14 寸镀锌空心转盘（外径 350 mm）配合 260 kg 大扭矩 775 舵机，实现上部垂直滑台与机械臂的水平回转作业。
4. **直线滑动模组层（垂直升降）**：GX80 双导轨滚珠丝杆直线模组（有效行程 **700 mm**，57 步进电机驱动），提供宽范围垂直高度调节。
5. **机械臂拓展层（开放接口）**：采用欧标 2020 工业铝型材框架，方便用户快速固定单臂、双臂、夹爪或各类传感器载荷。

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 参数化 CAD (`.scadz`) 与物理运动仿真 (v1.3.0)

> **专用打开与物理仿真软件**：本仓库所有参数化 CAD 资产及整机多体运动机构均已提供原生 **`.scadz`** 工程包，需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、调参拆解并运行刚体物理仿真（已通过 Manifold 几何编译与 `Rapier3D` `18` 刚体节点动态仿真测试）。

<p align="center">
  <img src="./aiscad/vls_agv_aiscad_sim.gif" alt="VLS-AGV AISCAD 物理运动仿真动画" width="680"/>
</p>

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/VLS_AGV_AISCAD_Sim.scadz`](./aiscad/VLS_AGV_AISCAD_Sim.scadz)** | **⚡ 多部件物理运动仿真总装包** (`assembly` + `sim.rigid`) | 用 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 运动（详细说明见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/agv_cam_and_2020_bracket.scadz`](./aiscad/agv_cam_and_2020_bracket.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad_parametric/agv_cam_and_2020_bracket.scadz`](./cad_parametric/agv_cam_and_2020_bracket.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

### v1.3.0 工程升级要点
- 明确双板职责解耦：`CameraWebServer.ino` 默认通过 `#define ENABLE_CAM_BOARD_STEPPER 0` 仅专注 Wi-Fi MJPEG 图传；运动统一由 `esp32s3_stepper_ble.ino` 负责。
- 在 `esp32s3_stepper_ble.ino` 中补齐 **GX80 垂直滚珠丝杠升降指令 `LIFT <0..700>` / `HOME_LIFT`（含上下限位开关互锁）、第五层旋转台指令 `TURN <0..360>` 与 `ESTOP` 全轴急停**。
- 新增 ROS 2 `cmd_vel` 桥接器 [`软件/xunji/ros2_cmd_vel_bridge.py`](./软件/xunji/ros2_cmd_vel_bridge.py)、整车 [`urdf/vls_agv.urdf`](./urdf/vls_agv.urdf)、相机支架 [`cad_parametric/stl/agv_cam_and_2020_bracket.stl`](./cad_parametric/stl/agv_cam_and_2020_bracket.stl) 及 ESP32-S3 编译 CI。

---
<!-- AISCAD_SECTION_END -->

## 目录结构

```text
VLS-AGV/
├── 三维模型/
│   ├── 垂直滑台自主机器人小车.SLDASM        # 整车 SolidWorks 总装配体（请保持子目录路径不变）
│   ├── 底盘与底座/                         # 底盘、底座、57 步进电机与编码器计米轮模型
│   ├── 减震/                               # 减震弹簧与螺栓组件装配体
│   ├── 万向轮/                             # 万向从动轮装配体与零件
│   ├── 转盘/                               # 14 寸空心转盘与直线模组底座装配体
│   ├── 舵机/                               # 260 kg 大扭矩舵机与舵盘组件
│   ├── 直线模组/                           # GX80 滚珠丝杆与 57 电机装配体
│   └── 机械拓展层/                         # 2020 铝型材机械臂拓展底座装配体
├── 视图/                                   # 5 张 PDF 工程视图（正视图 / 俯视图 / 侧视图 / 后视图 / 外貌图）
├── Bom表.xls                               # 完整含参考单价与采购链接的机械物料表
├── 软件/
│   ├── Readme.docx                         # 图文版硬件接线与软件运行指南
│   └── xunji/
│       ├── CameraWebServer/                # ESP32-S3-CAM Wi-Fi 图传与备用步进控制固件
│       ├── esp32s3_stepper_ble/
│       │   └── esp32s3_stepper_ble.ino     # ESP32-S3 双步进电机独立 BLE 差速控制固件
│       ├── camera_stream.py                # Python OpenCV 红色地标视觉巡线 + Bleak BLE 控车上位机
│       ├── requirements.txt                # Python 依赖清单（opencv-python / numpy / bleak）
│       └── simple_install.py / install_packages.py  # 一键国内镜像依赖安装脚本
├── pictures/                               # 整机实拍图与运行 GIF
├── QQ群/                                   # 开源社区交流群二维码
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                                 # MIT 开源许可证
```

---

## 硬件物料清单（BOM 摘要）

> 完整含紧固件、不锈钢矩形管下料尺寸及采购链接请见 [`Bom表.xls`](./Bom表.xls)。

| 类别 | 名称 | 规格型号 | 数量 | 备注 |
|---|---|---|---:|---|
| 驱动轮组 | 编码器包胶计米轮 | Ø80 mm（周长 250 mm），孔径 8 mm | 2 个 | 主动驱动轮 |
| 驱动电机 | 57 步进电机 + 电驱 | 汉德保 `2305HS50D8-30` + `HDB545E` 驱动器 | 2 套 | 差速驱动主动轮（24V 供电） |
| 从动减震 | 万向轮 & 减震弹簧 | 3 寸刹车橡胶万向轮 ×2、吊机加粗双簧 ×6 | 1 套 | 支撑与减震 |
| 旋转机构 | 空心转盘 & 大扭矩舵机 | 14 寸镀锌转盘（Ø350 mm）+ 260 kg 775 舵机套装 | 1 套 | 水平回转作业 |
| 升降模组 | GX80 直线滑动模组 | 双导轨滚珠丝杆，有效行程 700 mm，配 57 电机 | 1 套 | 垂直高度调节 |
| 拓展框架 | 工业铝型材 & 矩形管 | 欧标 2020 铝型材（815 mm）+ 角码/槽内件 + 不锈钢矩形管 | 1 套 | 下料长度详见 `Bom表.xls` |
| 电控视觉 | ESP32-S3 双板套件 | ESP32-S3-CAM ×1（图传）+ ESP32-S3 ×1（BLE 步进控车）+ 24V 电源 | 1 套 | 也可均使用 ESP32-S3-CAM |

---

## 双 ESP32-S3 视觉巡线与 BLE 步进控制

```mermaid
flowchart LR
    CAM["ESP32-S3-CAM<br/>Wi-Fi 视频流"] -->|HTTP MJPEG| PC["PC 上位机<br/>camera_stream.py<br/>OpenCV HSV 红色地标偏移计算"]
    PC -->|"BLE UART (ESP32_Stepper_BLE)<br/>SPEEDL&lt;l&gt;,R&lt;r&gt; / S"| MCU["ESP32-S3<br/>esp32s3_stepper_ble.ino"]
    MCU -->|STEP/DIR/EN| DRV["双 HDB545E 驱动器<br/>+ 57 步进电机"]
```

### 1. 步进控制板引脚映射 (`esp32s3_stepper_ble.ino`)
- **右电机**：`R_STEP_PIN = GPIO 4`，`R_DIR_PIN = GPIO 5`，`R_ENABLE_PIN = GPIO 6`（低电平使能）
- **左电机**：`L_STEP_PIN = GPIO 12`，`L_DIR_PIN = GPIO 19`，`L_ENABLE_PIN = GPIO 14`（低电平使能）
- **BLE 参数**：设备名 `ESP32_Stepper_BLE`，Service `4fafc201-1fb5-459e-8fcc-c5c9c331914b`

### 2. 快速运行步骤
1. **烧录摄像头端**：打开 [`软件/xunji/CameraWebServer/CameraWebServer.ino`](./软件/xunji/CameraWebServer/CameraWebServer.ino)，将 `ssid` 与 `password` 改为你的 2.4GHz Wi-Fi 后上传至 ESP32-S3-CAM，在串口监视器记录其局域网 IP。
2. **烧录步进底盘端**：打开 [`软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino`](./软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino) 上传至第二块 ESP32-S3。
3. **启动视觉巡线上位机**：
   ```bash
   cd 软件/xunji
   pip install -r requirements.txt
   python camera_stream.py
   ```
   支持自动识别地面红色地标纠偏，也可按提示切换至手动命令模式（如 `SPEEDL100,R100`、`S` 急停）。

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad_parametric/agv_cam_and_2020_bracket.scad`](./cad_parametric/agv_cam_and_2020_bracket.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`bom/BOM.csv`](./bom/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`软件/xunji/agv_kinematics.py`](./软件/xunji/agv_kinematics.py) · [`tests/test_agv_kinematics.py`](./tests/test_agv_kinematics.py) | 运行 `pytest -v tests/test_agv_kinematics.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 移动与整机平台 | **[VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV)** | **本项目**：垂直滑台自主机器人小车（全套 SolidWorks、工程图与视觉巡线 BLE 控车） |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机集成路线图 |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 六自由度关节式机械臂（可搭载于本小车 2020 拓展底座） |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 行星摆线复合减速机 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 双摆线关节执行器 |
| 机械臂与关节 | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | 木克兔桌面具身机械臂 |
| 末端执行器 | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10 舵机五指灵巧操作手 |
| 末端执行器 | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 旋转手腕开合夹爪末端执行器 |
| 感知与遥操作 | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 仿生多舵机具身感知头 |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器 |
| 感知与遥操作 | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | 手部视觉姿态感知系统 |
| 感知与遥操作 | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | 机械臂远程遥操作系统 |

---

## 致谢与社区

感谢项目组成员 **李小峰**、**田许杰** 在结构设计、工程出图与巡线控制开发中的贡献，感谢 **张冬老师** 在项目方案上的精准指导，也感谢项目组其他成员的通力协作。

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

## 开源协议

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。
