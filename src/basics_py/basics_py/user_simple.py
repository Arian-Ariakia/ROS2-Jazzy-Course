#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


def main(args=None):
    rclpy.init(args=args)

    name = "user_simple"
    node = Node(name)
    client = node.create_client(AddTwoInts, "add_ints")
    node.get_logger().info(f"Node -{name}- has been initilized!!")

    try:
        while not client.wait_for_service(1.0):
            node.get_logger().warn("waiting for the server ...")

        request = AddTwoInts.Request()
        request.a = 7
        request.b = 3

        future = client.call_async(request)
        rclpy.spin_until_future_complete(node, future)

        response = future.result()
        node.get_logger().info(f"Client: {request.a} + {request.b} = {response.sum}")
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
