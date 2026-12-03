import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from rcl_interfaces.msg import SetParametersResult

class velocityPublisher(Node):
    def __init__(self):
        super().__init__('velocity_publisher')

        self.add_on_set_parameters_callback(self.parameter_callback)

        self.publisher=self.create_publisher(Twist,'/cmd_vel',10)
        self.declare_parameter('robot_speed',1.0)
        self.robot_speed=self.get_parameter('robot_speed').value
        self.timer=self.create_timer(2.0, self.publish_velocity)

    def publish_velocity(self):
        self.robot_speed=self.get_parameter('robot_speed').value
        msg=Twist()
        msg.linear.x=self.robot_speed
        self.publisher.publish(msg)
        self.get_logger().info(f'publishig velocity:{self.robot_speed}')
    
    def parameter_callback(self, params):
        for param in params:
            if param.name == 'robot_speed':
                if param.value < 0.0 or param.value > 5.0:
                   self.get_logger().info('invalid robot speed')
                   return SetParametersResult(successful=False)

        return SetParametersResult(successful=True)

def main(args=None):
    rclpy.init(args=args)
    node=velocityPublisher()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__=='__main__':
    main()