import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

# ==========================================
# 1. INPUT: Load and Understand Data
# ==========================================
# Load the classic Iris benchmark dataset (150 samples, 4 dimensions, 3 classes)
iris = load_iris()
X = iris.data
y = iris.target
feature_names = iris.feature_names
target_names = iris.target_names

print(f"Dataset Loaded Successfully.")
print(f"Features: {feature_names}")
print(f"Classes: {target_names}")
print(f"Dataset Shape: {X.shape}")

# ==========================================
# 2. PROCESS: Preprocessing & Model Training
# ==========================================

# Step A: Train-Test Split (80% Train, 20% Test) with shuffling
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# Step B: Feature Scaling (StandardScaler: Mean = 0, Variance = 1)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Step C: Tuning K Value (Finding Optimal K via Elbow Method)
error_rates = []
k_range = range(1, 15)

for k in k_range:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_scaled, y_train)
    pred_k = knn.predict(X_test_scaled)
    error_rates.append(np.mean(pred_k != y_test))

# Instantiate KNN Model with optimal K=5 as per blueprint
model = KNeighborsClassifier(n_neighbors=5)

# FIT (Train model on training set)
model.fit(X_train_scaled, y_train)

# PREDICT (Apply logic to test set)
predictions = model.predict(X_test_scaled)

# ==========================================
# 3. OUTPUT: Evaluation & Diagnostic Visuals
# ==========================================

# Evaluation Metrics
acc = accuracy_score(y_test, predictions)
cm = confusion_matrix(y_test, predictions)

print("\n" + "=" * 40)
print(f"Model Accuracy: {acc * 100:.2f}%")
print("=" * 40)
print("\nDetailed Classification Report (Precision, Recall, F1-Score):")
print(classification_report(y_test, predictions, target_names=target_names))

# Plotting Results: K Value Error Rate & Confusion Matrix
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Plot 1: Elbow Method for K Value Selection
axes[0].plot(k_range, error_rates, color="blue", linestyle="dashed", marker="o", markerfacecolor="red", markersize=8)
axes[0].set_title("Error Rate vs. K Value (Elbow Method)")
axes[0].set_xlabel("K Value")
axes[0].set_ylabel("Error Rate")
axes[0].grid(True)

# Plot 2: Confusion Matrix Heatmap
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=target_names, yticklabels=target_names, ax=axes[1])
axes[1].set_title("Confusion Matrix")
axes[1].set_xlabel("Predicted Label")
axes[1].set_ylabel("True Label")

plt.tight_layout()
plt.show()