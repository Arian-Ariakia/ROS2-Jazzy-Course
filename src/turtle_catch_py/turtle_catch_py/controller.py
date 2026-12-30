#!/usr/bin/env python3
import math
from functools import partial
from typing import List, Optional

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from turtlesim.msg import Pose

from turtle_catch_interfaces.msg import Turtle, TurtleList
from turtle_catch_interfaces.srv import CatchTurtle


class TurtleControllerNode(Node):
    def __init__(self):
        super().__init__("controller")

        self.declare_parameter("closest_first", True)
        self.catch_closest_first = self.get_parameter("closest_first").value

        self.turtle_pose: Optional[Pose] = None
        self.alive_turtles: List[Turtle] = []
        self.target_turtle: Optional[Turtle] = None

        # Create ROS interfaces
        self.velocity_publisher = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.pose_subscription = self.create_subscription(
            Pose, "/turtle1/pose", self.pose_callback, 10
        )
        self.alive_turtles_subscription = self.create_subscription(
            TurtleList, "alive_turtles", self.alive_turtles_callback, 10
        )
        self.catch_turtle_client = self.create_client(CatchTurtle, "catch_turtle")
        self.control_timer = self.create_timer(0.01, self.control_loop)

    def pose_callback(self, pose: Pose):
        first_pose_received = self.turtle_pose is None
        self.turtle_pose = pose

        # Select after initialization
        if first_pose_received:
            self.select_target_turtle()

    def alive_turtles_callback(self, message: TurtleList):
        self.alive_turtles = list(message.turtles)
        self.select_target_turtle()

    def select_target_turtle(self):
        if not self.alive_turtles:
            self.target_turtle = None
            return

        if not self.catch_closest_first:
            # Select first turtle in list
            self.target_turtle = self.alive_turtles[0]
            return

        if self.turtle_pose is None:
            self.target_turtle = None
            return

        # Find nearest turtle
        closest_turtle = None
        closest_distance = float("inf")

        for candidate_turtle in self.alive_turtles:
            distance_x = candidate_turtle.x - self.turtle_pose.x
            distance_y = candidate_turtle.y - self.turtle_pose.y
            distance = math.hypot(distance_x, distance_y)

            if distance < closest_distance:
                closest_turtle = candidate_turtle
                closest_distance = distance

        self.target_turtle = closest_turtle

    def control_loop(self):
        if self.turtle_pose is None:
            return

        if self.target_turtle is None:
            self.publish_stop_command()
            return

        distance_x = self.target_turtle.x - self.turtle_pose.x
        distance_y = self.target_turtle.y - self.turtle_pose.y
        target_distance = math.hypot(distance_x, distance_y)

        # Approximate arrival
        if target_distance <= 0.5:
            self.publish_stop_command()
            turtle_name = self.target_turtle.name
            self.target_turtle = None
            self.call_catch_turtle_service(turtle_name)
            return

        # Calculate target heading
        target_heading = math.atan2(distance_y, distance_x)
        heading_error = target_heading - self.turtle_pose.theta

        # Wrap heading error
        if heading_error > math.pi:
            heading_error -= 2.0 * math.pi
        elif heading_error < -math.pi:
            heading_error += 2.0 * math.pi

        # P Controller
        velocity_command = Twist()
        velocity_command.linear.x = 2.0 * target_distance
        velocity_command.angular.z = 6.0 * heading_error
        self.velocity_publisher.publish(velocity_command)

    def publish_stop_command(self):
        self.velocity_publisher.publish(Twist())

    def call_catch_turtle_service(self, turtle_name: str):
        while not self.catch_turtle_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn("Waiting for catch turtle service...")

        request = CatchTurtle.Request()
        request.turtle_name = turtle_name

        future = self.catch_turtle_client.call_async(request)
        future.add_done_callback(
            partial(
                self.catch_response_callback,
                turtle_name=turtle_name,
            )
        )

    def catch_response_callback(self, future, turtle_name: str):
        try:
            response: CatchTurtle.Response = future.result()
        except Exception as error:
            self.get_logger().error(f"Catch request for {turtle_name} failed: {error}")
            return

        if not response.accepted:
            self.get_logger().error(f"Catch request rejected for {turtle_name}")


def main(args=None):
    rclpy.init(args=args)
    node = TurtleControllerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
