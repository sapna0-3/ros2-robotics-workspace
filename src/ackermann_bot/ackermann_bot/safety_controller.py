import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
from geometry_msgs.msg import TwistStamped

class SafetyController(Node):
    def __init__(self):
        super().__init__('safety_controller')

        self.publisher_=self.create_publisher(
            TwistStamped,
            '/ackermann_steering_controller/reference',
            10
        )

        self.subscription=self.create_subscription(
            Bool,'/obstacle_detected',self.obstacle_callback,10
        )
   
    def obstacle_callback(self, msg):
        command=TwistStamped()

        if msg.data:
            command.twist.linear.x=0.0
            self.get_logger().warn(' OBSTACLE DETECTED! STOPPINGGG ZOOOO')

        else:
            command.twist.linear.x=0.3
            self.get_logger().info('path clear. Moving forward')

        command.twist.angular.z=0.0
 
        self.publisher_.publish(command)
    
def main(args=None):
    rclpy.init(args=args)

    node=SafetyController()

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
