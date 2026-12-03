import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import serial

class ArduinoDistanceNode(Node):

    def __init__(self):
        super().__init__('arduino_distance_node')

        #connect to Arduino
        self.arduino=serial.Serial('/dev/ttyUSB0',9600,timeout=1)

        #create ros 2 pub
        self.publisher=self.create_publisher(Float32,'/distance',10)

        #read sensor data repeatedly
        self.timer=self.create_timer(1,self.read_sensor)

        self.get_logger().info('arduino dist node started!')
    
    def read_sensor(self):

        line=self.arduino.readline().decode('utf-8',errors='replace').strip()
        print("Raw DATA:", repr(line))

        if line.startswith('Dist: '):

            try:
                distance=float(line.replace('distance:','').replace('cm','').strip())
                msg=Float32()
                msg.data=distance

                self.publisher.publish(msg)
                print("PUBLISHED:",msg.data, flush=True)

                self.get_logger().info(f'Distance: {distance:.2f} cm')

            except ValueErros:
                self.get_logger().warning('Invalid sensor reading')


def main(args=None):
    rclpy.init(args=args)
    node=ArduinoDistanceNode()

    try: 
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.arduino.close()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()