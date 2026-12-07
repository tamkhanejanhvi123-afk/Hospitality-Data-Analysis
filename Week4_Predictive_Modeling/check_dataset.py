
import pandas as pd
import os

# Dataset location
file_path = "data/hotel_bookings_cleaned.csv"

# Check whether file exists
if os.path.exists(file_path):

    # Load dataset
    df = pd.read_csv(file_path)

    print("DATASET INFORMATION")

    # Display dataset size
    print("Dataset Shape:")
    print(df.shape)

    # Display column names
    print("Column Names:")
    print(df.columns.tolist())

    # Display first 5 rows
    print("First 5 Rows:")
    print(df.head())

    # Check missing values
    print("Missing Values:")
    print(df.isnull().sum())

    # Dataset information
    print("Dataset Information:")
    print(df.info())

else:
    print("Dataset file not found. Please check the file location.")

