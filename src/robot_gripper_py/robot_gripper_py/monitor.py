#!/usr/bin/env python3
import tkinter as tk
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from robot_gripper_interfaces.msg import GripperState


class Monitor(Node):
    def __init__(self, name):
        super().__init__(name)
        self.declare_parameter("object_width", 40.0)
        self.object_width = self.get_parameter("object_width").value

        self.planner_sub = self.create_subscription(
            String, "/planner/events", self.event_callback, 10
        )
        self.controller_sub = self.create_subscription(
            GripperState, "/gripper/state", self.state_callback, 10
        )
        self.get_logger().info(f"Node -{name}- has been initilized!!")

        self.width = 85.0
        self.force = 0.0

        self.root = tk.Tk()
        self.root.title("Gripper Monitor")
        self.canvas = tk.Canvas(self.root, width=640, height=350, bg="white")
        self.canvas.pack(padx=10, pady=10)
        self.root.after(50, self.update_window)

    def event_callback(self, message: String):
        self.get_logger().info(f"[PLANNER]: {message.data}")

    def state_callback(self, message: GripperState):
        self.width = message.width
        self.force = message.force
        self.get_logger().info(
            f"[GRIPPER]: Width={self.width:.1f} mm | Force={self.force:.1f} N"
        )

    def update_window(self):
        rclpy.spin_once(self, timeout_sec=0.0)
        self.canvas.delete("all")

        center = 320
        scale = 3.0
        gap = self.width * scale
        left = center - gap / 2.0
        right = center + gap / 2.0

        self.canvas.create_text(
            320, 25, text="2 Finger Gripper", font=("Arial", 16, "bold")
        )
        self.canvas.create_line(70, 300, 570, 300, fill="gray", width=4)

        cube_gap = self.object_width * scale
        color = "orange" if self.force > 0.1 else "cornflower blue"
        self.canvas.create_rectangle(
            center - cube_gap / 2.0,
            205,
            center + cube_gap / 2.0,
            295,
            fill=color,
            outline="black",
            width=2,
        )
        self.canvas.create_text(center, 250, text="CUBE", font=("Arial", 12, "bold"))

        self.canvas.create_rectangle(
            left - 22, 90, left, 275, fill="slate gray", outline="black"
        )
        self.canvas.create_rectangle(
            right, 90, right + 22, 275, fill="slate gray", outline="black"
        )
        self.canvas.create_text(
            320,
            330,
            text=f"Width: {self.width:.1f} mm     Force: {self.force:.1f} N",
            font=("Arial", 13, "bold"),
        )
        self.root.after(50, self.update_window)


def main(args=None):
    rclpy.init(args=args)
    node = Monitor("monitor")

    try:
        # rclpy.spin(node)
        node.root.mainloop()
    except KeyboardInterrupt:
        pass
    finally:
        node.root.destroy()
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
