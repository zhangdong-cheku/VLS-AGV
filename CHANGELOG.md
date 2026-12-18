# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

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
