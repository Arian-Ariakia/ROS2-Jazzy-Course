#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from basics_interfaces.msg import SensorReading


class Sensor(Node):
    def __init__(self, name):
        super().__init__(name)

        self.publisher_ = self.create_publisher(SensorReading, "temperature", 10)
        self.get_logger().info(f"Node -{name}- has been initilized!!")

        self.period_ = 0.7
        self.timer_ = self.create_timer(self.period_, self.publish_temp)

    def publish_temp(self):
        msg = SensorReading()
        msg.reading = 27.05
        msg.sensor_id = "Sensor_01"
        msg.valid = True
        self.publisher_.publish(msg)
        self.get_logger().info(f"Temperature: {msg.reading:.2f} C")


def main(args=None):
    rclpy.init(args=args)
    node = Sensor("sensor")

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
