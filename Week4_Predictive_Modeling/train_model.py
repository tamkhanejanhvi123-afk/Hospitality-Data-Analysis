import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

import numpy as np
import joblib
import os

# 1. Load feature dataset
df = pd.read_csv("data/hotel_demand_features.csv")

# 2. Select input features
features = [
    "year",
    "month",
    "day",
    "day_of_week",
    "weekend",
    "lag_1",
    "lag_7",
    "lag_14",
    "rolling_mean_7"
]

X = df[features]
y = df["booking_count"]

# 3. Chronological train-test split
split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

# 4. Create Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    max_depth=10
)

# 5. Train model
model.fit(X_train, y_train)

# 6. Make predictions
predictions = model.predict(X_test)

# 7. Evaluate model
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("MODEL EVALUATION")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# 8. Save model
os.makedirs("output", exist_ok=True)

joblib.dump(model, "output/hotel_demand_model.pkl")

print("Model trained and saved successfully!")
