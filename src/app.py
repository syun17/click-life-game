from flask import Flask, request, jsonify, render_template
import dataprocess

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/next_month", methods=["POST"])
def api_next_month():
    data = request.json
    data = dataprocess.click(data)

    return jsonify({
        "responce": data
    })
@app.route("/api/buy", methods=["POST"])
def api_buy():
    data = request.json
    data = dataprocess.buy(data["payload"], data["qty"])

    return jsonify({
        "responce": data
    })

@app.route("/api/sell", methods=["POST"])
def api_sell():
    data = request.json
    data = dataprocess.sell(data["payload"], data["qty"])

    return jsonify({
        "responce": data
    })

if __name__ == "__main__":
    app.run(debug=True)
