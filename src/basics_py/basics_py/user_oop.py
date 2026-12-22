#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from basics_interfaces.srv import AddTwoFloat
from functools import partial


class User(Node):
    def __init__(self, name):
        super().__init__(name)
        self.client = self.create_client(AddTwoFloat, "add_floats")
        self.get_logger().info(f"Node -{name}- has been initilized!!")

    def call_add_ints(self, a, b):
        while not self.client.wait_for_service(1.0):
            self.get_logger().warn("waiting for the server ...")

        request = AddTwoFloat.Request()
        request.number_1 = a
        request.number_2 = b

        future = self.client.call_async(request)
        future.add_done_callback(partial(self.add_callback, request=request))

    def add_callback(self, future, request):
        response = future.result()
        self.get_logger().info(
            f"Client: {request.number_1} + {request.number_2} = {response.sum}"
        )


def main(args=None):
    rclpy.init(args=args)
    node = User("user_oop")

    node.call_add_ints(3.1, 7.5)
    node.call_add_ints(13.8, 7.6)
    node.call_add_ints(6.2, 8.1)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
