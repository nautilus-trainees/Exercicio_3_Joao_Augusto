#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
 
class NumberPublisher(Node):
    def __init__(self):
        super().__init__("number_publisher")
        self.publisher_ = self.create_publisher(Int64, "numbers", 10)
        self.timer_ = self.create_timer(1.0, self.publish_number)
        self.get_logger().info("O Number Publisher foi inicializado")

    def publish_number(self):
        number = Int64()
        number.data = 2
        self.publisher_.publish(number)
 
def main(args=None):
	rclpy.init(args=args)
	node = NumberPublisher()
	rclpy.spin(node)
	rclpy.shutdown()
 
 
if __name__ == "__main__":
	main()