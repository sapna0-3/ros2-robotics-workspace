# ROS 2 Jazzy Robotics Workspace

My hands-on learning workspace for ROS 2 Jazzy and robotics development.

## Environment
- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo Sim 8
- Python
- C++

## Projects

### 1. Autonomous Ackermann Robot
Autonomous vehicle simulation and navigation development.
- Ackermann steering robot model using URDF/Xacro
- Gazebo simulation environment
- LiDAR-based obstacle detection
- Camera-based image processing
- Safety controller development
- ROS 2 launch and controller configuration

**Status:** Work in progress.

### 2. Delivery Bot
Autonomous indoor delivery robot project.
- LiDAR
- Obstacle detection
- Movement control
- Gazebo simulation

### 3. Conveyor System
ROS 2 conveyor monitoring and control project.
- Publishers and subscribers
- Custom interfaces
- Parameters and YAML
- Launch files
- Safety supervision

### 4. Integration Demo
ROS 2 parameters, namespaces and launch files.

### 5. Executor Demo
ROS 2 callback groups and multithreaded execution.

### 6. Lifecycle Demo
ROS 2 managed nodes and lifecycle concepts.

### 7. Robot Description
Robot modeling and description using URDF and Xacro.

## Building the workspace

```bash
source /opt/ros/jazzy/setup.bash

cd ~/ros2_ws

colcon build --symlink-install

source install/setup.bash
```

## Status

Learning and developing. Projects are works in progress.