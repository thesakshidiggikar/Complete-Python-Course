# 06_scikit_learn_intro.py
# This script covers Basic Machine Learning concepts using Scikit-Learn.
# NOTE: You need to install scikit-learn: pip install scikit-learn

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# --- 1. creating Dummy Data ---
# Let's say we have data on Years of Experience vs Salary.

print("--- Creating Data ---")
np.random.seed(42) # For reproducibility
X = 2 * np.random.rand(100, 1) # 100 random values (0-2) for Experience
y = 4 + 3 * X + np.random.randn(100, 1) # Salary = 4 + 3*Experience + Noise

print(f"X Shape: {X.shape}")
print(f"y Shape: {y.shape}")


# --- 2. Train/Test Split ---
# We split data into training set (to train model) and test set (to evaluate).

print("\n--- Splitting Data ---")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Training set size: {X_train.shape[0]}")
print(f"Test set size: {X_test.shape[0]}")


# --- 3. Training the Model ---
# We will use Simple Linear Regression.

print("\n--- Training Model ---")
lin_reg = LinearRegression()
lin_reg.fit(X_train, y_train) # Fit the model on training data

print(f"Intercept: {lin_reg.intercept_}")
print(f"Coefficient (Slope): {lin_reg.coef_}")


# --- 4. Making Predictions ---
print("\n--- Making Predictions ---")
y_pred = lin_reg.predict(X_test)
print("First 5 predictions:\n", y_pred[:5])


# --- 5. Evaluation ---
mse = mean_squared_error(y_test, y_pred)
print(f"\nMean Squared Error: {mse}")

# Visualization
plt.scatter(X_test, y_test, color='black', label='Actual Data')
plt.plot(X_test, y_pred, color='blue', linewidth=3, label='Prediction Line')
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Simple Linear Regression")
plt.legend()
plt.show()
