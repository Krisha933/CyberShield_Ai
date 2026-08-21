import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


# ==========================================
# STEP 1: Load data
# ==========================================

X = pd.read_csv("X.csv")
y = pd.read_csv("y.csv").squeeze()

print("Data loaded successfully!")
print("X shape:", X.shape)
print("y shape:", y.shape)


# ==========================================
# STEP 2: Train/Test Split
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# STEP 3: Create final Random Forest
# ==========================================

print("\nCreating final Random Forest model...")

final_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)


# ==========================================
# STEP 4: Train final model
# ==========================================

print("Training final model...")

final_model.fit(X_train, y_train)

print("Final model training completed!")


# ==========================================
# STEP 5: Evaluate final model
# ==========================================

y_pred = final_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\n===== FINAL MODEL PERFORMANCE =====")

print("Accuracy :", accuracy)
print("Precision:", precision)
print("Recall   :", recall)
print("F1 Score :", f1)


# ==========================================
# STEP 6: Save final model
# ==========================================

joblib.dump(final_model, "cybershield_final_model.pkl")

print("\nFinal model saved successfully!")
print("File: cybershield_final_model.pkl")