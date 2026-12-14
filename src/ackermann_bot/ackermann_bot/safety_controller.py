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

        self.lidar_obstacle=None
        self.camera_obstacle=None

        self.create_subscription(Bool,'/obstacle_detected',self.lidar_callbask,10)

        self.create_subscription(Bool,'/camera/obstacle_detected',self.camera_callback,10)

        self.get_logger().info('safety controller started!!')

    def lidar_callbask(self,msg):
        self.lidar_obstacle=msg.data
        self.update_safety()

    def camera_callback(self,msg):
        self.camera_obstacle=msg.data
        self.update_safety()
   
    def update_safety(self):

        #wait until both sensors have reported
        if self.lidar_obstacle is None or self.camera_obstacle is None:
            return 

        command=TwistStamped()
        command.header.stamp=self.get_clock().now().to_msg()

        # either sensor detecting an obstacle means STOP
        if self.lidar_obstacle or self.camera_obstacle:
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
