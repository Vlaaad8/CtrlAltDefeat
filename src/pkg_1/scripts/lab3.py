#!/usr/bin/env python3
import rospy
from sensor.msg import Led, RGB

ROS_NODE_NAME = "my_subscriber"

def callback(msg):
    rospy.loginfo("msg: " + str(msg))

def cleanup():
    rospy.loginfo("Shutting down...")

if __name__ == '__main__':
    rospy.init_node(ROS_NODE_NAME, log_level=rospy.INFO)
    rospy.on_shutdown(cleanup)
    rospy.Subscriber(ROS_NODE_NAME + "/my_topic", Led, callback)
    rospy.spin()
