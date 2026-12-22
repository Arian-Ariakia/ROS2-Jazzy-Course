#!/usr/bin/env python3
import rclpy
from rclpy.node import Node


class MyNode(Node):
    def __init__(self, name):
        super().__init__(name)

        self.get_logger().info(f"Node -{name}- has been initilized!!")

        self.counter_ = 0
        self.timer_ = self.create_timer(1.0, self.timer_callback_)

    def timer_callback_(self):
        self.counter_ += 1
        self.get_logger().info(f"Second {self.counter_}")


def main(args=None):
    rclpy.init(args=args)
    node = MyNode("starter_node")

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
