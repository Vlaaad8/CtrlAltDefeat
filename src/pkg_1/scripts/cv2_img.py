#!/usr/bin/env python3
import rospy
import cv2
import numpy as np
from sensor_msgs.msg import Image
from sensor.msg import Led

ROS_NODE_NAME="image_processing_node"

def img_process(img):
    #rospy.loginfo("image width: %s height %s" % (img.width, img.height))
    frame = np.ndarray(shape=(img.height, img.width, 3), dtype=np.uint8, buffer=img.data)
    cv2_img = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    cv2.imshow("Frame", cv2_img)
    cv2.waitKey(1)

def cleanup():
    rospy.loginfo("Shutting down..")
    cv2.destroyWindow("Frame")

def work(led):
    rospy.loginfo(led)

if __name__=="__main__":
    rospy.init_node(ROS_NODE_NAME, log_level=rospy.INFO)
    rospy.on_shutdown(cleanup)
    rospy.Subscriber("/usb_cam/image_raw", Image, img_process)
    rospy.Subscriber("/my_subscriber/my_topic",Led,work)
    try:
        rospy.spin()
    except KeyboardInterrupt:
        pass
