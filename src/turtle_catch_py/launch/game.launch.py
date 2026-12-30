import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    package_name = "turtle_catch_py"
    package_share_directory = get_package_share_directory(package_name)
    param_file = os.path.join(package_share_directory, "config", "params.yaml")

    main_node = Node(
        package="turtlesim",
        executable="turtlesim_node",
    )
    controller = Node(
        package=package_name,
        executable="controller",
        parameters=[param_file],
    )
    spawner = Node(
        package=package_name,
        executable="spawner",
        parameters=[param_file],
    )

    return LaunchDescription([main_node, controller, spawner])
