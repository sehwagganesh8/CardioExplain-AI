import pandas as pd
import numpy as np
from pathlib import Path

# Locate data folder
data_folder = Path(__file__).resolve().parent.parent / "data"

# Load combined dataset
df = pd.read_csv(data_folder / "heart_disease_combined.csv")

print("===== BEFORE DATA CLEANING =====")
print("Dataset shape:", df.shape)
print("Duplicate records:", df.duplicated().sum())

print("\nMissing values:")
print(df.isnull().sum())

# Step 1: Remove duplicate records
df = df.drop_duplicates().reset_index(drop=True)

print("\nDuplicates removed successfully!")
print("Remaining records:", len(df))

# Step 2: Replace invalid zero values with NaN
df["chol"] = df["chol"].replace(0, np.nan)
df["trestbps"] = df["trestbps"].replace(0, np.nan)

print("\nInvalid zero values replaced with NaN.")

# Step 3: Remove columns with excessive missing values
columns_to_drop = ["slope", "ca", "thal"]

df = df.drop(columns=columns_to_drop)

print("\nRemoved columns:", columns_to_drop)

# Step 4: Validate original target values
if not df["num"].isin([0, 1, 2, 3, 4]).all():
    raise ValueError("Unexpected or missing target values found.")

# Step 5: Convert target into binary classification
df["target"] = (df["num"] > 0).astype(int)

# Remove original target column
df = df.drop(columns=["num"])

print("\nTarget converted into binary classification.")

# Step 6: Display cleaned dataset information
print("\n===== AFTER DATA CLEANING =====")

print("Dataset shape:", df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nTarget distribution:")
print(df["target"].value_counts())

print("\nHospital distribution:")
print(df["hospital"].value_counts())

print("\nFinal columns:")
print(df.columns.tolist())

# Step 7: Save cleaned dataset
output_path = data_folder / "heart_disease_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Location:", output_path)