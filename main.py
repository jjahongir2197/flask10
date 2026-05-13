from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def bmi():

    result = ""

    if request.method == "POST":

        weight = float(request.form["weight"])
        height = float(request.form["height"])

        bmi_value = weight / (height * height)

        result = round(bmi_value, 2)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
