
import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Bool


class ObstacleDetector(Node):

    def __init__(self):
        super().__init__('obstacle_detector')

        self.scan_subscriber = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        self.obstacle_publisher = self.create_publisher(
            Bool,
            '/obstacle_detected',
            10
        )

        self.get_logger().info('Obstacle detector started')

    def scan_callback(self, msg):

        # Look 15 degrees to the left and right of the front
        half_angle = math.radians(15)

        start_index = int(
            (-half_angle - msg.angle_min) / msg.angle_increment
        )

        end_index = int(
            (half_angle - msg.angle_min) / msg.angle_increment
        ) + 1

        front_ranges = msg.ranges[start_index:end_index]

        # Ignore invalid measurements
        valid_ranges = [
            distance for distance in front_ranges
            if math.isfinite(distance)
            and msg.range_min < distance < msg.range_max
        ]

        obstacle = False

        if valid_ranges:
            closest_distance = min(valid_ranges)

            self.get_logger().info(
                f'Closest front obstacle: {closest_distance:.2f} m'
            )

            if closest_distance < 0.5:
                obstacle = True

        message = Bool()
        message.data = obstacle

        self.obstacle_publisher.publish(message)


def main(args=None):
    rclpy.init(args=args)

    node = ObstacleDetector()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
