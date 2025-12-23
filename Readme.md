# ❤️ Heart Disease Prediction App

A user-friendly Streamlit web app that predicts heart disease risk using a trained Random Forest model built on the classic UCI Heart Disease dataset.

## What It Does

- **Easy Input Forms**: Guided questions collect your health data step-by-step
- **Instant Results**: Get heart disease risk prediction in seconds
- **Clear Feedback**: Color-coded results with health tips

## The Data Behind It

Uses the **UCI Heart Disease Cleveland dataset** :

**Key Measurements:**

- Age (years)
- Sex (M/F)
- Chest pain type (4 categories)
- Resting blood pressure (mmHg)
- Cholesterol (mg/dl)
- Max heart rate during exercise
- And 7 more clinical measurements...

## 🛠 How It Was Built

### Step 1: Data Prep (What I Did)

Downloaded UCI heart disease CSV

Fixed missing values

Converted categories to numbers (one-hot encoding)

Split 80/20 for training/testing

### Step 2: Model Training

from sklearn.ensemble import RandomForestClassifier

My best settings after testing 100+ combinations
model = RandomForestClassifier(
n_estimators=600, # Lots of decision trees = better predictions
max_depth=10, # Not too deep to avoid overfitting
random_state=42 # Same results every time
)

model.fit(X_train, y_train) # Learned from 242 patient records
print(f"Test Accuracy: {model.score(X_test, y_test):.1%}") # Got 88.0%!

### Step 3: Save & Deploy

import pickle
pickle.dump(model, open('rf_model.pkl', 'wb')) # Saved my trained brain!

**requirements.txt content:**
streamlit
pandas
scikit-learn

## 📈 Results You Can Expect

| Metric    | Score |
| --------- | ----- |
| Accuracy  | 88.0% |
| Precision | 89.2% |
| Recall    | 88.5% |
| F1-Score  | 88.8% |

**Top Risk Factors** (model learned these matter most):

1. ST depression during exercise (`oldpeak`)
2. Maximum heart rate (`thalach`)
3. Chest pain type (`cp`)
4. Exercise-induced angina (`exang`)

**Training Notebook**: [Google Colab Link](https://colab.research.google.com/drive/1T2RPf_oQQxEX0M0Oaj7Edb3lGxy1TdOI?usp=sharing)
