# Vertical Linear Stage AGV (VLS-AGV) — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**Vertical Linear Stage AGV (VLS-AGV) (`VLS-AGV`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>软件/xunji/agv_kinematics.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: `680 × 412 × 1121 mm` 5-tier frame: dual Ø80 mm (`250 mm` circ.) encoder wheels + dual 3" locking casters + 6 shock springs + 14" hollow slewing turntable + GX80 700 mm ball-screw lift + 2020 aluminum expansion deck.
- **Parametric CAD Add-on**: [`cad_parametric/agv_cam_and_2020_bracket.scad`](../cad_parametric/agv_cam_and_2020_bracket.scad) (Adjustable 35-degree pitch ESP32-S3-CAM mount for 2020 aluminum extrusion rails)
- **Fabrication Profile**: `相机支架与理线件 PETG（4 层壁，50% 填充）| 主体结构按 视图/*.pdf 与 Bom表.xls 委托加工不锈钢矩形管与铝型材`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: 24V main bus → 2× `HDB545E` drivers + 2× `2305HS50D8-30` NEMA-23 steppers (R: `4/5/6`, L: `12/19/14`) + GX80 lift stepper + 260 kg turntable servo + dual ESP32-S3 (camera + BLE motion).
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: Vision stream: `ESP32-S3-CAM` HTTP MJPEG (`:81/stream`) → PC `camera_stream.py` HSV offset solver → BLE `ESP32_Stepper_BLE` (`SPEEDL<l>,R<r>`, `F`, `S`, `STOP`).
- **Reference Python SDK**: [`软件/xunji/agv_kinematics.py`](../软件/xunji/agv_kinematics.py)
- **Automated Test Suite**: [`tests/test_agv_kinematics.py`](../tests/test_agv_kinematics.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
