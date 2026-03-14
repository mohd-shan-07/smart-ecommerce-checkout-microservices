from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/discount', methods=['POST'])
def discount():

    data = request.json

    total = data["total"]
    code = data["code"]

    if code == "NEWYEAR":
        total = total * 0.9

    return {"final_price": total}

if __name__ == "__main__":
    app.run(port=5003)