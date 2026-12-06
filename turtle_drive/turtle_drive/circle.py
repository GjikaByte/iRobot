import rclpy                                  
from rclpy.node import Node                  
from geometry_msgs.msg import Twist           


class Circle(Node):
    def __init__(self):
        super().__init__('circle')           
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.5, self.tick) 
        self.declare_parameter('speed', 1.0)  

    def tick(self):
        msg = Twist()                         
        msg.linear.x = self.get_parameter('speed').value
        msg.angular.z = 1.0                   
        self.pub.publish(msg)                 


def main():
    rclpy.init()                              
    node = Circle()
    try:
        rclpy.spin(node)                      
    except KeyboardInterrupt:                 
        pass


if __name__ == '__main__':
    main()