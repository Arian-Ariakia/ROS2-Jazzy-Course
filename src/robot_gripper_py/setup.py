import os
from glob import glob
from setuptools import find_packages, setup

package_name = "robot_gripper_py"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.launch.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="arian",
    maintainer_email="a.arian26150@gmail.com",
    description="TODO: Package description",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "planner = robot_gripper_py.planner:main",
            "controller = robot_gripper_py.controller:main",
            "monitor = robot_gripper_py.monitor:main",
        ],
    },
)
