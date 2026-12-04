from setuptools import find_packages, setup

package_name = "si_week2"

setup(
    name=package_name,
    version="1.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        ("share/" + package_name + "/launch", ["launch/week2.launch.py"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="TURTLE Robotics",
    maintainer_email="turtle@tamu.edu",
    description="TURTLE Software Incubator Week 2 nodes",
    license="MIT",
    entry_points={
        "console_scripts": [
            "joint_watcher = si_week2.joint_watcher:main",
            "wave = si_week2.wave:main",
            "key_teleop = si_week2.key_teleop:main",
        ],
    },
)
