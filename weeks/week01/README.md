# Week 1: Environment Setup and Robotics Foundations

**Goal:** both environments working, arms calibrated, and your first script talking to the SO-ARM101.

You run two separate setups on your laptop:

| Setup | Runs | Talks to the arm? |
|---|---|---|
| Docker container (browser desktop) | ROS 2 Jazzy + Gazebo Harmonic | No |
| Conda env `lerobot` (native) | LeRobot, later MuJoCo | Yes, over USB |

## Before class

Install [Docker Desktop](https://www.docker.com/products/docker-desktop/), Git,
[VS Code](https://code.visualstudio.com), and
[Miniforge](https://github.com/conda-forge/miniforge). Pull the ROS 2 image on good Wi-Fi:

```bash
docker pull ghcr.io/tiryoh/ros2-desktop-vnc:jazzy
```

## Hands-On 1: ROS 2 + Gazebo in your browser

```bash
docker run -d --name si_ros2 -p 6080:80 --shm-size=2g \
  --security-opt seccomp=unconfined \
  -v si_ros2_ws:/home/ubuntu/ros2_ws \
  ghcr.io/tiryoh/ros2-desktop-vnc:jazzy
```

Open http://localhost:6080, then in a desktop terminal:

```bash
sudo apt update && sudo apt install -y ros-jazzy-ros-gz
source /opt/ros/jazzy/setup.bash
gz sim shapes.sdf                      # press Play
ros2 run demo_nodes_cpp talker         # terminal 1
ros2 run demo_nodes_cpp listener       # terminal 2
ros2 topic list                        # terminal 3: look for /chatter
```

Later: `docker start si_ros2` / `docker stop si_ros2`. Never `docker rm si_ros2` unless you want to start over.

## Hands-On 2: LeRobot with conda

```bash
conda create -y -n lerobot python=3.12
conda activate lerobot                 # every new terminal
conda install -y ffmpeg -c conda-forge
pip install "lerobot[feetech]"
lerobot-find-port                      # unplug one arm when asked
```

## Hands-On 3: calibrate both arms

```bash
lerobot-calibrate --robot.type=so101_follower --robot.port=COM3 --robot.id=follower_arm
lerobot-calibrate --teleop.type=so101_leader --teleop.port=COM7 --teleop.id=leader_arm
```

## Hands-On 4: teleoperate and read joints

```bash
lerobot-teleoperate --robot.type=so101_follower --robot.port=COM3 --robot.id=follower_arm \
  --teleop.type=so101_leader --teleop.port=COM7 --teleop.id=leader_arm
```

Stop teleop (Ctrl+C), then run [`solution/read_joints.py`](solution/read_joints.py) with your own port and id.

## Deliverable

1. ROS 2 + Gazebo running: browser desktop, a Gazebo world playing, `ros2 topic echo /chatter` showing messages
2. LeRobot installed: `lerobot-find-port` finds both arms
3. Arms calibrated and teleoperating
4. `read_joints.py` prints all six joints, and you can explain the gripper change

## Common mistakes

| Problem | Fix |
|---|---|
| Gazebo black or desktop frozen | Recreate the container with the exact command above. Inside, try `export LIBGL_ALWAYS_SOFTWARE=1` |
| `lerobot-calibrate: command not found` | `conda activate lerobot` |
| "Could not connect" / "Access is denied" | Wrong port, or another terminal (teleop) is using it |
| Asked to calibrate again, or a joint moves backwards | Use the exact same `--robot.id` / `--teleop.id` every time |
