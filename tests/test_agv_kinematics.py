import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "软件" / "xunji"))
from agv_kinematics import (
    WheelSpeeds,
    distance_mm_to_stepper_steps,
    format_lift_command,
    format_turn_command,
    lift_height_to_steps,
    line_offset_to_wheel_speeds,
)
from ros2_cmd_vel_bridge import AgvBridgeTranslator


def test_line_following_proportional_control():
    straight = line_offset_to_wheel_speeds(5.0, base_speed_pct=80)
    assert straight == WheelSpeeds(80, 80)
    assert straight.to_ble_command() == "SPEEDL80,R80"
    turn_right = line_offset_to_wheel_speeds(80.0, base_speed_pct=70, kp=0.25)
    assert turn_right.left_pct > turn_right.right_pct
    assert WheelSpeeds(0, 0).to_ble_command() == "S"


def test_stepper_pulse_conversions_and_ros2_bridge():
    assert distance_mm_to_stepper_steps(250.0, steps_per_rev=1600) == 1600
    assert lift_height_to_steps(700.0, steps_per_rev=1600) == 224000
    assert lift_height_to_steps(999.0, steps_per_rev=1600) == 224000
    assert format_lift_command(350) == "LIFT 350.0\n"
    assert format_turn_command(400) == "TURN 360.0\n"

    bridge = AgvBridgeTranslator()
    assert bridge.on_cmd_vel(0.3, 0.0) == "SPEEDL48,R48\n"
    assert bridge.on_cmd_vel(0.0, 0.0) == "S\n"
    assert bridge.on_lift_mm(500.0) == "LIFT 500.0\n"
    assert bridge.on_turntable_deg(90.0) == "TURN 90.0\n"
    assert bridge.on_estop() == "ESTOP\n"
