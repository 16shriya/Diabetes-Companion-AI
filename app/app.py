# app.py

from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("models/catboost_model.pkl")


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/predict", methods=["POST"])
def predict():

    glucose = float(request.form["glucose"])
    bmi = float(request.form["bmi"])
    age = float(request.form["age"])
    bp = float(request.form["bp"])
    insulin = float(request.form["insulin"])
    pregnancies = float(request.form["pregnancies"])
    skin = float(request.form["skin"])
    dpf = float(request.form["dpf"])

    patient = pd.DataFrame(
        {
            "Pregnancies": [pregnancies],
            "Glucose": [glucose],
            "BloodPressure": [bp],
            "SkinThickness": [skin],
            "Insulin": [insulin],
            "BMI": [bmi],
            "DiabetesPedigreeFunction": [dpf],
            "Age": [age],
        }
    )

    risk = model.predict_proba(patient)[0][1]

    return render_template("result.html", risk=round(risk * 100, 2))


if __name__ == "__main__":
    app.run(debug=True)
