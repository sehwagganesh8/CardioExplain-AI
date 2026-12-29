import pandas as pd
from pathlib import Path

# Load the combined dataset
data_folder = Path(__file__).resolve().parent.parent / "data"

df = pd.read_csv(data_folder / "heart_disease_combined.csv")

# 1. Dataset shape
print("\n===== DATASET SHAPE =====")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# 2. First five records
print("\n===== FIRST FIVE RECORDS =====")
print(df.head())

# 3. Dataset information
print("\n===== DATASET INFORMATION =====")
df.info()

# 4. Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 5. Missing value percentage
print("\n===== MISSING VALUE PERCENTAGE =====")
print((df.isnull().mean() * 100).round(2))

# 6. Duplicate records
print("\n===== DUPLICATE RECORDS =====")
print("Total duplicates:", df.duplicated().sum())

# 7. Statistical summary
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe().T)

# 8. Hospital distribution
print("\n===== HOSPITAL DISTRIBUTION =====")
print(df["hospital"].value_counts())

# 9. Target variable distribution
print("\n===== TARGET DISTRIBUTION =====")
print(df["num"].value_counts().sort_index())

# 10. Invalid zero values
print("\n===== ZERO VALUE ANALYSIS =====")
print("Zero cholesterol:", (df["chol"] == 0).sum())
print("Zero blood pressure:", (df["trestbps"] == 0).sum())

print("\nDataset analysis completed successfully!")