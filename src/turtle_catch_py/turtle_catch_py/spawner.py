#!/usr/bin/env python3
import math
import random
from functools import partial
from typing import List

import rclpy
from rclpy.node import Node
from turtlesim.srv import Kill, Spawn

from turtle_catch_interfaces.msg import Turtle, TurtleList
from turtle_catch_interfaces.srv import CatchTurtle


class TurtleSpawnerNode(Node):
    def __init__(self):
        super().__init__("spawner")

        self.declare_parameter("turtle_names", "turtle")
        self.declare_parameter("spawn_freq", 1.0)

        self.turtle_names = self.get_parameter("turtle_names").value
        self.spawn_freq = self.get_parameter("spawn_freq").value

        # Reserve default turtle1
        self.turtle_counter = 1
        self.alive_turtles: List[Turtle] = []

        # Create ROS interfaces
        self.alive_turtles_publisher = self.create_publisher(
            TurtleList, "alive_turtles", 10
        )
        self.spawn_client = self.create_client(Spawn, "/spawn")
        self.kill_client = self.create_client(Kill, "/kill")
        self.catch_turtle_service = self.create_service(
            CatchTurtle, "catch_turtle", self.catch_turtle_callback
        )
        self.spawn_timer = self.create_timer(1.0 / self.spawn_freq, self.spawn_turtle)

    def catch_turtle_callback(
        self,
        request: CatchTurtle.Request,
        response: CatchTurtle.Response,
    ):
        turtle_name = request.turtle_name
        turtle_is_alive = any(
            turtle.name == turtle_name for turtle in self.alive_turtles
        )

        if not turtle_is_alive:
            self.get_logger().warn(f"Unknown turtle: {turtle_name}")
            response.accepted = False
            self.publish_alive_turtles()
            return response

        response.accepted = self.call_kill_service(turtle_name)
        return response

    def publish_alive_turtles(self):
        # Publish current turtles
        message = TurtleList()
        message.turtles = list(self.alive_turtles)
        self.alive_turtles_publisher.publish(message)

    def spawn_turtle(self):
        self.turtle_counter += 1
        turtle_name = f"{self.turtle_names}{self.turtle_counter}"

        # Generate spawn coordinates
        spawn_x = random.uniform(0.0, 11.0)
        spawn_y = random.uniform(0.0, 11.0)
        spawn_theta = random.uniform(0.0, 2.0 * math.pi)

        self.call_spawn_service(turtle_name, spawn_x, spawn_y, spawn_theta)

    def call_spawn_service(
        self,
        turtle_name: str,
        spawn_x: float,
        spawn_y: float,
        spawn_theta: float,
    ):
        if not self.spawn_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn("Spawn service is unavailable")
            return

        request = Spawn.Request()
        request.x = spawn_x
        request.y = spawn_y
        request.theta = spawn_theta
        request.name = turtle_name

        future = self.spawn_client.call_async(request)
        future.add_done_callback(partial(self.spawn_response_callback, request=request))

    def spawn_response_callback(self, future, request: Spawn.Request):
        try:
            response: Spawn.Response = future.result()
        except Exception as error:
            self.get_logger().error(f"Spawn request failed: {error}")
            return

        if not response.name:
            self.get_logger().warn(f"Could not spawn {request.name}")
            return

        self.get_logger().info(f"New alive turtle: {response.name}")

        new_turtle = Turtle()
        new_turtle.name = response.name
        new_turtle.x = request.x
        new_turtle.y = request.y
        new_turtle.theta = request.theta

        self.alive_turtles.append(new_turtle)
        self.publish_alive_turtles()

    def call_kill_service(self, turtle_name: str) -> bool:
        if not self.kill_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().error("Kill service is unavailable")
            return False

        request = Kill.Request()
        request.name = turtle_name

        future = self.kill_client.call_async(request)
        future.add_done_callback(
            partial(
                self.kill_response_callback,
                turtle_name=turtle_name,
            )
        )
        return True

    def kill_response_callback(self, future, turtle_name: str):
        try:
            future.result()
        except Exception as error:
            self.get_logger().error(f"Failed to kill {turtle_name}: {error}")
            return

        for turtle in self.alive_turtles:
            if turtle.name == turtle_name:
                self.alive_turtles.remove(turtle)
                self.publish_alive_turtles()
                break


def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawnerNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
