"""Code Along 1: print every joint angle from /joint_states."""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


class Watcher(Node):
    def __init__(self):
        super().__init__("joint_watcher")
        self.create_subscription(JointState, "/joint_states", self.on_msg, 10)

    def on_msg(self, msg):          # runs every time a message arrives
        pairs = [f"{n}={p:+.2f}" for n, p in zip(msg.name, msg.position)]
        self.get_logger().info("  ".join(pairs))


def main():
    rclpy.init()
    rclpy.spin(Watcher())
