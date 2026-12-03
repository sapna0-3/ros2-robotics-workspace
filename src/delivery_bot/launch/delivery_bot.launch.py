from launch import LaunchDescription  # holds instruction for launching process
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():  # function ros2 calls to obtain the launch instructions

    speed = LaunchConfiguration('robot_speed')

    return LaunchDescription([

        DeclareLaunchArgument('robot_speed',default_value='0.2'),

        Node(
            package='delivery_bot',
            executable='movement_controller',
            parameters=[{'robot_speed':speed}]
        ),

        Node(   
            package='delivery_bot',
            executable='lidar_sensor',
            name='lidar_sensor'
        ), 

        Node(
            package='delivery_bot',
            executable='obstacle_detector',
            name='obstacle_detector'
        ),

        Node(
            package='delivery_bot',
            executable='movement_controller',
            name='movement_controller'
        ),

        Node(
            package='delivery_bot',
            executable='movement_controller',
            parameters=[{'robot_speed':0.4}]
        ),  # this allows you to configure your robot when starting it

        Node(
            package='delivery_bot',
            executable='lidar_sensor',
            remappings=[('/scan','/robot1/scan')]
        ),  # node's /scan topic is remapped to /robot1/scan

        Node(
            package='delivery_bot',
            executable='lidar_sensor',
            namespace='robot1'
        ) 
        
    ])