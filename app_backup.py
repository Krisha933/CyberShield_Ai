from flask import Flask, render_template, request
import pandas as pd
import joblib
from datetime import datetime

app = Flask(__name__)

# Load trained model
model = joblib.load("cybershield_final_model.pkl")

# Load features and labels
X = pd.read_csv("X.csv")
y = pd.read_csv("y.csv")

# Convert y to 1D
y = y.iloc[:, 0]


@app.route("/")
def home():

    try:
        logs = pd.read_csv("activity_logs.csv")

        total_scans = len(logs)
        safe_count = len(logs[logs["Status"] == "SAFE"])
        threat_count = len(logs[logs["Status"] == "THREAT"])

    except Exception:

        logs = pd.DataFrame()

        total_scans = 0
        safe_count = 0
        threat_count = 0

    return render_template(
        "index.html",
        prediction=None,
        probability=None,
        actual=None,
        result=None,
        logs=logs.to_dict("records"),
        total_scans=total_scans,
        safe_count=safe_count,
        threat_count=threat_count
    )


@app.route("/predict", methods=["POST"])
def predict():

    # Get record number
    record_number = int(request.form["record_number"])

    # Validate record number
    if record_number < 1 or record_number > len(X):

        return render_template(
            "index.html",
            prediction="INVALID",
            probability=None,
            actual=None,
            result="Invalid record number",
            logs=[],
            total_scans=0,
            safe_count=0,
            threat_count=0
        )

    # Convert record number to index
    index = record_number - 1

    # Get selected record
    sample = X.iloc[[index]]

    # Make prediction
    prediction_value = model.predict(sample)[0]

    # Get probability
    probability_values = model.predict_proba(sample)[0]

    attack_probability = round(
        probability_values[1] * 100,
        2
    )

    # Get actual label
    actual_value = y.iloc[index]

    # Convert prediction to text
    if prediction_value == 0:
        prediction = "NORMAL"
    else:
        prediction = "ATTACK"

    # Convert actual label to text
    if actual_value == 0:
        actual = "NORMAL"
    else:
        actual = "ATTACK"

    # Check prediction
    if prediction_value == actual_value:
        result = "CORRECT PREDICTION"
    else:
        result = "INCORRECT PREDICTION"

    # Save activity log
    current_time = datetime.now().strftime("%H:%M:%S")

    if prediction == "NORMAL":
        status = "SAFE"
    else:
        status = "THREAT"

    log_data = pd.DataFrame([{
        "Time": current_time,
        "Record": record_number,
        "Prediction": prediction,
        "Probability": f"{attack_probability}%",
        "Status": status
    }])

    log_data.to_csv(
        "activity_logs.csv",
        mode="a",
        header=False,
        index=False
    )

    # Load updated logs
    logs = pd.read_csv("activity_logs.csv")

    total_scans = len(logs)

    safe_count = len(
        logs[logs["Status"] == "SAFE"]
    )

    threat_count = len(
        logs[logs["Status"] == "THREAT"]
    )

    # Return result to dashboard
    return render_template(
        "index.html",
        prediction=prediction,
        probability=attack_probability,
        actual=actual,
        result=result,
        logs=logs.to_dict("records"),
        total_scans=total_scans,
        safe_count=safe_count,
        threat_count=threat_count
    )


if __name__ == "__main__":
    app.run(debug=True)