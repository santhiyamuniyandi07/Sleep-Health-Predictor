from flask import Flask, render_template, request
from predict import predict_sleep

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = {
        "Gender": request.form["gender"],
        "Age": int(request.form["age"]),
        "Occupation": request.form["occupation"],
        "Sleep Duration": float(request.form["sleep_duration"]),
        "Physical Activity Level": int(request.form["activity"]),
        "Stress Level": int(request.form["stress"]),
        "BMI Category": request.form["bmi"],
        "Blood Pressure": request.form["bp"],
        "Heart Rate": int(request.form["heart_rate"]),
        "Daily Steps": int(request.form["steps"]),
        "Sleep Disorder": request.form["disorder"]
    }

    # Get Prediction, Result and Tip
    prediction, result, tip = predict_sleep(data)

    return render_template(
        "result.html",
        prediction=prediction,
        result=result,
        tip=tip
    )


if __name__ == "__main__":
    app.run(debug=True)