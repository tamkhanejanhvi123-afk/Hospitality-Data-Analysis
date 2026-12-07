import pandas as pd

# Load daily demand dataset
df = pd.read_csv("data/daily_hotel_demand.csv")

# Convert date
df["arrival_date"] = pd.to_datetime(df["arrival_date"])

# Sort by date
df = df.sort_values("arrival_date").reset_index(drop=True)

# Calendar features
df["year"] = df["arrival_date"].dt.year
df["month"] = df["arrival_date"].dt.month
df["day"] = df["arrival_date"].dt.day
df["day_of_week"] = df["arrival_date"].dt.dayofweek

# Weekend feature
df["weekend"] = (
    df["day_of_week"] >= 5
).astype(int)

# Historical demand features
df["lag_1"] = df["booking_count"].shift(1)
df["lag_7"] = df["booking_count"].shift(7)
df["lag_14"] = df["booking_count"].shift(14)

# Rolling average using previous 7 days only
df["rolling_mean_7"] = (
    df["booking_count"]
    .shift(1)
    .rolling(window=7)
    .mean()
)

# Remove rows with missing historical features
df = df.dropna().reset_index(drop=True)

# Save feature dataset
df.to_csv(
    "data/hotel_demand_features.csv",
    index=False
)

# Display results
print("FEATURE ENGINEERING")

print("Dataset Shape:")
print(df.shape)

print("Feature Columns:")
print(df.columns.tolist())

print("First 5 Records:")
print(df.head())

print("Feature engineering completed!")
print("Dataset saved successfully!")
