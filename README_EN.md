<div align="center">

# VLS-AGV

**Vertical Linear Stage Autonomous Guided Vehicle (VLS-AGV)**  
680 × 412 × 1121 mm 5-Tier Modular Chassis · Hollow Slewing Turntable + 700 mm Ball-Screw Vertical Lift · Full SolidWorks CAD & Drawings · Dual ESP32-S3 Vision Line-Following & BLE Stepper Control

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Dimensions](https://img.shields.io/badge/Size-680%C3%97412%C3%971121%20mm-2563eb.svg)](#5-tier-mechanical-architecture)
[![Software](https://img.shields.io/badge/Control-ESP32--S3%20CAM%20%2B%20OpenCV%20%2B%20BLE-0f766e.svg)](#dual-esp32-s3-vision-guidance--ble-stepper-control)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

<p align="center">
  <img src="./pictures/垂直滑台小车.jpg" alt="VLS-AGV Autonomous Mobile Robot" width="640"/>
</p>

## Overview

**VLS-AGV (Vertical Linear Stage AGV)** is an affordable, open-source mobile manipulation platform created by **MOOC2.AI · ZhangGong Garage** under the **MIT License**.

Built to lower the barrier of commercial AGVs and mobile lift manipulators, VLS-AGV combines a **spring-suspended differential drive chassis**, a **14-inch hollow slewing turntable**, a **700 mm-stroke GX80 ball-screw vertical lift stage**, and a **2020 aluminum profile payload deck** ready to host robotic arms such as [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) for warehouse retrieval, workshop transfer, lab logistics, and mobile-manipulation research.

<p align="center">
  <img src="./pictures/垂直滑台小车.gif" alt="VLS-AGV Motion and Vertical Stage Demo" width="640"/>
</p>

---

## 5-Tier Mechanical Architecture

Overall dimensions: **`680 mm × 412 mm × 1121 mm`** (L × W × H):

1. **Drive & Suspension Chassis**: Dual Ø80 mm rubberized encoder wheels powered by NEMA-23 (`2305HS50D8-30`) steppers, paired with dual 3-inch locking caster wheels and 6 heavy-duty shock-absorbing springs.
2. **Load-Bearing Base Frame**: Stainless rectangular-tube frame supporting upper rotational and vertical loads.
3. **Slewing Turntable**: 14-inch galvanized hollow turntable (OD 350 mm) actuated by a 260 kg high-torque 775 servo for rotational positioning.
4. **Vertical Linear Stage**: GX80 dual-rail ball-screw stage (**700 mm effective stroke**, NEMA-23 stepper) for wide vertical reach.
5. **Robotic Arm Expansion Deck**: Modular 2020 industrial aluminum extrusion mount for arms, grippers, and sensors.

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `92.6%` (Overall `95.8%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/vls_agv_aiscad_sim.gif" alt="VLS-AGV AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`26` parts / `24,652` triangles) | 26-part 5-layer octagonal AGV (octagonal decks, 4×2020 pillars, dual treaded drive wheels, **coupled 2.2:1 rotating metering encoder wheels**, casters, 24V battery bay, OV2640 line camera, Layer-5 rotary turntable, **spinning GX80 1605 ball-screw lift**) + **AISCAD v0.3.0 live `followPartId` camera tracking** |
| **Simulation Maturity** | **`92.6%`** (`Rapier3D`, `30/30` active nodes) | Overall Maturity **`95.8%`** (zero solver stall, 28-frame live-recorded HQ GIF `914.5 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/VLS_AGV_AISCAD_Sim.scadz`](./aiscad/VLS_AGV_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/agv_cam_and_2020_bracket.scadz`](./aiscad/agv_cam_and_2020_bracket.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad_parametric/agv_cam_and_2020_bracket.scadz`](./cad_parametric/agv_cam_and_2020_bracket.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->

## Repository Structure

```text
VLS-AGV/
├── 三维模型/
│   ├── 垂直滑台自主机器人小车.SLDASM        # Top-level SolidWorks assembly (preserve paths)
│   ├── 底盘与底座/ / 减震/ / 万向轮/ / 转盘/ / 舵机/ / 直线模组/ / 机械拓展层/
├── 视图/                                   # 5 engineering drawings (front/top/side/rear/isometric PDFs)
├── Bom表.xls                               # Complete mechanical BOM with tube cut lengths & links
├── 软件/
│   ├── Readme.docx                         # Illustrated hardware & software walkthrough
│   └── xunji/
│       ├── CameraWebServer/                # ESP32-S3-CAM Wi-Fi MJPEG server firmware
│       ├── esp32s3_stepper_ble/
│       │   └── esp32s3_stepper_ble.ino     # ESP32-S3 dual-stepper BLE controller firmware
│       ├── camera_stream.py                # OpenCV red-marker line tracking + Bleak BLE host
│       ├── requirements.txt                # opencv-python, numpy, bleak
│       └── simple_install.py / install_packages.py
├── pictures/                               # Photo & animated GIF
├── QQ群/                                   # Community QR code
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                                 # MIT License
```

---

## Bill of Materials (Summary)

| Category | Component | Specification | Qty | Notes |
|---|---|---|---:|---|
| Drive Wheels | Rubber Encoder Wheels | Ø80 mm (250 mm circ.), 8 mm bore | 2 | Active drive wheels |
| Drive Motors | Steppers & Drivers | `2305HS50D8-30` + `HDB545E` drivers (24V) | 2 sets | Differential chassis drive |
| Suspension | Casters & Springs | 3" brake rubber casters ×2, heavy springs ×6 | 1 set | Stability & load isolation |
| Rotation | Turntable & Servo | 14" hollow turntable (Ø350 mm) + 260 kg 775 servo | 1 set | Yaw rotation stage |
| Vertical Lift | Linear Stage | GX80 dual-rail ball-screw (700 mm stroke, NEMA-23) | 1 set | Vertical lift axis |
| Frame | Extrusions & Tubing | 2020 aluminum profile (815 mm) + stainless tubing | 1 set | Cut specs in `Bom表.xls` |
| Electronics | Dual ESP32-S3 Kit | ESP32-S3-CAM ×1 + ESP32-S3 ×1 + 24V PSU | 1 set | Vision stream + BLE motion |

---

## Dual ESP32-S3 Vision Guidance & BLE Stepper Control

```mermaid
flowchart LR
    CAM["ESP32-S3-CAM<br/>Wi-Fi Stream"] -->|HTTP MJPEG| PC["PC Host<br/>camera_stream.py<br/>OpenCV HSV Offset"]
    PC -->|"BLE (ESP32_Stepper_BLE)<br/>SPEEDL&lt;l&gt;,R&lt;r&gt; / S"| MCU["ESP32-S3<br/>esp32s3_stepper_ble.ino"]
    MCU -->|STEP/DIR/EN| DRV["Dual HDB545E Drivers<br/>+ NEMA-23 Steppers"]
```

- **Stepper Pinout (`esp32s3_stepper_ble.ino`)**: Right motor `STEP=4 / DIR=5 / EN=6`; Left motor `STEP=12 / DIR=19 / EN=14` (active-low enable); BLE name `ESP32_Stepper_BLE`.
- **Setup**:
  1. Set your 2.4GHz `ssid` & `password` in [`软件/xunji/CameraWebServer/CameraWebServer.ino`](./软件/xunji/CameraWebServer/CameraWebServer.ino) and flash to ESP32-S3-CAM.
  2. Flash [`软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino`](./软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino) to the chassis ESP32-S3.
  3. Install host dependencies and launch vision guidance:
     ```bash
     cd 软件/xunji
     pip install -r requirements.txt
     python camera_stream.py
     ```

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad_parametric/agv_cam_and_2020_bracket.scad`](./cad_parametric/agv_cam_and_2020_bracket.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`bom/BOM.csv`](./bom/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`软件/xunji/agv_kinematics.py`](./软件/xunji/agv_kinematics.py) · [`tests/test_agv_kinematics.py`](./tests/test_agv_kinematics.py) | Run `pytest -v tests/test_agv_kinematics.py` |

---

## MOOC2.AI Open-Source Robotics Ecosystem

| Category | Repository | Description |
|---|---|---|
| CAD & Simulation | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | Parametric 3D CAD, `.scadz` disassembly, MuJoCo/Rapier physics, voxel FEM & offline AI studio |
| Mobile Platforms | **[VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV)** | **This repo**: Vertical Linear Stage AGV (full CAD, drawings & vision BLE guidance) |
| Mobile Platforms | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | Dual-arm wheeled humanoid robot roadmap |
| Arms & Actuators | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 6-DOF articulated robotic arm |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 planetary-cycloidal reducer |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 double-cycloidal actuator |
| Arms & Actuators | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | MOOC2-ROBOT desktop embodied robotic arm |
| End-Effectors | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10-servo 5-finger dexterous hand |
| End-Effectors | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | Rotary wrist gripper end-effector |
| Perception & Teleop | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | Bionic animatronic head |
| Perception & Teleop | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4-channel AS5600 teleoperation leader arm |
| Perception & Teleop | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | Visual hand pose perception system |
| Perception & Teleop | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | Remote robotic arm teleoperation architecture |

---

## Acknowledgments & Community

Thanks to **Xiaofeng Li (李小峰)** and **Xujie Tian (田许杰)** for mechanical design, CAD drawings, and control development, **Prof. Dong Zhang (张冬)** for guidance, and all team contributors.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
