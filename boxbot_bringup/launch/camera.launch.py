#!/usr/bin/python3
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro

from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.actions import OpaqueFunction


def launch_setup(context, *args, **kwargs):
    ####### DATA INPUT ##########
    # This is to access the argument variables. Otherwise we cant access the values
    robot_name = LaunchConfiguration("robot_name").perform(context)

    # Define the package directory and configuration file path
    config_dir = os.path.join(get_package_share_directory("boxbot_bringup"), "config")
    config_file_path = os.path.join(config_dir, "camera_" + robot_name + ".yaml")

    # Define the camera_node launch action
    camera_node = Node(
        package="camera_ros",  # Update this to the package where your camera_node is defined
        executable="camera_node",
        name="camera_node",
        parameters=[config_file_path],
        output="screen",
    )

    return [camera_node]


def generate_launch_description():

    robot_name_arg = DeclareLaunchArgument("robot_name", default_value="boxbot_X")

    return LaunchDescription([robot_name_arg, OpaqueFunction(function=launch_setup)])
