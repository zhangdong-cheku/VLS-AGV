# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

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
