import pandas as pd
import matplotlib.pyplot as plt

# Load daily demand dataset
df = pd.read_csv("data/daily_hotel_demand.csv")

# Convert date column
df["arrival_date"] = pd.to_datetime(df["arrival_date"])

# 1. Daily demand trend
plt.figure(figsize=(12, 5))
plt.plot(
    df["arrival_date"],
    df["booking_count"]
)
plt.title("Daily Hotel Booking Demand")
plt.xlabel("Arrival Date")
plt.ylabel("Number of Bookings")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/daily_demand_trend.png")
plt.show()

# 2. Monthly average demand
df["month"] = df["arrival_date"].dt.month_name()

monthly = (
    df.groupby("month")["booking_count"]
    .mean()
)

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly = monthly.reindex(month_order)

plt.figure(figsize=(11, 5))
monthly.plot(kind="bar")
plt.title("Average Hotel Demand by Month")
plt.xlabel("Month")
plt.ylabel("Average Daily Bookings")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/monthly_demand.png")
plt.show()

print("Visualizations created successfully!")
print("Monthly Average Demand:")
print(monthly)
