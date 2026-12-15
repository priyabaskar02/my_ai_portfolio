
# AI Generated Code
# Ride-Hailing Trip Analyzer

import pandas as pd

def analyze_trips(df):
    # Calculate fare per km
    df["fare_per_km"] = df["fare"] / df["distance_km"]

    # Calculate average fare per km
    average_fare = df["fare_per_km"].mean()

    # Calculate total trips
    total_trips = len(df)

    # Calculate cancellation rate
    cancellation_rate = (
        df["cancelled"].str.lower() == "yes"
    ).mean() * 100

    print("Total Trips:", total_trips)
    print("Average Fare per KM:", average_fare)
    print("Cancellation Rate:", cancellation_rate, "%")


data = {
    "fare": [100, 200, 300, 500],
    "distance_km": [5, 10, 0, 20],
    "cancelled": ["No", "Yes", "No", "No"]
}

df = pd.DataFrame(data)
analyze_trips(df)
