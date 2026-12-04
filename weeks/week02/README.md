# Week 2: ROS 2 Fundamentals

**Goal:** the SO-ARM101 running in Gazebo, driven by a keyboard teleop node you wrote.

Everything this week happens inside the browser desktop from Week 1 (`docker start si_ros2`, then http://localhost:6080).

The arm simulation comes from [adoodevv/so101_ros2](https://github.com/adoodevv/so101_ros2) (BSD-3). It uses ros2_control with three controllers: `joint_state_broadcaster`, `arm_controller`, and `gripper_controller`.

## Hands-On 1: build and launch the simulated arm

```bash
sudo apt update
sudo apt install -y python3-colcon-common-extensions python3-rosdep
sudo rosdep init; rosdep update          # "already initialized" is fine

mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/adoodevv/so101_ros2.git
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash

ros2 launch so101_gazebo so101.gazebo.launch.py
ros2 control list_controllers            # new terminal: all three active
```

## Hands-On 2: move it from the command line

```bash
ros2 topic echo /joint_states --once     # note the joint names

ros2 topic pub --once /arm_controller/joint_trajectory trajectory_msgs/msg/JointTrajectory \
  "{joint_names: [shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll],
    points: [{positions: [0.5, 0.0, 0.0, 0.0, 0.0], time_from_start: {sec: 2}}]}"

ros2 action send_goal --feedback /gripper_controller/follow_joint_trajectory \
  control_msgs/action/FollowJointTrajectory \
  "{trajectory: {joint_names: [gripper], points: [{positions: [0.5], time_from_start: {sec: 1}}]}}"
```

## Hands-On 3 and 4: your first package

Create it yourself (don't copy the solution until you're stuck):

```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python si_week2 \
  --dependencies rclpy sensor_msgs trajectory_msgs builtin_interfaces
```

Then add the code-along nodes to `si_week2/si_week2/`, register them in `setup.py`, and build:

```bash
cd ~/ros2_ws
colcon build --packages-select si_week2 --symlink-install
source install/setup.bash
ros2 run si_week2 joint_watcher
ros2 run si_week2 wave
ros2 run si_week2 key_teleop             # Q/A W/S E/D R/F T/G
ros2 launch si_week2 week2.launch.py     # or: ros2 launch <path to week2.launch.py>
rqt_graph
```

The finished package is in [`solution/si_week2`](solution/si_week2).

## Deliverable

1. SO-101 in Gazebo, all three controllers active
2. One arm move with `ros2 topic pub` and one gripper move with `ros2 action send_goal`
3. `si_week2` builds and `joint_watcher` prints live joint angles
4. `key_teleop` drives all five joints, and you can explain your `rqt_graph` screenshot

## Common mistakes

| Problem | Fix |
|---|---|
| `Package 'si_week2' not found` | `source install/setup.bash` in every new terminal, after every build |
| Arm limp, commands do nothing | `ros2 control list_controllers`; restart the launch and press Play |
| `topic pub` runs but nothing moves | Misspelled joint name, wrong number of positions, or `time_from_start` is 0 |
| `No executable found` | Add the node to `setup.py`, then rebuild and re-source |
