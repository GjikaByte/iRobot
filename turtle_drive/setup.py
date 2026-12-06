from setuptools import find_packages, setup

package_name = 'turtle_drive'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/circle_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='andi',
    maintainer_email='andi@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'circle = turtle_drive.circle:main',
            'wall_guard = turtle_drive.wall_guard:main',
        ],
    },
)
