import rclpy
import math
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

class WallGuard(Node):
    def __init__(self):
        super().__init__('wall_guard')
        self.pub = self.create_publisher(Twist,'/turtle1/cmd_vel',10)
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
    
    def on_pose(self,msg):
        too_close = msg.x <1 or msg.x > 10 or msg.y < 1 or msg.y > 10
        ax = 5.5 - msg.x
        ay = 5.5 - msg.y
        distance = math.hypot(ax,ay)

        cos_angle = (ax * math.cos(msg.theta) + ay * math.sin(msg.theta)) / distance
        facing_center = cos_angle > 0.9

        cmd = Twist()
        if too_close and not facing_center:
            cmd.angular.z = 1.5
        else:
            cmd.linear.x = 1.0
        self.pub.publish(cmd)

def main():
    rclpy.init()
    node = WallGuard()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

if __name__ == '__main__':
    main()