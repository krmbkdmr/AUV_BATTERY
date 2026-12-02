import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor_node')
        self.subscription=self.create_subscription(Float32,'/battery_level',self.listener_callback,10)

    def listener_callback(self,msg):
        data=msg.data
        if data<20:
            self.get_logger().warn(f"Pil DÜşük : {data}")
        else:
            self.get_logger().info(f"Pil Seviyesi : {data}")


def main(args=None):
    rclpy.init(args=args)
    node = MonitorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__=="__main__":
    main()    