import warnings
warnings.filterwarnings("ignore")

import matplotlib
matplotlib.use('Agg')  # Prevent TkAgg popup
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
import joblib

# ✅ Read the dataset (tab-separated)
data = pd.read_csv(r"C:\Users\ADMIN\Desktop\codexintern\train.csv", sep="\t")

print(data.head())
print(data.isnull().sum().sort_values(ascending=False).head(10))

# Handle missing values
data = data.dropna(axis=1, thresh=0.5 * len(data))
data = data.fillna(data.median(numeric_only=True))

# Select numerical features (adjust names if needed)
features = ['Area', 'Bedrooms', 'Bathrooms', 'Floors', 'YearBuilt']
X = data[features]
y = data['Price']

# Correlation heatmap
plt.figure(figsize=(8,5))
sns.heatmap(data[features + ['Price']].corr(), annot=True, cmap='coolwarm')
plt.title("Feature Correlation Heatmap")
plt.savefig("heatmap.png")

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Evaluate
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print(f"R² Score: {r2:.2f}")
print(f"RMSE: {rmse:.2f}")

# Plot actual vs predicted
plt.figure(figsize=(6,6))
plt.scatter(y_test, y_pred, color='blue')
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted House Prices")
plt.savefig("actual_vs_predicted.png")

# Save model
joblib.dump(model, 'house_price_model.pkl')
model = joblib.load('house_price_model.pkl')
