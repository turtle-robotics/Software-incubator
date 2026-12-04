"""Week 1: read live joint positions from the SO-ARM101 follower.

Run in the lerobot conda env on your laptop (not in Docker):
    conda activate lerobot
    python read_joints.py

Use your follower's port (COM3, /dev/tty.usbmodem..., /dev/ttyACM0) and the
same id you used with lerobot-calibrate. Stop teleop first: one port, one program.
"""

import time

from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

config = SO101FollowerConfig(port="COM3", id="follower_arm")
robot = SO101Follower(config)
robot.connect()

obs = robot.get_observation()   # dict: joint name -> position
for joint, value in obs.items():
    print(f"{joint:20s} {value:8.2f}")

# Sending Commands slide: start from the current pose, change one joint.
action = dict(obs)             # copy current pose
action["gripper.pos"] = 30.0   # open gripper
robot.send_action(action)      # target for all joints
time.sleep(1.0)                # wait for the move

robot.disconnect()
