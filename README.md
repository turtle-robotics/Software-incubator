# TURTLE Robotics Software Incubator

The Software Incubator (SI) takes complete beginners from zero to teaching a real
robotic arm, the SO-ARM101, to do a task on its own in 9 weeks.

The semester has one arc: **script it, show it, let it learn.**

| Week | Topic | Robot milestone |
|---|---|---|
| [1](weeks/week01) | Environment setup and robotics foundations | Docker + ROS 2 + Gazebo running, arms calibrated, first teleop |
| [2](weeks/week02) | ROS 2 fundamentals | Teleop the SO-ARM101 in Gazebo with your own node |
| [3](weeks/week03) | Transformations in Python | Forward kinematics checked against the real arm |
| [4](weeks/week04) | Control and hardware interfaces | Scripted pick and place in sim, then on the real arm |
| [5](weeks/week05) | Robot data and intro to ML | Record demonstration datasets |
| [6](weeks/week06) | Imitation learning | Train an ACT policy |
| [7](weeks/week07) | Evaluation and deployment | Run the learned policy on the arm |
| [8](weeks/week08) | Reinforcement learning | Train a reach task in MuJoCo |
| [9](weeks/week09) | Sim-to-real and showcase | Deploy and present |

Each week folder has a README with the hands-on steps, deliverable, and common
mistakes, plus a `solution/` folder.

## Setup

Your laptop runs two separate environments. Only one of them talks to the arm.

| Environment | What runs there | How |
|---|---|---|
| Docker container | ROS 2 Jazzy, Gazebo Harmonic | Browser desktop at http://localhost:6080 |
| Conda env `lerobot` | LeRobot (arm calibration, teleop, recording, training), later MuJoCo | Native on Windows, Mac, or Linux |

The arm stays native because USB passthrough into Docker was unreliable.
Simulation needs no USB, so it lives in Docker.

Full setup steps are in [Week 1](weeks/week01/README.md). The short version:

```bash
# ROS 2 + Gazebo (browser desktop)
docker run -d --name si_ros2 -p 6080:80 --shm-size=2g \
  --security-opt seccomp=unconfined \
  -v si_ros2_ws:/home/ubuntu/ros2_ws \
  ghcr.io/tiryoh/ros2-desktop-vnc:jazzy

# LeRobot (native)
conda create -y -n lerobot python=3.12
conda activate lerobot
conda install -y ffmpeg -c conda-forge
pip install "lerobot[feetech]"
```

## Repository layout

```
weeks/                  # one folder per week: README + solution code
ros2_ws/src/            # TURTLE Gazebo packages (turtle_gazebo, turtle_control)
docs/                   # student handbook
Dockerfile, compose*.yaml, *.cmd, *.ps1   # TURTLE ROS 2 image (see below)
```

## TURTLE Gazebo packages (in progress)

`ros2_ws/src` holds TURTLE's own simulation: a `turtle_bot` differential-drive
robot and an SO-101 model controlled with one `std_msgs/Float64` topic per joint
(`/so101/shoulder_pan`, ..., `/so101/gripper`). It builds with the repo's own
Docker image:

```bash
docker compose build
docker compose up -d
docker compose exec ros bash
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
ros2 launch turtle_gazebo simulation.launch.py              # turtle_bot
ros2 launch turtle_gazebo arm_teleop.launch.py              # SO-101 arm lab
```

The SO-101 world has known issues being fixed (arm not spawning, base not
anchored, missing ROS bridge in `simulation_with_arm.launch.py`, missing `xterm`,
helper scripts outside the package). Until then, the weekly material uses
[adoodevv/so101_ros2](https://github.com/adoodevv/so101_ros2) for the arm sim.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Package '...' not found` | `source install/setup.bash` in every new terminal, after every build |
| `lerobot-...: command not found` | `conda activate lerobot` |
| Gazebo black or very slow | Recreate the container with `--shm-size=2g`; inside, try `export LIBGL_ALWAYS_SOFTWARE=1` |
| Arm port errors | Rerun `lerobot-find-port`; close any other program using the port |

## Contributing

Open an issue or a pull request. CI builds the Docker image, the TURTLE packages,
and every week's solution package on each push.

## License

[MIT](LICENSE). The SO-101 meshes come from
[TheRobotStudio/SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) (Apache-2.0).
