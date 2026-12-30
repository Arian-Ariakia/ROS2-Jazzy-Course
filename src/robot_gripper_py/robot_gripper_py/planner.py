#!/usr/bin/env python3
from functools import partial
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from robot_gripper_interfaces.srv import SetGripper


class Planner(Node):
    def __init__(self, name):
        super().__init__(name)

        self.client = self.create_client(SetGripper, "/gripper/command")
        self.event_publisher = self.create_publisher(String, "/planner/events", 10)
        self.get_logger().info(f"Node -{name}- has been initilized!!")

        self.steps = [
            ("grasp", 25.0, 4.0),
            ("free", 85.0, 2.0),
            ("grasp", 50.0, 4.0),
            ("free", 85.0, 2.0),
        ]
        self.current_step = 0
        self.timer = self.create_timer(2.0, self.execute_steps)

    def pub_event(self, text):
        message = String()
        message.data = text
        self.event_publisher.publish(message)

    def execute_steps(self):
        if self.client.service_is_ready():
            self.timer.cancel()
            self.send_request()

    def send_request(self):
        command, width, wait_time = self.steps[self.current_step]
        self.pub_event(f"Request: {command} with w = {width} mm")

        request = SetGripper.Request()
        request.command = command
        request.width = float(width)
        future = self.client.call_async(request)
        future.add_done_callback(partial(self.step_done, wait_time=wait_time))

    def step_done(self, future, wait_time):
        response = future.result()
        self.pub_event(f"Response: success = {response}")

        self.current_step += 1
        if self.current_step == len(self.steps):
            self.pub_event("Mission completed")
        else:
            self.timer = self.create_timer(wait_time, self.execute_steps)


def main(args=None):
    rclpy.init(args=args)
    node = Planner("planner")

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
