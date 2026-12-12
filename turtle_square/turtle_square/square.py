import rclpy                                  
from rclpy.node import Node                  
from geometry_msgs.msg import Twist    
from turtlesim.msg import Pose
import math

class Square(Node):
    def __init__(self):
        super().__init__('square')           
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        self.pose = None
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)

        self.timer = self.create_timer(0.05, self.tick)
        self.declare_parameter('speed', 1.0)
        self.declare_parameter('side', 2.0)
        self.state = 'drive'
        self.start = None
        self.sides_done = 0

    def tick(self):
        if self.pose is None:
            return
        if self.start is None:
            self.start = self.pose

        msg = Twist()

        if self.sides_done >= 4:
            self.pub.publish(msg)
            return

        if self.state == 'drive':
            dist = math.hypot(self.pose.x - self.start.x, self.pose.y - self.start.y)
            if dist < self.get_parameter('side').value:
                msg.linear.x = self.get_parameter('speed').value
            else:
                self.state = 'turn'
                self.start = self.pose
                self.get_logger().info('turn')
        else:
            d = self.pose.theta - self.start.theta
            turned = math.atan2(math.sin(d), math.cos(d))
            if turned < math.pi / 2:
                msg.angular.z = 0.5
            else:
                self.state = 'drive'
                self.start = self.pose
                self.sides_done += 1
                self.get_logger().info(f'side {self.sides_done} done')

        self.pub.publish(msg)            

    def on_pose(self, msg):
        self.pose = msg
        
def main():
    rclpy.init()                              
    node = Square()
    try:
        rclpy.spin(node)                      
    except KeyboardInterrupt:                 
        pass


if __name__ == '__main__':
    main()