import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    package_path = get_package_share_directory('conveyor_control')

    urdf_path=os.path.join(package_path,'description','conveyor.urdf')

    controller_config=os.path.join(package_path,'config','controllers.yaml')

    with open(urdf_path,'r') as file:
        robot_description = file.read()

    robot_state_publisher=Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}],
        output='screen'
    )

    controller_manager=Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[controller_config],
        output='screen'
    )

    return LaunchDescription([
        robot_state_publisher,controller_manager
    ])