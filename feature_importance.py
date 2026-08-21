import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Load feature data
X = pd.read_csv("X.csv")

# Load trained model
model = joblib.load("cybershield_model.pkl")

print("Model loaded successfully!")

# Get feature importance
importance = model.feature_importances_

# Create DataFrame
feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": importance
})

# Sort by importance
feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 20 Important Features:")
print(feature_importance.head(20))

# Select top 20
top_features = feature_importance.head(20)

# Plot
plt.figure(figsize=(10, 8))

plt.barh(
    top_features["Feature"][::-1],
    top_features["Importance"][::-1]
)

plt.xlabel("Importance")
plt.ylabel("Feature")
plt.title("CyberShield - Top 20 Feature Importance")

plt.tight_layout()

# Save graph
plt.savefig("feature_importance.png", dpi=300)

print("\nFeature importance graph saved successfully!")
print("File: feature_importance.png")

plt.show()