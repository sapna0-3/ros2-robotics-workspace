import rclpy 
from rclpy.node import Node
from std_msgs.msgs import String

class PublishNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        self.publisher=self.create_publisher(String,'hello_topic',10)
        self.timer=self.create_timer(3.0,self.timer_callback)

    def timer_callback(self):
        msg=String()
        msg.data='hello from ros2'
        self.publisher_.publish(msg)
        self.get_logger().info(msg.data)

def main(args=None):
    rclpy.init(args=args)
    node=PublishNode()
    rcply.spin(node)
    node.destroy_node()
    rcply.shutdown()


if __name__='__main__':
    main()


# write node
# colcon build --packages-select delivery_bot
# source install/setup.bash
# ros2 run delivery_bot 

# ros2 info list
#ros2 topic echo /hello_topic