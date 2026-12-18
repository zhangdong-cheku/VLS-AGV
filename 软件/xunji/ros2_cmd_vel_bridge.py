"""ROS 2 Twist / Lift / Turntable -> VLS-AGV BLE/Serial Command Bridge.

Runs either as a ROS 2 `rclpy` node (when ROS 2 Humble/Jazzy is sourced) or standalone
protocol translator (`--dry-run`) for unit testing and serial/BLE teleoperation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, List, Optional

from agv_kinematics import cmd_vel_to_wheel_speeds, format_lift_command, format_turn_command


@dataclass
class AgvBridgeTranslator:
    sender: Optional[Callable[[str], None]] = None

    def __post_init__(self) -> None:
        self.tx_log: List[str] = []

    def _emit(self, cmd: str) -> str:
        line = cmd if cmd.endswith("\n") else cmd + "\n"
        self.tx_log.append(line)
        if self.sender is not None:
            self.sender(line)
        return line

    def on_cmd_vel(self, linear_x_m_s: float, angular_z_rad_s: float) -> str:
        ws = cmd_vel_to_wheel_speeds(linear_x_m_s, angular_z_rad_s)
        return self._emit(ws.to_ble_command())

    def on_lift_mm(self, height_mm: float) -> str:
        return self._emit(format_lift_command(height_mm))

    def on_turntable_deg(self, deg: float) -> str:
        return self._emit(format_turn_command(deg))

    def on_estop(self) -> str:
        return self._emit("ESTOP")
