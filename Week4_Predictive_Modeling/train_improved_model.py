import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

import joblib
import os

# Load improved dataset
df = pd.read_csv("data/hotel_demand_features_v2.csv")

# Features
features = [
    "year",
    "month",
    "day",
    "day_of_week",
    "weekend",
    "lag_1",
    "lag_7",
    "lag_14",
    "rolling_mean_7",
    "rolling_mean_28"
]

X = df[features]
y = df["booking_count"]

# Chronological split
split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

# Train improved Random Forest
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=8,
    min_samples_leaf=3,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("IMPROVED MODEL RESULTS")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Save model
os.makedirs("output", exist_ok=True)

joblib.dump(
    model,
    "output/improved_hotel_demand_model.pkl"
)

# Save predictions
results = pd.DataFrame({
    "Actual_Bookings": y_test.values,
    "Predicted_Bookings": predictions
})

results.to_csv(
    "output/improved_predictions.csv",
    index=False
)

# Visualization
plt.figure(figsize=(12, 5))

plt.plot(
    y_test.values,
    label="Actual Bookings"
)

plt.plot(
    predictions,
    label="Improved Predictions"
)

plt.title("Improved Model: Actual vs Predicted Demand")
plt.xlabel("Test Record")
plt.ylabel("Number of Bookings")
plt.legend()
plt.tight_layout()

plt.savefig("output/improved_actual_vs_predicted.png")
plt.show()

print("Improved model saved successfully!")
