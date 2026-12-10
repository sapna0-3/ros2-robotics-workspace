import rclpy
import math
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Bool

class LidarObstacleDetector(Node):
    def __init__(self):
        super().__init__('lidar_obstacle_detector')

        self.subscription=self.create_subscription(LaserScan,'/lidar',self.scan_callback,10)
        self.publisher_=self.create_publisher(Bool,'/obstacle_detected',10)
        self.threshold = 2.0
    def scan_callback(self,msg):
        valid_ranges=[
            distance for distance in msg.ranges
            if math.isfinite(distance)
            and msg.range_min <=distance <= msg.range_max
        ]
        if valid_ranges:
            nearest=min(valid_ranges)

            detected = nearest < self.threshold
            msg_out=Bool()
            msg_out.data = detected

            self.publisher_.publish(msg_out)
            self.get_logger().info(f'Nearest obstacle: {nearest:.2f} meters')
        else: self.get_logger().info('no obstacle detected')

def main(args=None):
    rclpy.init(args=args)
    node=LidarObstacleDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()