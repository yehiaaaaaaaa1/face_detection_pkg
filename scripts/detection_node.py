#!/usr/bin/env python3
import os
import cv2
import rclpy
from cv_bridge import CvBridge
from face_detection_pkg.msg import BBox, BBoxArray
from rclpy.node import Node
from sensor_msgs.msg import Image


class DetectionNode(Node):
    def __init__(self):
        super().__init__('detection_node')
        self.subscription = self.create_subscription(
            Image,
            '/image_raw',
            self.image_callback,
            10
        )
        self.image_pub = self.create_publisher(Image, '/image_with_detection', 10)
        self.bbox_pub = self.create_publisher(BBoxArray, '/raw_detection', 10)
        self.bridge = CvBridge()

        cascade_path = (
            os.path.join(cv2.data.haarcascades, 'haarcascade_frontalface_default.xml')
            if hasattr(cv2, 'data')
            else '/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml'
        )
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        if self.face_cascade.empty():
            self.get_logger().error(f'Failed to load cascade classifier from {cascade_path}')

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        bbox_array = BBoxArray()
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (int(x), int(y)), (int(x + w), int(y + h)), (0, 255, 0), 2)
            bbox = BBox()
            bbox.x = float(x)
            bbox.y = float(y)
            bbox.w = float(w)
            bbox.h = float(h)
            bbox_array.boxes.append(bbox)

        self.bbox_pub.publish(bbox_array)

        annotated_msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        annotated_msg.header = msg.header
        self.image_pub.publish(annotated_msg)


def main(args=None):
    rclpy.init(args=args)
    node = DetectionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
