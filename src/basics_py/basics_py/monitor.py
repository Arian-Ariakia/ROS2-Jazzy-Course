#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from basics_interfaces.msg import SensorReading


class Monitor(Node):
    def __init__(self, name):
        super().__init__(name)

        self.subscriber_ = self.create_subscription(
            SensorReading, "temperature", self.recieve_temp, 10
        )
        self.get_logger().info(f"Node -{name}- has been initilized!!")

    def recieve_temp(self, msg):
        self.get_logger().info(f"Recieved by {msg.sensor_id}: {msg.reading:.2f}")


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
