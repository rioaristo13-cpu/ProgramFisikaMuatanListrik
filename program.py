from flask import Flask, render_template, request
from solver.coulomb import solve_equilibrium

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    q1 = float(request.form["q1"])
    q3 = float(request.form["q3"])
    distance = float(request.form["distance"])

    result = solve_equilibrium(q1, q3, distance)

    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)