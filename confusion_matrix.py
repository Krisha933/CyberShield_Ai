import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Load data
X = pd.read_csv("X.csv")
y = pd.read_csv("y.csv").squeeze()

# Load trained model
model = joblib.load("cybershield_model.pkl")

print("Model loaded successfully!")

# Same train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Predictions
y_pred = model.predict(X_test)

# Create confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# Display confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Normal", "Attack"]
)

display.plot()

plt.title("CyberShield - Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")

plt.tight_layout()

# Save graph
plt.savefig("confusion_matrix.png", dpi=300)

print("\nConfusion matrix saved successfully!")
print("File: confusion_matrix.png")

plt.show()