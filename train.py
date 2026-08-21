import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

import joblib


# ==========================================
# STEP 1: Load preprocessed data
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

print("\nTraining data:")
print("X_train:", X_train.shape)
print("y_train:", y_train.shape)

print("\nTesting data:")
print("X_test:", X_test.shape)
print("y_test:", y_test.shape)


# ==========================================
# STEP 3: Create Random Forest model
# ==========================================

print("\nCreating Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)


# ==========================================
# STEP 4: Train model
# ==========================================

print("Training model...")

model.fit(X_train, y_train)

print("Model training completed!")


# ==========================================
# STEP 5: Make predictions
# ==========================================

print("\nMaking predictions...")

y_pred = model.predict(X_test)


# ==========================================
# STEP 6: Evaluate model
# ==========================================

accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))


# ==========================================
# STEP 7: Save model
# ==========================================

joblib.dump(model, "cybershield_model.pkl")

print("\nModel saved successfully!")
print("File: cybershield_model.pkl")