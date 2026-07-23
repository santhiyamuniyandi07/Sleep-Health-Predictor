import joblib
import pandas as pd

# Load Model
model = joblib.load("model/sleep_model.pkl")

# Load Encoders
encoders = joblib.load("model/encoders.pkl")


def predict_sleep(data):

    # Encode categorical values
    for col in encoders:
        data[col] = encoders[col].transform([data[col]])[0]

    # Convert to DataFrame
    df = pd.DataFrame([data])

    # Predict Sleep Quality
    prediction = int(model.predict(df)[0])

    # Convert Prediction into Result
    if prediction >= 8:
        result = "Good"
        tip = "😊 Excellent Sleep Quality! Keep maintaining your healthy lifestyle."

    elif prediction >= 5:
        result = "Average"
        tip = "😐 Your sleep quality is average. Try sleeping earlier and reduce stress."

    else:
        result = "Poor"
        tip = "😴 Poor sleep quality. Reduce screen time, exercise regularly, and maintain a fixed sleep schedule."

    return prediction, result, tip