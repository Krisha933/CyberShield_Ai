from flask import Flask, render_template, request
import pandas as pd
import joblib
from datetime import datetime
import os


app = Flask(__name__)


# ============================================================
# LOAD MODEL
# ============================================================

model = joblib.load("cybershield_final_model.pkl")


# ============================================================
# LOAD DATA
# ============================================================

X = pd.read_csv("X.csv")
y = pd.read_csv("y.csv")

# Convert y to 1D Series
y = y.iloc[:, 0]


# ============================================================
# LEVEL 2 - THREAT INTELLIGENCE DATA
# ============================================================

KDD_COLUMNS = [
    "duration",
    "protocol",
    "service",
    "flag",
    "src_bytes",
    "dst_bytes",
    "land",
    "wrong_fragment",
    "urgent",
    "hot",
    "num_failed_logins",
    "logged_in",
    "num_compromised",
    "root_shell",
    "su_attempted",
    "num_root",
    "num_file_creations",
    "num_shells",
    "num_access_files",
    "num_outbound_cmds",
    "is_host_login",
    "is_guest_login",
    "count",
    "srv_count",
    "serror_rate",
    "srv_serror_rate",
    "rerror_rate",
    "srv_rerror_rate",
    "same_srv_rate",
    "diff_srv_rate",
    "srv_diff_host_rate",
    "dst_host_count",
    "dst_host_srv_count",
    "dst_host_same_srv_rate",
    "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate",
    "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate",
    "dst_host_srv_serror_rate",
    "dst_host_rerror_rate",
    "dst_host_srv_rerror_rate",
    "attack_type",
    "difficulty"
]


kdd_df = pd.read_csv(
    "dataset/KDDTrain+.txt",
    header=None,
    names=KDD_COLUMNS
)


# ============================================================
# ACTIVITY LOG FILE
# ============================================================

LOG_FILE = "activity_logs.csv"

LOG_COLUMNS = [
    "Time",
    "Record",
    "Prediction",
    "Probability",
    "Status"
]


# Create log file if it does not exist
if not os.path.exists(LOG_FILE):

    pd.DataFrame(
        columns=LOG_COLUMNS
    ).to_csv(
        LOG_FILE,
        index=False
    )


# ============================================================
# LOAD ACTIVITY LOGS
# ============================================================

def load_logs():

    try:

        logs_df = pd.read_csv(LOG_FILE)

        if logs_df.empty:
            return []

        return logs_df.to_dict("records")

    except Exception:

        return []


# ============================================================
# DASHBOARD STATISTICS
# ============================================================

def dashboard_stats():

    logs = load_logs()

    total_scans = len(logs)

    safe_count = 0
    threat_count = 0

    for log in logs:

        if str(log.get("Status", "")).upper() == "THREAT":

            threat_count += 1

        else:

            safe_count += 1

    return (
        total_scans,
        safe_count,
        threat_count,
        logs
    )


# ============================================================
# LEVEL 2 - THREAT INTELLIGENCE
# ============================================================

def get_threat_intelligence(record_number):

    index = record_number - 1

    row = kdd_df.iloc[index]

    return {

        "protocol": str(
            row["protocol"]
        ).upper(),

        "service": str(
            row["service"]
        ).upper(),

        "connection_state": str(
            row["flag"]
        ).upper(),

        "source_bytes": int(
            row["src_bytes"]
        ),

        "destination_bytes": int(
            row["dst_bytes"]
        ),

        "attack_type": str(
            row["attack_type"]
        ).upper()
    }


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():

    (
        total_scans,
        safe_count,
        threat_count,
        logs
    ) = dashboard_stats()

    return render_template(

        "index.html",

        prediction=None,
        probability=None,
        actual=None,
        result=None,

        risk_score=0,
        risk_level="LOW",
        threat_status="SAFE",

        explanation="",
        recommended_action="",

        threat_intelligence=None,

        total_scans=total_scans,
        safe_count=safe_count,
        threat_count=threat_count,

        logs=logs
    )


# ============================================================
# THREAT PREDICTION
# ============================================================

@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    # ========================================================
    # GET RECORD NUMBER
    # ========================================================

    try:

        record_number = int(
            request.form["record_number"]
        )

    except (ValueError, KeyError):

        (
            total_scans,
            safe_count,
            threat_count,
            logs
        ) = dashboard_stats()

        return render_template(

            "index.html",

            prediction="INVALID",
            probability=0,
            actual="UNKNOWN",
            result="INVALID RECORD",

            risk_score=0,
            risk_level="LOW",
            threat_status="INVALID",

            explanation=(
                "The entered record number "
                "is not valid."
            ),

            recommended_action=(
                "Enter a valid numeric dataset "
                "record number."
            ),

            threat_intelligence=None,

            total_scans=total_scans,
            safe_count=safe_count,
            threat_count=threat_count,

            logs=logs
        )


    # ========================================================
    # VALIDATE RECORD NUMBER
    # ========================================================

    if record_number < 1 or record_number > len(X):

        (
            total_scans,
            safe_count,
            threat_count,
            logs
        ) = dashboard_stats()

        return render_template(

            "index.html",

            prediction="INVALID",
            probability=0,
            actual="UNKNOWN",
            result="INVALID RECORD",

            risk_score=0,
            risk_level="LOW",
            threat_status="INVALID",

            explanation=(
                f"Record number must be between "
                f"1 and {len(X)}."
            ),

            recommended_action=(
                "Enter a valid record number."
            ),

            threat_intelligence=None,

            total_scans=total_scans,
            safe_count=safe_count,
            threat_count=threat_count,

            logs=logs
        )


    # ========================================================
    # SELECT DATASET RECORD
    # ========================================================

    index = record_number - 1

    sample = X.iloc[[index]]

    threat_intelligence = get_threat_intelligence(
        record_number
    )


    # ========================================================
    # MODEL PREDICTION
    # ========================================================

    prediction_value = model.predict(sample)[0]


    # ========================================================
    # MODEL PROBABILITY
    # ========================================================

    try:

        probability_values = model.predict_proba(sample)[0]

        attack_probability = 0.0

        classes = list(
            getattr(
                model,
                "classes_",
                []
            )
        )

        # Find ATTACK class = 1
        if 1 in classes:

            attack_index = classes.index(1)

            attack_probability = (
                probability_values[attack_index]
                * 100
            )

        # Fallback for binary classification
        elif len(probability_values) > 1:

            attack_probability = (
                probability_values[1]
                * 100
            )

        else:

            attack_probability = 0.0

    except Exception:

        attack_probability = 0.0


    attack_probability = round(
        attack_probability,
        2
    )


    # ========================================================
    # ACTUAL LABEL
    # ========================================================

    actual_value = y.iloc[index]


    # ========================================================
    # CONVERT PREDICTION TO TEXT
    # ========================================================

    if prediction_value == 0:

        prediction = "NORMAL"

    else:

        prediction = "ATTACK"


    # ========================================================
    # CONVERT ACTUAL LABEL TO TEXT
    # ========================================================

    if actual_value == 0:

        actual = "NORMAL"

    else:

        actual = "ATTACK"


    # ========================================================
    # VERIFY PREDICTION
    # ========================================================

    if prediction_value == actual_value:

        result = "CORRECT PREDICTION"

    else:

        result = "INCORRECT PREDICTION"


    # ========================================================
    # RISK ANALYSIS
    # ========================================================

    risk_score = round(
        attack_probability
    )


    # ========================================================
    # RISK LEVEL
    # ========================================================

    if risk_score >= 80:

        risk_level = "CRITICAL"

    elif risk_score >= 60:

        risk_level = "HIGH"

    elif risk_score >= 30:

        risk_level = "MEDIUM"

    else:

        risk_level = "LOW"


    # ========================================================
    # THREAT STATUS
    # ========================================================

    if prediction == "ATTACK":

        threat_status = "ACTIVE THREAT"

    else:

        threat_status = "SAFE"


    # ========================================================
    # AI SECURITY EXPLANATION
    # ========================================================

    if prediction == "ATTACK":

        explanation = (

            "The Random Forest detection engine "
            "classified this network traffic record "
            "as suspicious attack traffic. The model "
            "identified patterns associated with "
            "malicious network activity."
        )

        recommended_action = (

            "Investigate this traffic record and "
            "review the associated network activity. "
            "If the traffic is confirmed malicious, "
            "consider blocking the source and "
            "monitoring related connections."
        )

    else:

        explanation = (

            "The Random Forest detection engine "
            "classified this network traffic record "
            "as normal traffic. No strong indicators "
            "of malicious network behavior were "
            "identified by the model."
        )

        recommended_action = (

            "No immediate action is required. "
            "Continue monitoring network traffic "
            "for unusual activity."
        )


    # ========================================================
    # SAVE ACTIVITY LOG
    # ========================================================

    current_time = datetime.now().strftime(
        "%H:%M:%S"
    )


    if prediction == "NORMAL":

        status = "SAFE"

    else:

        status = "THREAT"


    log_data = pd.DataFrame([{

        "Time": current_time,

        "Record": record_number,

        "Prediction": prediction,

        "Probability": (
            f"{attack_probability}%"
        ),

        "Status": status

    }])


    log_data.to_csv(

        LOG_FILE,

        mode="a",

        header=False,

        index=False
    )


    # ========================================================
    # UPDATED DASHBOARD STATISTICS
    # ========================================================

    (
        total_scans,
        safe_count,
        threat_count,
        logs
    ) = dashboard_stats()


    # ========================================================
    # SEND DATA TO DASHBOARD
    # ========================================================

    return render_template(

        "index.html",

        prediction=prediction,

        probability=attack_probability,

        actual=actual,

        result=result,

        risk_score=risk_score,

        risk_level=risk_level,

        threat_status=threat_status,

        explanation=explanation,

        recommended_action=recommended_action,

        threat_intelligence=threat_intelligence,

        total_scans=total_scans,

        safe_count=safe_count,

        threat_count=threat_count,

        logs=logs
    )


# ============================================================
# MODEL ANALYTICS PAGE
# ============================================================

@app.route("/analytics")
def analytics():

    comparison_df = pd.read_csv(
        "model_comparison.csv"
    )


    # Convert decimal scores to percentages

    comparison_df["Accuracy"] = (
        comparison_df["Accuracy"] * 100
    ).round(2)


    comparison_df["Precision"] = (
        comparison_df["Precision"] * 100
    ).round(2)


    comparison_df["Recall"] = (
        comparison_df["Recall"] * 100
    ).round(2)


    comparison_df["F1 Score"] = (
        comparison_df["F1 Score"] * 100
    ).round(2)


    # Get Random Forest performance

    rf_rows = comparison_df[
        comparison_df["Model"] == "Random Forest"
    ]


    if not rf_rows.empty:

        rf = rf_rows.iloc[0]

        rf_accuracy = rf["Accuracy"]
        rf_precision = rf["Precision"]
        rf_recall = rf["Recall"]
        rf_f1 = rf["F1 Score"]

    else:

        rf_accuracy = 0
        rf_precision = 0
        rf_recall = 0
        rf_f1 = 0


    return render_template(

        "analytics.html",

        comparison=comparison_df.to_dict(
            "records"
        ),

        rf_accuracy=rf_accuracy,

        rf_precision=rf_precision,

        rf_recall=rf_recall,

        rf_f1=rf_f1
    )


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )