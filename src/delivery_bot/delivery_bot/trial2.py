import rclpy
from rcply.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):
    def __init__(self):
        super().__init__(self)
        self.subscription=self.create_subscription(String,'hello_topic',self.listner_callback,10)

    def listner_callback(self,msg):