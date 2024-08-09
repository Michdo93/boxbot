#!/usr/bin/python3
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro

from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.actions import OpaqueFunction
from launch_ros.actions import LifecycleNode


def launch_setup(context, *args, **kwargs):
    ####### DATA INPUT ##########
    # This is to access the argument variables. Otherwise we cant access the values
    robot_name = LaunchConfiguration('robot_name').perform(context)

    share_dir = get_package_share_directory('ydlidar_ros2_driver')
    path_param_file = os.path.join(share_dir, 'params', 'ydlidar_'+robot_name+'.yaml')

    

    driver_node = LifecycleNode(package='ydlidar_ros2_driver',
                                executable='ydlidar_ros2_driver_node',
                                name='ydlidar_ros2_driver_node',
                                output='screen',
                                emulate_tty=True,
                                parameters=[path_param_file],
                                namespace='/',
                                )
    tf2_node = Node(package='tf2_ros',
                    executable='static_transform_publisher',
                    name='static_tf_pub_laser',
                    arguments=['0', '0', '0.02','0', '0', '0', '1',robot_name+'_base_link',robot_name+'_laser_frame'],
                    )


    return [driver_node,tf2_node]

def generate_launch_description(): 

    robot_name_arg = DeclareLaunchArgument('robot_name', default_value='boxbot_X')

    return LaunchDescription([
        robot_name_arg,
        OpaqueFunction(function = launch_setup)
        ])
