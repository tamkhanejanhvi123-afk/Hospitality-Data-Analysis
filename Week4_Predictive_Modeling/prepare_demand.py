
import pandas as pd

# 1. Load cleaned hotel booking dataset
df = pd.read_csv("data/hotel_bookings_cleaned.csv")

print("Original Dataset:", df.shape)

# 2. Convert arrival month into month number
month_mapping = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

df["arrival_month_number"] = (
    df["arrival_date_month"].map(month_mapping)
)

# 3. Create a proper arrival date
df["arrival_date"] = pd.to_datetime({
    "year": df["arrival_date_year"],
    "month": df["arrival_month_number"],
    "day": df["arrival_date_day_of_month"]
})

# 4. Select non-cancelled bookings
df = df[df["is_canceled"] == 0].copy()

# 5. Count bookings for each arrival date
daily_demand = (
    df.groupby("arrival_date")
    .size()
    .reset_index(name="booking_count")
)

# 6. Include dates with zero bookings
daily_demand = daily_demand.set_index("arrival_date")

date_range = pd.date_range(
    start=daily_demand.index.min(),
    end=daily_demand.index.max(),
    freq="D"
)

daily_demand = daily_demand.reindex(
    date_range, fill_value=0
)

daily_demand.index.name = "arrival_date"

daily_demand = daily_demand.reset_index()

# 7. Display results
print("DAILY HOTEL DEMAND")

print("First 10 Records:")
print(daily_demand.head(10))

print("Total Days:", len(daily_demand))

print("Total Non-Cancelled Bookings:",
      daily_demand["booking_count"].sum())

print("Average Daily Bookings:",
      round(daily_demand["booking_count"].mean(), 2))

# 8. Save daily demand dataset
daily_demand.to_csv(
    "data/daily_hotel_demand.csv",
    index=False
)

print("Daily demand dataset saved successfully!")
