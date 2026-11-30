
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Load dataset
df = pd.read_csv("hotel_bookings_cleaned.csv")
print("Dataset Shape:", df.shape)
print("First 5 Rows:")
print(df.head())

# 2. Create charts folder
os.makedirs("charts", exist_ok=True)

# 3. Basic information
print("Dataset Information:")
df.info()
print("Missing Values:")
print(df.isnull().sum())
print("Descriptive Statistics:")
print(df.describe())

# 4. Hotel type distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="hotel")
plt.title("Distribution of Hotel Types")
plt.xlabel("Hotel Type")
plt.ylabel("Number of Bookings")
plt.tight_layout()
plt.savefig("charts/hotel_type.png")
plt.close()

# 5. Cancellation analysis
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="is_canceled")
plt.title("Booking Cancellation Distribution")
plt.xlabel("Cancellation (0 = No, 1 = Yes)")
plt.ylabel("Number of Bookings")
plt.tight_layout()
plt.savefig("charts/cancellation.png")
plt.close()

# 6. Average Daily Rate distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["adr"], bins=50, kde=True)
plt.title("Distribution of Average Daily Rate (ADR)")
plt.xlabel("Average Daily Rate")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/adr_distribution.png")
plt.close()

# 7. Monthly booking trend
if all(col in df.columns for col in
       ["arrival_date_year", "arrival_date_month"]):
    month_order = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]
    df["arrival_date_month"] = pd.Categorical(
        df["arrival_date_month"],
        categories=month_order,
        ordered=True
    )
    monthly = df.groupby(
        ["arrival_date_year", "arrival_date_month"],
        observed=True
    ).size().reset_index(name="bookings")
    monthly["date"] = pd.to_datetime(
        monthly["arrival_date_month"].astype(str) + " " +
        monthly["arrival_date_year"].astype(str),
        format="%B %Y"
    )
    monthly = monthly.sort_values("date")

    plt.figure(figsize=(12, 6))
    sns.lineplot(data=monthly, x="date", y="bookings", marker="o")
    plt.title("Monthly Hotel Booking Trend")
    plt.xlabel("Month and Year")
    plt.ylabel("Number of Bookings")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/monthly_trend.png")
    plt.close()

# 8. ADR vs Lead Time
if "lead_time" in df.columns and "adr" in df.columns:
    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        data=df,
        x="lead_time",
        y="adr",
        alpha=0.3
    )
    plt.title("Lead Time vs Average Daily Rate")
    plt.xlabel("Lead Time (Days)")
    plt.ylabel("Average Daily Rate")
    plt.tight_layout()
    plt.savefig("charts/lead_time_adr.png")
    plt.close()

# 9. Correlation analysis
numeric_df = df.select_dtypes(include="number")
correlation = numeric_df.corr()
plt.figure(figsize=(12, 8))
sns.heatmap(
    correlation,
    cmap="coolwarm",
    annot=False,
    linewidths=0.5
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("charts/correlation_heatmap.png")
plt.close()
print("Correlation with ADR:")
print(correlation["adr"].sort_values(ascending=False))

# 10. Outlier analysis using IQR
if "adr" in df.columns:
    Q1 = df["adr"].quantile(0.25)
    Q3 = df["adr"].quantile(0.75)
    IQR = Q3 - Q1
    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR
    outliers = df[
        (df["adr"] < lower_limit) |
        (df["adr"] > upper_limit)
    ]
    print("ADR Outliers:", len(outliers))
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)

# 11. Save statistical summary
df.describe().to_csv("statistical_summary.csv")

# 12. Save correlation results
correlation.to_csv("correlation_results.csv")
print("EDA Analysis Completed Successfully!")
print("Charts saved inside the charts folder.")
