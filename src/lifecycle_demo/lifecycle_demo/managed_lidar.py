import rclpy
from rclpy.lifecycle import LifecycleNode
from rclpy.lifecycle import TransitionCallbackReturn
from rclpy.lifecycle import State

from std_msgs.msg import Float32

class Managedlidar(LifecycleNode):
    def __init__(self):
        super().__init__('managed_lidar')
        
        # these resources will be creates during configuration.
        self.publisher=None
        self.timer=None
        self.distance=2.5

        self.get_logger().info('Managed LiDAR created. Currently unconfigured.')

    def on_configure(self, state: State):
        self.get_logger().info('CONFIGURE: preparing LiDAR...')

        try:
            self.publisher=self.create_lifecycle_publisher(Float32,'/managed_lidar/distance',10) # Inactive
            self.timer=self.create_timer(3.0,self.publish_distance)  # Paused

            # prepare the timer, but dont let it run yet.
            self.timer.cancel() #becz we want to prepare the LiDAR without starting its operation yet

            self.get_logger().info('LiDAR configured succssfully.')
            return TransitionCallbackReturn.SUCCESS
        
        except Exception as error:
            self.get_logger().error(f'Configuration failed: {error}')

            return TransitionCallbackReturn.FAILURE

    def on_activate(self, state:State):
        self.get_logger().info('ACTIVATE: staritng LiDAR...')

        # Activate the lifecycle publisher.
        result=super().on_activate(state)

        if result == TransitionCallbackReturn.SUCCESS:
            self.timer.reset()

        return result

    def on_deactivate(self,state:State):
        self.get_logger().info('CLEANUP: releasinng LiDAR resources...')

        result=super().on_cleanup(state)

        if self.publisher is not None:
            self.destroy_lifecycle_publihser(self.publisher)
            self.publisher = None

        return result

    def on_shutdown(self, state:State):
        self.get_logger().info('SHUTDOWN: closing LiDAR...')

        if self.timer is not None:
            self.time.cancel()

        return super().on_shutdown(state)

    def publish_distance(self):
        msg=Float32()
        msg.data = self.distance

        self.publisher.publish(msg)

        self.get_logger().info(f'Publiusheing distance :{msg.data}m')

def main(args=None):
    rclpy.init(args=args)

    node=Managedlidar()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass 
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__=='__main__':
    main()