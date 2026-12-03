import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult

class ParameterDemo(Node):
    def __init__(self):
        super().__init__('parameter_demo')

        self.add_on_set_parameters_callback(self.parameter_callback) # registers a function that checks proposed changes, invokes when someone attempts to chnages a parameter

        self.declare_parameter('robot_speed',0.2)  #name=robotspeed, defaultvalue=0.2

        self.speed=self.get_parameter('robot_speed').value  #retrives current value

        self.get_logger().info(f'robot speed:{self.speed}')

    def parameter_callback(self, params):

        for param in params:

            if param.name =='robot_speed':
                
                self.speed=param.value
                self.get_logger().info(f'Updated robot speed:{self.speed}')

        return SetParametersResult(successful=True)

def main(args=None):
    rclpy.init(args=args)

    node =ParameterDemo()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__=='__main__':
    main()