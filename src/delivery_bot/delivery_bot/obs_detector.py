import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool

class ObstacleDetector(Node):
    def __init__(self):
        super().__init__('Obstacle_detector_node')

        self.subscription=self.create_subscription(Float32,'/distance',self.distance_callback,10)

    def distance_callback(self,msg):
        distance=msg.data

        obstacle_msg=Bool()
        obstacle_msg.data = distance < 20.0

        self.publisher.publish(obstacle_msg)

        if obstacle_msg.data:
            self.get_logger().warn(f'obstacle detected! distance: {distcance:.2f} cm')

        else:
            self.get_logger().info(f'path is clear. distance: {distacne:.2f} cm')
            
def main(args=None):
    rclpy.init(args=args)

    node=ObstacleDetector()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rcply.shutdown()

if __name__ == '__main__':
    main()