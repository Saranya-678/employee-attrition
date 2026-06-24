import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score, confusion_matrix
import numpy as np

print("="*60)
print("EMPLOYEE ATTRITION PREDICTION - MODEL TRAINING")
print("Model: Gradient Boosting Classifier")
print("="*60)

print("\n[1/6] Loading dataset...")
df = pd.read_csv("../../data/Employee-Attrition.csv")

print(f"Dataset shape: {df.shape}")
print(f"Attrition distribution:\n{df['Attrition'].value_counts()}")

# Encode target variable
df['Attrition'] = df['Attrition'].map({'Yes': 1, 'No': 0})

print("\n[2/6] Preparing features...")
# Select only the 5 features we collect in the employee profile
X = df[['Age','MonthlyIncome','YearsAtCompany','JobSatisfaction','WorkLifeBalance']]
y = df['Attrition']

print(f"Features shape: {X.shape}")
print(f"Features used: {list(X.columns)}")

# Check for missing values
print(f"Missing values:\n{X.isnull().sum()}")

print("\n[3/6] Splitting data...")
# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"Training set shape: {X_train.shape}")
print(f"Test set shape: {X_test.shape}")
print(f"Training set attrition rate: {y_train.mean():.2%}")
print(f"Test set attrition rate: {y_test.mean():.2%}")

print("\n[4/6] Training Gradient Boosting model...")
# Train Gradient Boosting model with optimized parameters
model = GradientBoostingClassifier(
    n_estimators=200,
    learning_rate=0.1,
    max_depth=5,
    min_samples_split=20,
    min_samples_leaf=10,
    subsample=0.8,
    random_state=42,
    verbose=1
)

model.fit(X_train, y_train)

print("\n[5/6] Evaluating model...")
# Evaluate model
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)[:, 1]

accuracy = accuracy_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred_proba)

print(f"\n{'='*60}")
print("MODEL PERFORMANCE METRICS")
print(f"{'='*60}")
print(f"Accuracy: {accuracy:.3f}")
print(f"ROC-AUC Score: {roc_auc:.3f}")
print(f"\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['No Attrition', 'Attrition']))

print(f"\nConfusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(f"True Negatives: {cm[0][0]}, False Positives: {cm[0][1]}")
print(f"False Negatives: {cm[1][0]}, True Positives: {cm[1][1]}")

# Feature importance
print(f"\n{'='*60}")
print("FEATURE IMPORTANCE")
print(f"{'='*60}")
feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)
print(feature_importance.to_string(index=False))

# Test prediction with sample data
print(f"\n{'='*60}")
print("SAMPLE PREDICTIONS")
print(f"{'='*60}")

samples = [
    [30, 5000, 2, 3, 3],   # Young, moderate income, new employee
    [45, 8000, 10, 4, 4],  # Experienced, high satisfaction
    [35, 3000, 1, 1, 1],   # Low income, low satisfaction
]

sample_descriptions = [
    "Young employee, moderate income, 2 years tenure",
    "Experienced employee, high income, high satisfaction",
    "Low income, low satisfaction, new employee"
]

for sample, desc in zip(samples, sample_descriptions):
    sample_array = np.array([sample])
    prob = model.predict_proba(sample_array)[0][1]
    prediction = "HIGH RISK" if prob >= 0.7 else "MEDIUM RISK" if prob >= 0.3 else "LOW RISK"
    print(f"\n{desc}")
    print(f"Input: Age={sample[0]}, Income={sample[1]}, Years={sample[2]}, JobSat={sample[3]}, WorkLife={sample[4]}")
    print(f"Attrition probability: {prob:.3f} ({prediction})")

print("\n[6/6] Saving model...")
# Save model
joblib.dump(model, "attrition_model.pkl")
print(f"✅ Model saved to attrition_model.pkl")
print(f"Model type: Gradient Boosting Classifier")
print(f"Model expects {X.shape[1]} features: {list(X.columns)}")

print(f"\n{'='*60}")
print("TRAINING COMPLETED SUCCESSFULLY!")
print(f"{'='*60}")
