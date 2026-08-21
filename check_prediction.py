import pandas as pd
import joblib

# Load model
model = joblib.load("cybershield_final_model.pkl")

# Load features and labels
X = pd.read_csv("X.csv")
y = pd.read_csv("y.csv")

# Convert y to 1D
y = y.iloc[:, 0]

print("Data loaded successfully!")

print("X shape:", X.shape)
print("y shape:", y.shape)

print("\nChecking first 10 records...")
print("--------------------------------")

for i in range(10):

    sample = X.iloc[[i]]

    prediction = model.predict(sample)[0]

    actual = y.iloc[i]

    if prediction == 0:
        predicted_name = "NORMAL"
    else:
        predicted_name = "ATTACK"

    if actual == 0:
        actual_name = "NORMAL"
    else:
        actual_name = "ATTACK"

    if prediction == actual:
        result = "CORRECT"
    else:
        result = "INCORRECT"

    print(
        f"Record {i+1}: "
        f"Actual = {actual_name}, "
        f"Predicted = {predicted_name}, "
        f"Result = {result}"
    )