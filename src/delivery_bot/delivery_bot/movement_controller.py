import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
from geometry_msgs.msg import Twist #for velocity cmds

class MovementController(Node):

    def __init__(self):
        super().__init__('movement_controller')
        self.subscription=self.create_subscription(Bool,'/obstacle_detected',self.obstacle_callback,10)
        self.cmd_publisher = self.create_publisher(Twist,'/cmd_vel',10)
        
    def obstacle_callback(self, msg): #(movementcontroller, bool)
        cmd=Twist()

        if msg.data:
            self.get_logger().warn('stop the robot')

            cmd.linear.x=0.0
            cmd.angular.z=0.0
        else:
            self.get_logger().info('move on...')

            cmd.linear.x=0.2
            cmd.angular.z=0.0

        self.cmd_publisher.publish(cmd) #publishes movement command

def main(args=None):
    rclpy.init(args=args)  # initialize ros2

    node=MovementController()   # create your node

    try:
        rclpy.spin(node)  #keeps node running and processing incoming messages
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()