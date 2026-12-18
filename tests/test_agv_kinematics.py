import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "软件" / "xunji"))
from agv_kinematics import (
    WheelSpeeds,
    distance_mm_to_stepper_steps,
    lift_height_to_steps,
    line_offset_to_wheel_speeds,
)


def test_line_following_control():
    straight = line_offset_to_wheel_speeds(5.0, base_speed_pct=80)
    assert straight.to_ble_command() == "SPEEDL80,R80"
    turn_right = line_offset_to_wheel_speeds(60.0, base_speed_pct=80, kp=0.25)
    assert turn_right.left_pct > turn_right.right_pct
    assert WheelSpeeds(0, 0).to_ble_command() == "S"


def test_stepper_and_lift_kinematics():
    assert distance_mm_to_stepper_steps(250.0, steps_per_rev=1600) == 1600
    assert lift_height_to_steps(100.0, steps_per_rev=1600) == 32000
    assert lift_height_to_steps(999.0, steps_per_rev=1600) == lift_height_to_steps(700.0, 1600)
