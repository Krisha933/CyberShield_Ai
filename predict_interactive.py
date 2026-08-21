import pandas as pd
import joblib

# Load trained model
model = joblib.load("cybershield_final_model.pkl")

# Load feature names
X = pd.read_csv("X.csv")

print("=" * 50)
print("        CYBERSHIELD THREAT DETECTOR")
print("=" * 50)

print("\nModel loaded successfully!")
print("Number of features:", len(X.columns))

# Use an existing record for demonstration
record_number = int(input("\nEnter record number (1-125973): "))

if record_number < 1 or record_number > len(X):
    print("Invalid record number!")
    exit()

# Select record
sample = X.iloc[[record_number - 1]]

# Prediction
prediction = model.predict(sample)[0]

# Probability
probability = model.predict_proba(sample)[0]

print("\n" + "=" * 50)
print("                 RESULT")
print("=" * 50)

if prediction == 0:
    print("Prediction : NORMAL")
    print("Status     : Safe traffic")
else:
    print("Prediction : ATTACK")
    print("Status     : Suspicious traffic")

print("\nNormal probability :", round(probability[0] * 100, 2), "%")
print("Attack probability :", round(probability[1] * 100, 2), "%")

print("=" * 50)