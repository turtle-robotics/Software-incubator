"""Code Along 3: drive the simulated arm with the keyboard.

Q/A W/S E/D R/F T/G move joints 1 to 5 by 0.1 rad per key press.
"""

import select
import sys
import termios
import tty

import rclpy
from builtin_interfaces.msg import Duration
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

JOINTS = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll"]
KEYS = {"q": (0, 1), "a": (0, -1), "w": (1, 1), "s": (1, -1), "e": (2, 1),
        "d": (2, -1), "r": (3, 1), "f": (3, -1), "t": (4, 1), "g": (4, -1)}
STEP = 0.1   # radians per key press


class KeyTeleop(Node):
    def __init__(self):
        super().__init__("key_teleop")
        self.pub = self.create_publisher(JointTrajectory, "/arm_controller/joint_trajectory", 10)
        self.pos = [0.0] * 5
        self.create_timer(0.05, self.poll)   # check the keyboard 20 times a second

    def poll(self):
        if select.select([sys.stdin], [], [], 0)[0]:   # was a key pressed?
            key = sys.stdin.read(1)
            if key in KEYS:
                joint, direction = KEYS[key]
                self.pos[joint] += direction * STEP
                point = JointTrajectoryPoint(positions=self.pos,
                                             time_from_start=Duration(nanosec=200_000_000))
                self.pub.publish(JointTrajectory(joint_names=JOINTS, points=[point]))


def main():
    old = termios.tcgetattr(sys.stdin)
    tty.setcbreak(sys.stdin)            # read keys without pressing Enter
    rclpy.init()
    try:
        rclpy.spin(KeyTeleop())
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old)   # give the terminal back
