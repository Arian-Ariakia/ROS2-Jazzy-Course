import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    pkg = "robot_gripper_py"
    package_path = get_package_share_directory(pkg)
    params = os.path.join(package_path, "config", "params_1.yaml")

    controller = Node(package=pkg, executable="controller", parameters=[params])
    monitor = Node(package=pkg, executable="monitor", parameters=[params])
    planner = Node(package=pkg, executable="planner")

    return LaunchDescription([controller, monitor, planner])
