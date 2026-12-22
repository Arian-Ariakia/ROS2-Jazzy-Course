#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class Monitor(Node):
    def __init__(self, name):
        super().__init__(name)

        self.subscriber_ = self.create_subscription(
            Float32, "temperature", self.recieve_temp, 10
        )
        self.get_logger().info(f"Node -{name}- has been initilized!!")

    def recieve_temp(self, msg):
        self.get_logger().info(f"Recieved: {msg.data:.2f}")


def main(args=None):
    rclpy.init(args=args)
    node = Monitor("monitor")

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
