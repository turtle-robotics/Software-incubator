"""Code Along 2: swing shoulder_pan back and forth once a second."""

import math

import rclpy
from builtin_interfaces.msg import Duration
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

JOINTS = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll"]


class Wave(Node):
    def __init__(self):
        super().__init__("wave")
        self.pub = self.create_publisher(JointTrajectory, "/arm_controller/joint_trajectory", 10)
        self.t = 0
        self.create_timer(1.0, self.tick)   # call tick() once a second

    def tick(self):
        self.t += 1
        point = JointTrajectoryPoint()
        point.positions = [0.6 * math.sin(self.t), 0.0, 0.0, 0.0, 0.0]   # radians
        point.time_from_start = Duration(sec=1)
        msg = JointTrajectory(joint_names=JOINTS, points=[point])
        self.pub.publish(msg)


def main():
    rclpy.init()
    rclpy.spin(Wave())
