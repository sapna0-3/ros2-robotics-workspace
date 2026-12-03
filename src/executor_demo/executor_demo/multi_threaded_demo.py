import rclpy
from rclpy.node import Node
from rclpy.executors import SingleThreadedExecutor, MultiThreadedExecutor #(provides multiple worker threads)
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup #(prevents callbacks in same group from executing simultaneously)
import time

class MultiThreadDemo(Node):

    def __init__(self):
        super().__init__('multi_thread_demo')

        self.movement_group=MutuallyExclusiveCallbackGroup()
        self.lidar_group=MutuallyExclusiveCallbackGroup()
        self.status_group=MutuallyExclusiveCallbackGroup()

        self.get_logger().info("multi-threaded demo started!")

        self.movement_timer=self.create_timer(1.0,self.movement_callback,callback_group=self.movement_group)
        self.lidar_timer=self.create_timer(0.5,self.lidar_callback,callback_group=self.lidar_group)
        self.status_timer=self.create_timer(2.0,self.status_callback,callback_group=self.status_group)

    def movement_callback(self):
        self.get_logger().info("Movement started")
        time.sleep(5)
        self.get_logger().info("Movement finnished")

    def lidar_callback(self):
        self.get_logger().info("liDAR scanning...")

    def status_callback(self):
        self.get_logger().info("Robot status checked")

def main(args=None):
    rclpy.init(args=args) 

    node =MultiThreadDemo()

    executor=MultiThreadedExecutor(num_threads=3)  #this gives the executor three worker threads
    executor.add_node(node)

    executor.spin() 

    node.destroy_node()
    rclpy.shutdown()

if __name__=='__main__':
    main()   


    
