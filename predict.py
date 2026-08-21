import pandas as pd
import joblib

# Load final trained model
model = joblib.load("cybershield_final_model.pkl")

print("CyberShield model loaded successfully!")

# Load test data
X = pd.read_csv("X.csv")

print("\nTesting prediction on first 10 records...")

# Predict first 10 records
predictions = model.predict(X.head(10))

print("\nPredictions:")

for i, prediction in enumerate(predictions):
    if prediction == 0:
        result = "NORMAL"
    else:
        result = "ATTACK"

    print(f"Record {i + 1}: {result}")