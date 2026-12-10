from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'ackermann_bot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        (os.path.join('share',package_name),['package.xml']),
        (os.path.join('share',package_name,'launch'),glob('launch/*.launch.py')),
        (os.path.join('share',package_name,'urdf'),glob('urdf/*')),
        (os.path.join('share',package_name,'config'),glob('config/*')),
        (os.path.join('share',package_name,'worlds'),glob('worlds/*')),
        (os.path.join('share',package_name,'maps'),glob('maps/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='sapnasunknalle@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'lidar_obstacle_detector = ackermann_bot.lidar_obstacle_detector:main',
            'safety_controller = ackermann_bot.safety_controller:main',
            'camera_processor = ackermann_bot.camera_processor:main',
        ],
    },
)
