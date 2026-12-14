import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge  #converts ROS images to OpenCV images
import cv2 # OpenCV image processing
from std_msgs.msg import Bool

class CameraProcessor(Node):
    def __init__(self):
        super().__init__('camera_processor')

        self.bridge=CvBridge()
        self.subscription=self.create_subscription(Image,'/camera/image',self.camera_callback,10)
        self.get_logger.info('Camera processor started!!!')
        self.frame_logged=False
        self.publisher_=self.create_publisher(Bool,'/camera/obstacle_detected',10)
        

    def camera_callback(self, msg):
         
        #convert ROS Image into OpenCV image
        frame=self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')

        #convert image to grayscale
        gray=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        #reduce image noise
        blurred=cv2.GaussianBlur(gray,(5,5),0)

        #seperate dark objects from brighter background
        _, mask=cv2.threshold( blurred, 80,255,cv2.THRESH_BINARY_INV)
        
        #find object contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        obstacle_detected =False

        for contour in contours:

            area = cv2.contourArea(contour)

            #ignore tiny regions
            if area < 1200:
                continue

            # get bounding box around candidate object
            x, y, w, h=cv2.boundingRect(contour)

            # Draw bounding box
            cv2.rectangle(frame,(x,y),(x+w, y+h),(0,255,0), 2)

            #label the object 
            cv2.putText(frame, "OBSTACLE DETECTED",(x, max(y - 10,20)), cv2.FONT_HERSHEY_SIMPLEX,0.6,(0, 0,255),2)

            obstacle_detected=True

        msg_out=Bool()
        msg_out.data=obstacle_detected

        self.publisher_.publish(msg_out)
        
        # display deetection status
        if not obstacle_detected:
            cv2.putText(frame,"PATH CLEAR",(20, 40),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,0),2)

        # show processes camera image
        cv2.imshow("ackermann object detection", frame) # displays processed frame
        cv2.waitKey(1) # allows opencv to update the window

        #display image dimensions
        height, width, channels=frame.shape

        if not self.frame_logged:
            self.get_logger().info(f'Camera frame: {width}x{height}')
            self.frame_logged = True
        #display live camera feed
        cv2.imshow('ackermann robobt camera', frame)
        cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)
    node =CameraProcessor()

    try:
        rclpy.spin(node)
    
    except KeyboardInterrupt:
        pass
    
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()