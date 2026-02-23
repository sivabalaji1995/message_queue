import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

channel = connection.channel()

# Create queue if not exists
channel.queue_declare(queue='orders')

message = "Order Created"

channel.basic_publish(
    exchange='',
    routing_key='orders',
    body=message
)

print(" [x] Sent:", message)

connection.close()
