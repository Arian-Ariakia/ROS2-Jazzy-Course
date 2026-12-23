import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    ld = LaunchDescription()

    param_config = os.path.join(
        get_package_share_directory("basics_bringup"), "config", "temp_params.yaml"
    )

    monitor_node = Node(
        package="basics_py",
        executable="monitor",
        name="my_screen",
        remappings=[("temperature", "temp")],
        namespace="robot_2",
    )
    sensor_node = Node(
        package="basics_py",
        executable="sensor",
        remappings=[("temperature", "temp")],
        parameters=[param_config],
    )

    ld.add_action(monitor_node)
    ld.add_action(sensor_node)

    return ld
