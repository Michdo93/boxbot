#!/usr/bin/env python3

import time
import rclpy
import RPi.GPIO as GPIO
from rclpy.node import Node
from std_srvs.srv import SetBool
from rclpy.action import ActionServer
from control_msgs.action import GripperCommand


class BotboxGripper(Node):
    def __init__(self):
        super().__init__("gripper_action_server")
