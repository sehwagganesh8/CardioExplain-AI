import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Define project paths
base_dir = Path(__file__).resolve().parent.parent

data_path = base_dir / "data" / "heart_disease_cleaned.csv"

results_dir = base_dir / "results" / "eda"
results_dir.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(data_path)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Set visualization style
sns.set_theme(style="whitegrid")

# Create readable labels
df["Disease"] = df["target"].map({
    0: "Absent",
    1: "Present"
})

df["Sex"] = df["sex"].map({
    0: "Female",
    1: "Male"
})

colors = {
    "Absent": "#249D89",
    "Present": "#E45756"
}

# Function to save graphs
def save_graph(filename):
    plt.tight_layout()
    plt.savefig(
        results_dir / filename,
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()
    print(f"Saved: {filename}")


# 1. Heart Disease Distribution
plt.figure(figsize=(8, 5))

ax = sns.countplot(
    data=df,
    x="Disease",
    hue="Disease",
    palette=colors,
    legend=False
)

for container in ax.containers:
    ax.bar_label(container)

plt.title("Heart Disease Distribution")
plt.xlabel("Heart Disease Status")
plt.ylabel("Number of Patients")

save_graph("01_disease_distribution.png")


# 2. Age Distribution
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="age",
    hue="Disease",
    bins=20,
    kde=True,
    palette=colors
)

plt.title("Age Distribution by Heart Disease Status")
plt.xlabel("Age (Years)")
plt.ylabel("Number of Patients")

save_graph("02_age_distribution.png")


# 3. Sex-wise Disease Distribution
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Sex",
    hue="Disease",
    palette=colors
)

plt.title("Heart Disease Distribution by Sex")
plt.xlabel("Recorded Sex")
plt.ylabel("Number of Patients")

save_graph("03_sex_distribution.png")


# 4. Chest Pain Analysis
df["Chest Pain"] = df["cp"].map({
    1: "Typical Angina",
    2: "Atypical Angina",
    3: "Non-anginal Pain",
    4: "Asymptomatic"
})

plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="Chest Pain",
    hue="Disease",
    palette=colors
)

plt.title("Chest Pain Type and Heart Disease")
plt.xlabel("Chest Pain Type")
plt.ylabel("Number of Patients")

save_graph("04_chest_pain_analysis.png")


# 5. Cholesterol Distribution
plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df,
    x="Disease",
    y="chol",
    hue="Disease",
    palette=colors,
    legend=False
)

plt.title("Cholesterol Distribution")
plt.xlabel("Heart Disease Status")
plt.ylabel("Cholesterol (mg/dL)")

save_graph("05_cholesterol_distribution.png")


# 6. Blood Pressure Distribution
plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df,
    x="Disease",
    y="trestbps",
    hue="Disease",
    palette=colors,
    legend=False
)

plt.title("Resting Blood Pressure Distribution")
plt.xlabel("Heart Disease Status")
plt.ylabel("Blood Pressure (mmHg)")

save_graph("06_blood_pressure.png")


# 7. Hospital-wise Distribution
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="hospital",
    hue="Disease",
    palette=colors
)

plt.title("Hospital-wise Heart Disease Distribution")
plt.xlabel("Hospital Source")
plt.ylabel("Number of Patients")

save_graph("07_hospital_distribution.png")


# 8. Correlation Heatmap
numeric_features = [
    "age",
    "trestbps",
    "chol",
    "thalach",
    "oldpeak",
    "target"
]

plt.figure(figsize=(10, 8))

sns.heatmap(
    df[numeric_features].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)

plt.title("Feature Correlation Heatmap")

save_graph("08_correlation_heatmap.png")

print("\nAll 8 graphs generated successfully!")
print("Location:", results_dir)