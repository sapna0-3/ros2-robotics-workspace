import rclpy  #allows python to talk to ros2
from rclpy.node import Node #base class
from sensor_msgs.msg import LaserScan  #msg type used to send lidar measures
import math #angles

class LidarSensor(Node):
    def __init__(self):
        super().__init__('lidar_sensor') # node=lidar_sensor

        self.publisher=self.create_publisher(LaserScan,'/scan',10)
        self.timer=self.create_timer(2.0,self.publish_scan)

    def publish_scan(self):
        scan=LaserScan() # message type # scan = object creates empty report

        scan.angle_min=-1.57  #-90
        scan.angle_max=1.57   #+90    scanning angles

        scan.range_min=0.1    #lidar reports dist betwn 0.1 and 10 meters
        scan.range_max=10.0

        scan.ranges=[2.0,2.5,3.0,3.0,4.0]  # measurements

        scan.angle_increment=((scan.angle_max - scan.angle_min)/(len(scan.ranges) - 1))

        self.publisher.publish(scan) 

        self.get_logger().info('Publishing liDAR scan')  # display log, msg in terminal 

def main(args=None):
    rclpy.init(args=args)

    node=LidarSensor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ =='__main__':
    main()