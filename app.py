from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():
    result = ""

    if request.method == "POST":
        value = float(request.form["value"])
        conversion = request.form["conversion"]

        if conversion == "c_to_f":
            result = (value * 9/5) + 32

        elif conversion == "f_to_c":
            result = (value - 32) * 5/9

        elif conversion == "km_to_miles":
            result = value * 0.621371

        elif conversion == "miles_to_km":
            result = value * 1.60934

        elif conversion == "kg_to_pounds":
            result = value * 2.20462

        elif conversion == "pounds_to_kg":
            result = value / 2.20462

        elif conversion == "meters_to_feet":
            result = value * 3.28084

        elif conversion == "feet_to_meters":
            result = value / 3.28084

        elif conversion == "inr_to_usd":
            result = value / 83

        elif conversion == "usd_to_inr":
            result = value * 83

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
