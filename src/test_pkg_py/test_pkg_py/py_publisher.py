#! /usr/bin/env python3
"""A simple ROS 2 publisher example node in Python."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class PyPublisher(Node):
    """ROS 2 node that publishes String messages on a topic."""

    def __init__(self):
        super().__init__('py_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        """Publish a String message on the configured topic at each timer event."""
        msg = String()
        msg.data = 'Hello, World!'
        self.publisher_.publish(msg)


def main(args=None):
    """Initialize ROS 2, start the publisher node, and spin until shutdown."""
    rclpy.init(args=args)
    py_publisher = PyPublisher()
    rclpy.spin(py_publisher)
    py_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
