"""VLS-AGV Differential-Drive, GX80 Vertical Linear Stage & Turntable Kinematics (v1.3.0)."""

from __future__ import annotations

import math
from dataclasses import dataclass

WHEEL_DIAMETER_MM = 80.0
WHEEL_CIRCUMFERENCE_MM = 250.0  # Encoder metering rubber wheel spec from Bom表.xls
TRACK_WIDTH_MM = 360.0          # Left-right drive wheel center track width (mm)
VERTICAL_STROKE_MM = 700.0      # GX80 1605 ball-screw effective travel (mm)
BALL_SCREW_PITCH_MM = 5.0       # 1605 ball screw lead (5.0 mm/rev)
MAX_WHEEL_SPEED_MM_S = 625.0    # 100% stepper rate (~2.5 rev/s * 250 mm)


@dataclass(frozen=True)
class WheelSpeeds:
    left_pct: int
    right_pct: int

    def to_ble_command(self) -> str:
        if self.left_pct == 0 and self.right_pct == 0:
            return "S"
        return f"SPEEDL{self.left_pct},R{self.right_pct}"


def line_offset_to_wheel_speeds(
    offset_px: float,
    base_speed_pct: int = 80,
    kp: float = 0.25,
    deadband_px: float = 12.0,
) -> WheelSpeeds:
    """Convert horizontal red-marker pixel offset (+right / -left) to differential BLE speeds."""
    if abs(offset_px) <= deadband_px:
        return WheelSpeeds(base_speed_pct, base_speed_pct)
    delta = kp * offset_px
    left = max(0, min(100, int(round(base_speed_pct + delta))))
    right = max(0, min(100, int(round(base_speed_pct - delta))))
    return WheelSpeeds(left, right)


def cmd_vel_to_wheel_speeds(linear_x_m_s: float, angular_z_rad_s: float) -> WheelSpeeds:
    """Convert ROS 2 geometry_msgs/Twist (vx in m/s, wz in rad/s) into VLS-AGV BLE WheelSpeeds."""
    vx_mm = float(linear_x_m_s) * 1000.0
    half_b = TRACK_WIDTH_MM / 2.0
    v_left = vx_mm - float(angular_z_rad_s) * half_b
    v_right = vx_mm + float(angular_z_rad_s) * half_b
    if abs(v_left) < 1.0 and abs(v_right) < 1.0:
        return WheelSpeeds(0, 0)
    l_pct = max(0, min(100, int(round(max(0.0, v_left) / MAX_WHEEL_SPEED_MM_S * 100.0))))
    r_pct = max(0, min(100, int(round(max(0.0, v_right) / MAX_WHEEL_SPEED_MM_S * 100.0))))
    return WheelSpeeds(l_pct, r_pct)


def distance_mm_to_stepper_steps(distance_mm: float, steps_per_rev: int = 1600) -> int:
    """Convert desired chassis travel (mm) to NEMA-23 stepper pulses (8x microstep default)."""
    return int(round((distance_mm / WHEEL_CIRCUMFERENCE_MM) * steps_per_rev))


def lift_height_to_steps(height_mm: float, steps_per_rev: int = 1600) -> int:
    """Convert GX80 vertical stage target height [0, 700 mm] to stepper pulses."""
    clamped = max(0.0, min(VERTICAL_STROKE_MM, float(height_mm)))
    return int(round((clamped / BALL_SCREW_PITCH_MM) * steps_per_rev))


def format_lift_command(height_mm: float) -> str:
    clamped = max(0.0, min(VERTICAL_STROKE_MM, float(height_mm)))
    return f"LIFT {clamped:.1f}\n"


def format_turn_command(angle_deg: float) -> str:
    clamped = max(0.0, min(360.0, float(angle_deg)))
    return f"TURN {clamped:.1f}\n"
