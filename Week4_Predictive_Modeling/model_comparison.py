import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from joblib import load

# Load dataset
df = pd.read_csv("data/hotel_demand_features.csv")

features = [
    "year", "month", "day", "day_of_week",
    "weekend", "lag_1", "lag_7",
    "lag_14", "rolling_mean_7"
]

X = df[features]
y = df["booking_count"]

# Same chronological split
split_index = int(len(df) * 0.80)

test = df.iloc[split_index:].copy()

y_test = y.iloc[split_index:]

# Load trained Random Forest
model = load("output/hotel_demand_model.pkl")

# Generate predictions
test["Random_Forest"] = model.predict(
    X.iloc[split_index:]
)

# Baseline predictions
test["Previous_Day"] = test["lag_1"]
test["Previous_Week"] = test["lag_7"]
test["Seven_Day_Average"] = test["rolling_mean_7"]

# Evaluation function
def evaluate(actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    r2 = r2_score(actual, predicted)

    return round(mae, 2), round(rmse, 2), round(r2, 4)

# Compare models
methods = [
    "Random_Forest",
    "Previous_Day",
    "Previous_Week",
    "Seven_Day_Average"
]

print("MODEL COMPARISON")

for method in methods:
    mae, rmse, r2 = evaluate(
        y_test, test[method]
    )

    print(f"{method}")
    print("MAE:", mae)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

# Save predictions
test["Actual_Bookings"] = y_test.values

test[[
    "arrival_date",
    "Actual_Bookings",
    "Random_Forest",
    "Previous_Day",
    "Previous_Week",
    "Seven_Day_Average"
]].to_csv("output/model_predictions.csv", index=False)

# Plot actual vs predicted
plt.figure(figsize=(13, 6))

plt.plot(
    test["arrival_date"],
    test["Actual_Bookings"],
    label="Actual Bookings"
)

plt.plot(
    test["arrival_date"],
    test["Random_Forest"],
    label="Random Forest Predictions"
)

plt.title("Actual vs Predicted Hotel Demand")
plt.xlabel("Arrival Date")
plt.ylabel("Number of Bookings")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("output/actual_vs_predicted.png")
plt.show()

print("Comparison completed successfully!")
