"""VLS-AGV Differential-Drive, Vertical Linear Stage & Line-Following Kinematics."""

from __future__ import annotations

import math
from dataclasses import dataclass

WHEEL_DIAMETER_MM = 80.0
WHEEL_CIRCUMFERENCE_MM = 250.0  # Encoder rubber wheel spec from Bom表.xls
TRACK_WIDTH_MM = 360.0
VERTICAL_STROKE_MM = 700.0      # GX80 ball-screw effective travel
BALL_SCREW_PITCH_MM = 5.0       # Standard 1605 ball screw (5 mm/rev)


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


def distance_mm_to_stepper_steps(distance_mm: float, steps_per_rev: int = 1600) -> int:
    """Convert desired chassis travel (mm) to NEMA-23 stepper pulses (8x microstep default)."""
    return int(round((distance_mm / WHEEL_CIRCUMFERENCE_MM) * steps_per_rev))


def lift_height_to_steps(height_mm: float, steps_per_rev: int = 1600) -> int:
    """Convert GX80 vertical stage target height [0, 700 mm] to stepper pulses."""
    clamped = max(0.0, min(VERTICAL_STROKE_MM, float(height_mm)))
    return int(round((clamped / BALL_SCREW_PITCH_MM) * steps_per_rev))
