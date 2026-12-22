#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from basics_interfaces.srv import AddTwoFloat


class Calculator(Node):
    def __init__(self, name):
        super().__init__(name)
        self.service = self.create_service(AddTwoFloat, "add_floats", self.add_callback)
        self.get_logger().info(f"Node -{name}- has been initilized!!")

    def add_callback(
        self, request: AddTwoFloat.Request, response: AddTwoFloat.Response
    ):
        response.sum = request.number_1 + request.number_2
        self.get_logger().info(
            f"Server: {request.number_1} + {request.number_2} = {response.sum}"
        )
        return response


def main(args=None):
    rclpy.init(args=args)
    node = Calculator("calculator")

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
