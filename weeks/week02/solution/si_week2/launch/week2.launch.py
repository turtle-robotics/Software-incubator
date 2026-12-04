from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package="si_week2", executable="joint_watcher"),
        Node(package="si_week2", executable="wave"),
    ])
