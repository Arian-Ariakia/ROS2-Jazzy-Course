#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
from functools import partial


class User(Node):
    def __init__(self, name):
        super().__init__(name)
        self.client = self.create_client(AddTwoInts, "add_ints")
        self.get_logger().info(f"Node -{name}- has been initilized!!")

    def call_add_ints(self, a, b):
        while not self.client.wait_for_service(1.0):
            self.get_logger().warn("waiting for the server ...")

        request = AddTwoInts.Request()
        request.a = a
        request.b = b

        future = self.client.call_async(request)
        future.add_done_callback(partial(self.add_callback, request=request))

    def add_callback(self, future, request):
        response = future.result()
        self.get_logger().info(f"Client: {request.a} + {request.b} = {response.sum}")


def main(args=None):
    rclpy.init(args=args)
    node = User("user_oop")

    node.call_add_ints(3, 7)
    node.call_add_ints(13, 7)
    node.call_add_ints(6, 8)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
