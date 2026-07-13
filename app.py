from flask import Flask, render_template, request

import numpy as np
import pandas as pd
import pickle

app = Flask(__name__)
model = pickle.load(open("HDI.pkl", "rb"))


@app.route("/")
@app.route("/home", methods=["GET", "POST"])
def home():
    return render_template("index.html")

@app.route("/prediction", methods=["GET", "POST"])
def prediction():

    return render_template("index.html")

@app.route("/predict", methods=["GET","POST"])
def predict():

    input_features = [float(x) for x in request.form.values()]
    feature_array = np.array(input_features)

    feature_names = [
        "Life expectancy at birth",
        "Expected years of schooling",
        "Mean years of schooling",
        "Gross national income (GNI) per capita"
    ]

    df = pd.DataFrame([feature_array], columns=feature_names)
    prediction = model.predict(df)
    hdi = round(float(prediction[0]), 2)

    if hdi < 0.40:
        category = f"Low HDI : {hdi}"

    elif hdi < 0.70:
        category = f"🌎 Medium HDI : {hdi}"

    elif hdi < 0.80:
        category = f"🌏 High HDI : {hdi}"

    else:
        category = f"⭐ Very High HDI : {hdi}"

    return render_template("result.html",prediction_text=category, hdi_score=hdi)


if __name__ == "__main__":
    app.run(debug=True, port=5000)