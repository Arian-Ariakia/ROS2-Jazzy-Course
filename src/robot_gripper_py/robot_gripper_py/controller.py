#!/usr/bin/env python3
import time
import rclpy
from rclpy.node import Node
from robot_gripper_interfaces.msg import GripperState
from robot_gripper_interfaces.srv import SetGripper


class Controller(Node):
    def __init__(self, name):
        super().__init__(name)
        self.declare_parameter("object_width", 40.0)
        self.declare_parameter("motion_time", 1.0)
        self.declare_parameter("ts", 0.1)
        self.object_width = self.get_parameter("object_width").value
        self.motion_time = self.get_parameter("motion_time").value
        self.ts = self.get_parameter("ts").value
        self.get_logger().info(f"Node -{name}- has been initilized!!")

        self.dw = 0
        self.width = 85.0
        self.force = 0.0

        self.publisher = self.create_publisher(GripperState, "/gripper/state", 10)
        self.service = self.create_service(
            SetGripper, "/gripper/command", self.command_callback
        )

    def command_callback(
        self, request: SetGripper.Request, response: SetGripper.Response
    ):
        self.dw = request.width - self.width
        self.move_gripper(self.width)
        if request.command == "grasp" and self.width > self.object_width:
            response.success = False
            return response
        else:
            response.success = True
            return response

    def move_gripper(self, start_width):
        progress = 0.0
        while progress <= 1.0:
            desired_width = start_width + progress * self.dw
            self.width = max(self.object_width, desired_width)
            self.force = 0.5 * max(self.object_width - desired_width, 0.0)

            message = GripperState()
            message.width = self.width
            message.force = self.force
            self.publisher.publish(message)

            progress += self.ts / self.motion_time
            time.sleep(self.ts)


def main(args=None):
    rclpy.init(args=args)
    node = Controller("controller")

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
