#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from basics_interfaces.msg import SensorReading


class Sensor(Node):
    def __init__(self, name):
        super().__init__(name)
        self.declare_parameter("ts", 1.0)
        self.declare_parameter("id", "Sensor_01")

        self.publisher_ = self.create_publisher(SensorReading, "temperature", 10)
        self.get_logger().info(f"Node -{name}- has been initilized!!")

        self.sensor_id = self.get_parameter("id").value
        self.period_ = self.get_parameter("ts").value
        self.timer_ = self.create_timer(self.period_, self.publish_temp)

        self.add_post_set_parameters_callback(self.param_updater)

    def publish_temp(self):
        msg = SensorReading()
        msg.reading = 27.05
        msg.sensor_id = self.sensor_id
        msg.valid = True
        self.publisher_.publish(msg)
        self.get_logger().info(f"Temperature: {msg.reading:.2f} C")

    def param_updater(self, params: list[Parameter]):
        for param in params:
            if param.name == "id":
                self.sensor_id = param.value
            # if param.name == "ts":
            # self.period_ = param.value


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
