# Face Detection ROS 2 Package

ROS 2 package for real-time face detection using OpenCV Haar Cascades, image topics, and custom bounding box messages.

## Topics
- `/image_raw` (`sensor_msgs/Image`): Input frames from webcam or video file.
- `/image_with_detection` (`sensor_msgs/Image`): Annotated frames with detected bounding boxes.
- `/raw_detection` (`face_detection_pkg/msg/BBoxArray`): List of detected `BBox` coordinates (`x`, `y`, `w`, `h`).

## Dependencies

    sudo apt update
    sudo apt install -y ros-humble-cv-bridge ros-humble-rqt-image-view python3-opencv opencv-data

## Build

    cd ~/ros2_ws
    colcon build --packages-select face_detection_pkg
    source install/setup.bash

## Run

Image publisher (webcam):

    ros2 run face_detection_pkg image_publisher.py

Image publisher (video file):

    ros2 run face_detection_pkg image_publisher.py --ros-args -p video_source:=/path/to/face.mp4

Detection node:

    ros2 run face_detection_pkg detection_node.py

Visualize output:

    ros2 run rqt_image_view rqt_image_view

Monitor raw bounding boxes:

    ros2 topic echo /raw_detection
