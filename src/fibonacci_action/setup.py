from setuptools import find_packages, setup

package_name = 'fibonacci_action'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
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
            'fibonacci_server=fibonacci_action.fibonacci_action_server:main',
            'fibonacci_client=fibonacci_action.fibonacci_action_client:main',
            'parameter_demo=fibonacci_action.parameter_demo:main',
        ],
    },
)
