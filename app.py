from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        distance = float(request.form["distance"])
        average = float(request.form["average"])
        price = float(request.form["price"])

        petrol_used = distance / average
        cost = petrol_used * price
        result = {
            "petrol_used": round(petrol_used, 2),
            "cost": round(cost, 2)
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
