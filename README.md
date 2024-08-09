### What is this repository for? ###

* Contains The Construct's Boxbot ROS 2 drivers.
    * Features multi-robot launch (more than 1 boxbot).
    * Packages:
        * Bringup.
        * Description.
        * [YD Lidar X2](https://github.com/YDLIDAR/ydlidar_ros2_driver)
        * [`ros2_laser_scan_matcher`](https://github.com/AlexKaravaev/ros2_laser_scan_matcher) adds lidar odometry.
        
* Version 1.0

### How do I get set up? ###

1. Install [Docker Engine](https://docs.docker.com/engine/install/ubuntu/).
2. Run docker compose:
```
docker compose -f /path/to/boxbot/docker/humble/docker-compose.yaml up -d
```

The boxbot's drivers will be available at boot. Check topics to confirm.

### Who do I talk to? ###

* rgonzalez@theconstruct.ai