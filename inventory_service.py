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

@app.route('/inventory', methods=['POST'])
def add_product():

    data = request.json

    sql = "INSERT INTO inventory(product_name,price,quantity) VALUES(%s,%s,%s)"
    val = (data['name'], data['price'], data['quantity'])

    cursor.execute(sql, val)
    db.commit()

    return {"message": "Product added"}

@app.route('/inventory', methods=['GET'])
def get_products():

    cursor.execute("SELECT * FROM inventory")
    result = cursor.fetchall()

    return jsonify(result)

if __name__ == "__main__":
    app.run(port=5001)