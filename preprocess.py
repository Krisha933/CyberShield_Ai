import pandas as pd

# Load dataset
file_path = "dataset/KDDTrain+.txt"

data = pd.read_csv(file_path, header=None)

print("Dataset loaded successfully!")
print("Original shape:", data.shape)

# Column 41 contains attack name
attack_column = 41

# Create binary target
# 0 = Normal
# 1 = Attack
data["target"] = data[attack_column].apply(
    lambda x: 0 if x == "normal" else 1
)

# Remove attack name and difficulty level
data = data.drop(columns=[41, 42])

print("\nAfter removing label columns:")
print("Shape:", data.shape)

# Convert categorical columns into numbers
data = pd.get_dummies(data)

print("\nAfter converting text to numbers:")
print("Shape:", data.shape)

# Separate features and target
X = data.drop(columns=["target"])
y = data["target"]

print("\nFeatures shape:", X.shape)
print("Target shape:", y.shape)

# Save preprocessed data
X.to_csv("X.csv", index=False)
y.to_csv("y.csv", index=False)

print("\nX and y saved successfully!")
print("Preprocessing completed successfully!")
