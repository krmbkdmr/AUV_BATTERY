import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from std_srvs.srv import Trigger

class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor_node')
        self.subscription=self.create_subscription(Float32,'/battery_level',self.listener_callback,10)
        self.recharge_client=self.create_client(Trigger,'/recharge')
        self.recharge_pending = False

    def recharge_response_callback(self,future):
        response = future.result()
        self.get_logger().info(f"Servis cevabı: {response.message}")
        self.recharge_pending=False

    def listener_callback(self,msg):
        data=msg.data
        if data<5 and  not self.recharge_pending:
            self.recharge_pending=True
            request = Trigger.Request()
            future = self.recharge_client.call_async(request)
            future.add_done_callback(self.recharge_response_callback)
        if data<20:
            self.get_logger().warn(f"Pil Düşük : {data}")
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