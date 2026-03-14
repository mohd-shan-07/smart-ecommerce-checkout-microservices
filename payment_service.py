from flask import Flask, request, jsonify
import pika
import json

app = Flask(__name__)

@app.route('/pay', methods=['POST'])
def pay():

    data = request.json

    connection = pika.BlockingConnection(
        pika.ConnectionParameters('localhost')
    )

    channel = connection.channel()

    channel.queue_declare(queue='payment_processed')

    message = {
        "product_id": data["product_id"],
        "quantity": data["quantity"]
    }

    channel.basic_publish(
        exchange='',
        routing_key='payment_processed',
        body=json.dumps(message)
    )

    connection.close()

    return {"status": "payment successful"}

if __name__ == "__main__":
    app.run(port=5004)