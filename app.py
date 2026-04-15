
from flask import Flask, request, jsonify
import pandas as pd
import numpy as np

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    score = (data['latitude'] + data['longitude']) % 1

    if score > 0.6:
        risk = "HIGH 🔴"
    elif score > 0.3:
        risk = "MEDIUM 🟡"
    else:
        risk = "LOW 🟢"

    return jsonify({"risk": risk})

@app.route("/data")
def data():
    df = pd.DataFrame({
        "Latitude":[28.61,28.62,28.63,28.58],
        "Longitude":[77.23,77.21,77.25,77.20]
    })
    points = [[row["Latitude"], row["Longitude"], 0.5] for _, row in df.iterrows()]
    return jsonify(points)

if __name__ == "__main__":
    app.run(debug=True)
