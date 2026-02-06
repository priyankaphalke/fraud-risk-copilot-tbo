from flask import Flask, render_template, request

# Import AI reasoning modules
from logic.intent import detect_risk_signals
from logic.recommend import assess_risk

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        user_query = request.form["query"]

        # Step 1: Detect risk signals from input
        signals = detect_risk_signals(user_query)

        # Step 2: AI reasoning to assess risk
        result = assess_risk(signals)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
