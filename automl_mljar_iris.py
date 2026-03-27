# AutoML Pipeline with MLJAR-supervised on the Iris Dataset

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from supervised.automl import AutoML
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Load and Prepare the Dataset
dataset = load_iris(as_frame=True)
X = dataset.data
y = dataset.target

# 2. Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Configure and Run MLJAR-supervised AutoML Pipeline
automl = AutoML(
    mode="Compete",              # Fast and accurate mode
    total_time_limit=300,         # Total time limit in seconds (5 minutes)
    eval_metric="accuracy",      # Evaluation metric
    algorithms=["LightGBM", "Xgboost", "CatBoost", "Random Forest", "Extra Trees", "Nearest Neighbors", "Linear"],
    random_state=42,
    explain_level=1               # Basic explanations
)

automl.fit(X_train, y_train)

# 4. Evaluate the Best Model
y_pred = automl.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("\nBest pipeline test accuracy:", accuracy)
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))

# 5. Save the AutoML results and leaderboard
automl.report()

# Notes:
# - To install dependencies: pip install mljar-supervised scikit-learn pandas
# - The script will generate an AutoML report in the 'MLJAR_AutoML_1' folder.
