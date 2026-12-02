import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class BatteryNode(Node):

    def __init__(self):
        super().__init__('battery_node')

        self.battery_level = 100.0

        # Publisher oluşturma
        self.publisher_ = self.create_publisher(
            Float32,
            '/battery_level',
            10
        )

        # Her saniye timer_callback fonksiyonunu çağır
        self.timer = self.create_timer(1.0, self.timer_callback)

        self.get_logger().info('Battery Node başlatıldı!')

    def timer_callback(self):

        # Pil seviyesini azalt
        if self.battery_level > 0:
            self.battery_level -= 1

        # Mesaj oluştur
        msg = Float32()
        msg.data = float(self.battery_level)

        # Mesajı yayınla
        self.publisher_.publish(msg)

        self.get_logger().info(
            f'Pil Seviyesi: %{self.battery_level}'
        )

def main(args=None):
    rclpy.init(args=args)

    node = BatteryNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
