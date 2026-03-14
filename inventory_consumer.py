import pika
import json

def callback(ch, method, properties, body):

    data = json.loads(body)

    print("Payment received")
    print("Product ID:", data["product_id"])
    print("Quantity:", data["quantity"])
    print("Updating inventory...")

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

channel = connection.channel()

channel.queue_declare(queue='payment_processed')

channel.basic_consume(
    queue='payment_processed',
    on_message_callback=callback,
    auto_ack=True
)

print("Waiting for payment events...")

channel.start_consuming()