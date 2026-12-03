import math
import rclpy
from turtlesim.msg import Pose
from rclpy.node import Node
from geometry_msgs.msg import Twist

class SquareWalker(Node):
    def __init__(self):
        super().__init__('square_walker')
        self.sub=self.create_subscription(Pose,'/turtle1/pose',self.on_pose,10)
        self.x=0.0
        self.y=0.0
        self.theta=0.0
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.tick)
        self.ticks = 0
        self.FORWARD_TICKS = 20
        self.TURN_TICKS = 10
        self.get_logger().info('Square walker started')
        self.start_x=None
        self.start_y=None

    def tick(self):
        msg=Twist()

        if self.start_x is None:
            self.start_x=self.x
            self.start_y=self.y
            return

        distance=math.hypot(self.x - self.start_x,self.y - self.start_y)

        if distance<2.0:
            msg.linear.x=1.0

        self.pub.publish(msg) 

    def on_pose(self,msg):
        self.x=msg.x
        self.y=msg.y 
        self.theta=msg.theta
        self.get_logger().info(f'x={self.x:.2f}',throttle_duration_sec=1.0)


def main():
    rclpy.init()
    node = SquareWalker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
