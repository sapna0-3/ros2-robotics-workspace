from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution

from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    # Package paths
    robot_description_file = PathJoinSubstitution([
        FindPackageShare('ackermann_bot'),
        'urdf',
        'ackermann_bot.xacro'
    ])

    robot_controllers = PathJoinSubstitution([
        FindPackageShare('ackermann_bot'),
        'config',
        'ackermann_controllers.yaml'
    ])

    world_file = PathJoinSubstitution([
        FindPackageShare('ackermann_bot'),
        'worlds',
        'lidar_world.sdf'
    ])

    # Convert Xacro into robot description
    robot_description_content = Command([
        FindExecutable(name='xacro'),
        ' ',
        robot_description_file
    ])

    robot_description = {
        'robot_description': ParameterValue(
            robot_description_content,
            value_type=str
        )
    }

    # Robot State Publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[
            robot_description,
            {'use_sim_time': True}
        ]
    )

    # Start Gazebo with our custom LiDAR world
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py'
            ])
        ),
        launch_arguments=[
            ('gz_args', ['-r -v 1 ', world_file])
        ]
    )

    # Spawn robot
    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        output='screen',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'ackermann_bot',
            '-allow_renaming', 'true'
        ]
    )

    # Bridge simulation clock
    clock_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'
        ],
        output='screen'
    )

    # Bridge Gazebo LiDAR to ROS 2 LaserScan
    lidar_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/lidar@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan'
        ],
        output='screen'
    )

    # Bridge rgb camera
    camera_bridge=Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/camera/image@sensor_msgs/msg/Image[gz.msgs.Image'
        ],
        output='screen'
    )
    
    # BRidge gazebo imu to ROS 2
    imu_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/imu/data@sensor_msgs/msg/Imu[gz.msgs.IMU'
        ],
        output='screen'
    )

    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[
            PathJoinSubstitution([
                FindPackageShare('ackermann_bot'),
                'config',
                'ekf.yaml'
            ]),
            {'use_sim_time': True}
        ]
    )

    slam_node= Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            PathJoinSubstitution([
                FindPackageShare('ackermann_bot'),
                'config',
                'slam.yaml'
            ]),
            {'use_sim_time': True}
        ]
    )

    # Joint state broadcaster
    joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen'
    )

    # Ackermann steering controller
    ackermann_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'ackermann_steering_controller',
            '--param-file', robot_controllers,
            '--controller-ros-args',
            '-r /ackermann_steering_controller/tf_odometry:=/tf'
        ],
        output='screen'
    )

    # Start joint broadcaster after robot spawning
    start_joint_state_broadcaster = RegisterEventHandler(
        OnProcessExit(
            target_action=spawn_robot,
            on_exit=[joint_state_broadcaster]
        )
    )

    # Start steering controller after joint broadcaster
    start_ackermann_controller = RegisterEventHandler(
        OnProcessExit(
            target_action=joint_state_broadcaster,
            on_exit=[ackermann_controller]
        )
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher,
        clock_bridge,
        lidar_bridge,
        imu_bridge,
        camera_bridge,
        spawn_robot,
        start_joint_state_broadcaster,
        start_ackermann_controller,
        ekf_node,
        slam_node
    ])
