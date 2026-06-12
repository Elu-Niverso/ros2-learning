import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime

class SensorSubscriber(Node):
	def __init__(self):
		super().__init__('sensor_subscriber')
		self.subscription = self.create_subscription(
			String,
			'/temperature',
			self.listener_callback,
			10)
		self.get_logger().info('Esperando datos del sensor...')

	def listener_callback(self, msg):
		timestamp = datetime.now().strftime('%H:%M:%S')
		try:
			key, value = msg.data.split(':')
			temp = float(value)
			estado = 'NORMAL' if temp < 23.0 else 'ALERTA'
			self.get_logger().info(f'[{timestamp}] Temperatura: {temp}°C - {estado}')
		except ValueError:
			self.get_logger().warn(f'Mensaje inesperado: {msg.data}')

def main(args=None):
	rclpy.init(args=args)
	node = SensorSubscriber()
	rclpy.spin(node)
	rclpy.shutdown()

if __name__ == '__main__':
	main()
