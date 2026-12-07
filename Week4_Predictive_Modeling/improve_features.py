import pandas as pd

# Load daily demand data
df = pd.read_csv("data/daily_hotel_demand.csv")

df["arrival_date"] = pd.to_datetime(df["arrival_date"])

df = df.sort_values("arrival_date").reset_index(drop=True)

# Calendar features
df["year"] = df["arrival_date"].dt.year
df["month"] = df["arrival_date"].dt.month
df["day"] = df["arrival_date"].dt.day
df["day_of_week"] = df["arrival_date"].dt.dayofweek

df["weekend"] = (
    df["day_of_week"] >= 5
).astype(int)

# Historical demand
df["lag_1"] = df["booking_count"].shift(1)
df["lag_7"] = df["booking_count"].shift(7)
df["lag_14"] = df["booking_count"].shift(14)

# Rolling averages using past observations
df["rolling_mean_7"] = (
    df["booking_count"].shift(1)
    .rolling(7).mean()
)

df["rolling_mean_28"] = (
    df["booking_count"].shift(1)
    .rolling(28).mean()
)

# Remove missing values
df = df.dropna().reset_index(drop=True)

# Save improved features
df.to_csv(
    "data/hotel_demand_features_v2.csv",
    index=False
)

print("Improved feature dataset created!")
print("Dataset Shape:", df.shape)
print("New Feature Columns:")
print(df.columns.tolist())
print("First 5 Records:")
print(df.head())

