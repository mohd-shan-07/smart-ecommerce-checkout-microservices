from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="ecommerce"
)

cursor = db.cursor()

@app.route('/cart', methods=['POST'])
def add_cart():

    data = request.json

    cursor.execute(
        "INSERT INTO cart(product_id,quantity) VALUES(%s,%s)",
        (data['product_id'], data['quantity'])
    )

    db.commit()

    return {"message": "Item added to cart"}

@app.route('/cart', methods=['GET'])
def view_cart():

    cursor.execute("SELECT * FROM cart")
    result = cursor.fetchall()

    return jsonify(result)

if __name__ == "__main__":
    app.run(port=5002)