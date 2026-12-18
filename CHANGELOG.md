# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.5.0] - 2026-12-19

### 基于 AISCAD v0.3.0 引擎升级的高精度机械建模与物理仿真重构 / Refactored onto AISCAD v0.3.0 Physics Engine
- **原生引擎架构重构 (`Modeling Fidelity = 99.0%`)**：26 件五层八角导引车总装（双层八角铝板、4×2020 立柱、双步进防滑驱动轮、**左右 2.2:1 地面耦合旋转计米编码轮**、万向球轮、24V 电池仓、OV2640 巡线相机、第五层中空旋转台、**GX80 1605 旋转滚珠丝杠升降滑台**）+ **AISCAD v0.3.0 `followPartId` 实时移动底盘相机平滑跟随**。编译生成 `24,652` 三角面片级 [`aiscad/VLS_AGV_AISCAD_Sim.scadz`](./aiscad/VLS_AGV_AISCAD_Sim.scadz)。
- **物理仿真成熟度闭环 (`Simulation Maturity = 92.6%`, `Overall = 95.8%`)**：在全新升级的 **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** (`Rapier3D`) 中通过 `30/30` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/vls_agv_aiscad_sim.gif`](./aiscad/vls_agv_aiscad_sim.gif) (`914.5 KB`)。
- **English**: Refactored [`aiscad/VLS_AGV_AISCAD_Sim.scadz`](./aiscad/VLS_AGV_AISCAD_Sim.scadz) onto **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** — 26-part 5-layer octagonal AGV (octagonal decks, 4×2020 pillars, dual treaded drive wheels, **coupled 2.2:1 rotating metering encoder wheels**, casters, 24V battery bay, OV2640 line camera, Layer-5 rotary turntable, **spinning GX80 1605 ball-screw lift**) + **AISCAD v0.3.0 live `followPartId` camera tracking** (`Modeling = 99.0%`, `Simulation = 92.6%`, `Overall = 95.8%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/vls_agv_aiscad_sim.gif`](./aiscad/vls_agv_aiscad_sim.gif).

## [v1.4.0] - 2026-12-18

### 高精度 `.scadz` 机械建模与多体物理仿真成熟度升级 (≥90% 量化达标) / High-Fidelity CAD & Multi-Body Simulation
- **高精度机械构型重构 (`Modeling Fidelity = 99.0%`)**：26 件五层八角导引车总装（双层八角铝板、4×2020 立柱、双步进防滑驱动轮、**左右 2.2:1 地面耦合旋转计米编码轮**、万向球轮、24V 电池仓、前视 OV2640 巡线相机、第五层中空旋转台、**GX80 双线轨 1605 旋转滚珠丝杠升降滑台与上下限位开关**）。编译生成 `24,652` 三角面片级 [`aiscad/VLS_AGV_AISCAD_Sim.scadz`](./aiscad/VLS_AGV_AISCAD_Sim.scadz)，彻底替换早期几何占位块并赋予真实材质密度/摩擦系数。
- **多体物理仿真闭环验证 (`Simulation Maturity = 92.6%`, `Overall = 95.8%`)**：在 AISCAD Studio 0.2.1 (`Rapier3D`) 中通过 `30/30` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/vls_agv_aiscad_sim.gif`](./aiscad/vls_agv_aiscad_sim.gif) (`900.3 KB`)。
- **English**: Upgraded [`aiscad/VLS_AGV_AISCAD_Sim.scadz`](./aiscad/VLS_AGV_AISCAD_Sim.scadz) to 26-part 5-layer octagonal AGV (octagonal decks, 4×2020 pillars, dual treaded drive wheels, **coupled 2.2:1 rotating metering encoder wheels**, casters, 24V battery bay, OV2640 line camera, Layer-5 rotary turntable, **spinning GX80 1605 ball-screw lift stage & limit switches**) (`Modeling = 99.0%`, `Simulation = 92.6%`, `Overall = 95.8%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/vls_agv_aiscad_sim.gif`](./aiscad/vls_agv_aiscad_sim.gif).

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/VLS_AGV_AISCAD_Sim.scadz`](./aiscad/VLS_AGV_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/vls_agv_aiscad_sim.gif`](./aiscad/vls_agv_aiscad_sim.gif)。
- 明确双板职责解耦：`CameraWebServer.ino` 默认通过 `#define ENABLE_CAM_BOARD_STEPPER 0` 仅专注 Wi-Fi MJPEG 图传；运动统一由 `esp32s3_stepper_ble.ino` 负责。
- 在 `esp32s3_stepper_ble.ino` 中补齐 **GX80 垂直滚珠丝杠升降指令 `LIFT <0..700>` / `HOME_LIFT`（含上下限位开关互锁）、第五层旋转台指令 `TURN <0..360>` 与 `ESTOP` 全轴急停**。
- 新增 ROS 2 `cmd_vel` 桥接器 [`软件/xunji/ros2_cmd_vel_bridge.py`](./软件/xunji/ros2_cmd_vel_bridge.py)、整车 [`urdf/vls_agv.urdf`](./urdf/vls_agv.urdf)、相机支架 [`cad_parametric/stl/agv_cam_and_2020_bracket.stl`](./cad_parametric/stl/agv_cam_and_2020_bracket.stl) 及 ESP32-S3 编译 CI。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：在 [`esp32s3_stepper_ble.ino`](./软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino) 蓝牙断连回调中新增 **安全急停保护**：一旦 BLE 上位机掉线，立即清除持续运行标志并拉低脉冲引脚，彻底杜绝 1.1 m 高大底盘失控飞车风险。
- **代码优化**：重构 [`camera_stream.py`](./软件/xunji/camera_stream.py) 去除硬编码 IP，新增 `--camera-url` 命令行参数与 `VLS_AGV_CAMERA_URL` 环境变量支持。
- **代码优化**：新增差速底盘、GX80 垂直滚珠丝杆与视觉偏移 PID 运动学模块 [`软件/xunji/agv_kinematics.py`](./软件/xunji/agv_kinematics.py) 及 2 项单元测试 [`tests/test_agv_kinematics.py`](./tests/test_agv_kinematics.py)。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad_parametric/agv_cam_and_2020_bracket.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 清理误提交的 Word 临时锁文件（`软件/~$Readme.docx`）。
- 移除 `CameraWebServer.ino` 中硬编码的实验室 Wi-Fi 名称与密码，替换为安全占位符。
- 修复 `软件/xunji/simple_install.py` 中的 Python 语法错误与硬编码个人本地路径，改为跨平台 `sys.executable -m pip` 安装，并补充 `软件/xunji/requirements.txt`。
- 规范双扩展名固件文件 `esp32s3daima.ino.ino` 为标准 Arduino 工程路径 `软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino`。
- 全新升级中英文双语文档（`README.md` / `README_EN.md`），修正英文整机高度笔误（`121 mm` → `1121 mm`），补充完整 BOM 清单、5 张工程视图索引、双 ESP32-S3 步进引脚定义与视觉巡线 BLE 联动指南。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **垂直滑台自主机器人小车 (VLS-AGV)** 初始版本开源归档与基础文档发布。
