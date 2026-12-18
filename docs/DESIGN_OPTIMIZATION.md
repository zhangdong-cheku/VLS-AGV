# 设计优化与代码升级报告 / Design & Code Optimization Guide

> 适用项目：**垂直滑台自主机器人小车（VLS-AGV） (`VLS-AGV`)** · 开源协议：`MIT` · 参数化 CAD 兼容 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)**

---

## 一、参数化 CAD 设计优化（AISCAD / OpenSCAD 原生兼容）

- **新增参数化模型**：[`../cad_parametric/agv_cam_and_2020_bracket.scad`](../cad_parametric/agv_cam_and_2020_bracket.scad)
- **解决的工程痛点**：欧标 2020 铝型材可调俯角（35°）ESP32-S3-CAM 视觉巡线安装支架
- **English Summary**: Adjustable 35-degree pitch ESP32-S3-CAM mount for 2020 aluminum extrusion rails

> [!TIP]
> 直接在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 中打开 `.scad` 文件，即可实时拖动右侧参数滑块调节公差与尺寸、执行多零件 `.scadz` 拆解与体素 FEM 校核，并一键导出 `.STL` / `.STEP` / `.3MF` 用于 3D 打印。

---

## 二、机械结构、3D 打印 DFM 与电控设计优化（中文）

1. **质心与防倾覆优化**：将 24V 电池组与 2 台 HDB545E 驱动器布置在底盘最底层中心位置，使整车重心高度低于 `260 mm`，在 GX80 滑台升至 `700 mm` 满行程并外伸机械臂时仍保持静态稳定裕度。
2. **垂直滑台上下限位保护**：强烈建议在 GX80 滑台上下两端加装常闭微动限位开关（NC），串联接入步进使能回路，防止丝杆撞顶。
3. **相机支架标准化**：打印 [`agv_cam_and_2020_bracket.scad`](../cad_parametric/agv_cam_and_2020_bracket.scad) 固定至底盘前部 2020 型材，保持固定 35° 下倾视角与防反光遮光罩，显著提升地面红标 HSV 识别鲁棒性。
4. **硬件急停开关**：在车体后部易触及处串接 `22 mm` 红色蘑菇头总急停按钮，一键切断 24V 动力母线（保留逻辑供电便于排查故障）。

### 推荐 3D 打印与加工工艺参数
- `相机支架与理线件 PETG（4 层壁，50% 填充）| 主体结构按 视图/*.pdf 与 Bom表.xls 委托加工不锈钢矩形管与铝型材`

---

## 三、Mechanical, DFM & Electrical Optimizations (English)

1. **Low Center of Gravity**: Mount the 24V battery and dual HDB545E drivers on the lowest chassis tier to keep CG below `260 mm` even at full `700 mm` vertical lift with extended arms.
2. **Vertical End-Stop Interlocks**: Install normally-closed (NC) limit switches at top and bottom of the GX80 stage wired into the stepper enable loop.
3. **Rigid Camera Mount**: Print [`agv_cam_and_2020_bracket.scad`](../cad_parametric/agv_cam_and_2020_bracket.scad) for a repeatable 35° downward view of floor markers.
4. **Hardware E-STOP**: Wire a 22 mm mushroom E-STOP on the rear panel cutting 24V motor power while preserving 5V logic telemetry.

---

## 四、代码架构与安全优化摘要 / Code Optimization Summary

### 中文
- 在 [`esp32s3_stepper_ble.ino`](../软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino) 蓝牙断连回调中新增 **安全急停保护**：一旦 BLE 上位机掉线，立即清除持续运行标志并拉低脉冲引脚，彻底杜绝 1.1 m 高大底盘失控飞车风险。
- 重构 [`camera_stream.py`](../软件/xunji/camera_stream.py) 去除硬编码 IP，新增 `--camera-url` 命令行参数与 `VLS_AGV_CAMERA_URL` 环境变量支持。
- 新增差速底盘、GX80 垂直滚珠丝杆与视觉偏移 PID 运动学模块 [`软件/xunji/agv_kinematics.py`](../软件/xunji/agv_kinematics.py) 及 2 项单元测试 [`tests/test_agv_kinematics.py`](../tests/test_agv_kinematics.py)。

### English
- Added **BLE-disconnect emergency stop failsafe** in [`esp32s3_stepper_ble.ino`](../软件/xunji/esp32s3_stepper_ble/esp32s3_stepper_ble.ino) so the 1.1 m chassis halts immediately if BLE drops during continuous motion.
- Removed hardcoded camera IP from [`camera_stream.py`](../软件/xunji/camera_stream.py) in favor of `--camera-url` CLI flag and `VLS_AGV_CAMERA_URL` env var.
- Added differential-drive, GX80 vertical stage, and line-following PID module [`软件/xunji/agv_kinematics.py`](../软件/xunji/agv_kinematics.py) with 2 `pytest` unit tests.

### 本地自动化测试命令 / Verification Command
```bash
pytest -v tests/test_agv_kinematics.py
```
