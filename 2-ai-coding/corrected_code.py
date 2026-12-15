
# Corrected Code
# Ride-Hailing Trip Analyzer

import pandas as pd

def analyze_trips(df):

    df = df.copy()

    # Convert numerical columns
    df["fare"] = pd.to_numeric(df["fare"], errors="coerce")
    df["distance_km"] = pd.to_numeric(
        df["distance_km"], errors="coerce"
    )

    # Identify invalid and zero-distance trips
    zero_distance = df["distance_km"].eq(0)
    invalid_rows = df["fare"].isna() | df["distance_km"].isna()

    # Calculate fare per km only for valid distances
    valid = df.loc[~zero_distance & ~invalid_rows].copy()
    valid["fare_per_km"] = (
        valid["fare"] / valid["distance_km"]
    )

    # Find median fare per km
    median_value = valid["fare_per_km"].median()

    # Identify outliers
    outliers = valid["fare_per_km"] > (3 * median_value)

    # Count excluded trips
    excluded = int(zero_distance.sum() + invalid_rows.sum() + outliers.sum())

    # Keep valid trips
    clean_df = valid.loc[~outliers].copy()

    # Calculate statistics
    total_trips = len(clean_df)
    average_fare = clean_df["fare"].mean()

    cancellation_rate = (
        clean_df["cancelled"].astype(str).str.lower().eq("yes").mean()
        * 100 if total_trips else 0
    )

    print("Total Valid Trips:", total_trips)
    print("Excluded Trips:", excluded)
    print("Average Fare:", average_fare)
    print("Cancellation Rate:", cancellation_rate, "%")


data = {
    "fare": [100, 200, 300, 500],
    "distance_km": [5, 10, 0, 20],
    "cancelled": ["No", "Yes", "No", "No"]
}

df = pd.DataFrame(data)
analyze_trips(df)
