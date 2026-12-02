import rclpy
from rclpy.node import node
from std_msgs.msg import Float32

class BatteryNode(Node):

    def __init__(self):
        super().__init__('battery_node')

        self.battery_level = 100.0

        self.get_logger().info('Battery Node başlatıldı!')
