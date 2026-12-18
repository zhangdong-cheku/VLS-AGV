# Vertical Linear Stage AGV (VLS-AGV) — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../bom/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 约 ¥2,200 ~ ¥2,600（完整可移动升降重载底盘）
- **Machine-Readable BOM**: [`../bom/BOM.csv`](../bom/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 驱动轮 | 编码器包胶计米轮 | Ø80mm 周长250mm 孔8mm | 2 | ¥30 | 主动驱动轮 |
| 电机 | 57步进电机 + HDB545E 电驱 | 汉德保 2305HS50D8-30 | 2套 | ¥300 | 差速驱动 |
| 从动减震 | 3寸刹车万向轮 x2 + 减震双簧 x6 | 橡胶轮 + 吊机加粗簧 | 1套 | ¥50 | 支撑减震 |
| 转盘 | 14寸空心转盘 + 260kg 775舵机 | 外径 350mm | 1套 | ¥300 | 水平回转 |
| 滑台 | GX80 滚珠丝杆直线模组 | 有效行程 700mm + 57电机 | 1套 | ¥370 | 垂直升降 |
| 机架 | 不锈钢矩形管 + 欧标2020铝型材 | 含角码与全套螺栓 | 1套 | ¥550 | 详见 Bom表.xls |
| 电控 | ESP32-S3-CAM + ESP32-S3 + 24V电池/电源 | 含降压 5V BEC | 1套 | ¥260 | 视觉巡线与 BLE 控车 |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad_parametric/agv_cam_and_2020_bracket.scad`](../cad_parametric/agv_cam_and_2020_bracket.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `相机支架与理线件 PETG（4 层壁，50% 填充）| 主体结构按 视图/*.pdf 与 Bom表.xls 委托加工不锈钢矩形管与铝型材`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: 24V main bus → 2× `HDB545E` drivers + 2× `2305HS50D8-30` NEMA-23 steppers (R: `4/5/6`, L: `12/19/14`) + GX80 lift stepper + 260 kg turntable servo + dual ESP32-S3 (camera + BLE motion).
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_agv_kinematics.py
   ```
3. Reference SDK module: [`../软件/xunji/agv_kinematics.py`](../软件/xunji/agv_kinematics.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 底盘架空上电测试 BLE 连接 `ESP32_Stepper_BLE`，发送 `SPEEDL80,R80` 两轮同向运转；主动关闭 PC 蓝牙后电机在 0.5 s 内立即停转。
- [ ] 运行 `python camera_stream.py --camera-url http://<CAM_IP>:81` 正常显示视频流与红色地标偏移量。
- [ ] 运行 `pytest tests/test_agv_kinematics.py` 全部通过（2/2）。
