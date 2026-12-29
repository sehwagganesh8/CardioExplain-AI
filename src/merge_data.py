import pandas as pd
from pathlib import Path

# Locate the data folder
data_folder = Path(__file__).resolve().parent.parent / "data"

# Define column names
columns = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal",
    "num"
]

# Define hospital datasets
datasets = {
    "Cleveland": "processed.cleveland.data",
    "Hungary": "processed.hungarian.data",
    "Switzerland": "processed.switzerland.data",
    "VA Long Beach": "processed.va.data"
}

# Create an empty list
dataframes = []

# Read each hospital dataset
for hospital, filename in datasets.items():

    file_path = data_folder / filename

    df = pd.read_csv(
        file_path,
        header=None,
        names=columns,
        na_values="?"
    )

    # Add hospital identification
    df["hospital"] = hospital

    dataframes.append(df)

    print(f"{hospital}: {len(df)} records")

# Combine all datasets
combined_data = pd.concat(
    dataframes,
    ignore_index=True
)

# Save combined dataset
output_path = data_folder / "heart_disease_combined.csv"

combined_data.to_csv(output_path, index=False)

print("\nDatasets combined successfully!")

print("Total records:", combined_data.shape[0])
print("Total columns:", combined_data.shape[1])

print("\nFirst five records:")
print(combined_data.head())

print("\nDataset saved at:", output_path)