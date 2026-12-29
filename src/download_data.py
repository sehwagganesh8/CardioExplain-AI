import urllib.request
import zipfile
from pathlib import Path

# Original UCI dataset URL
url = "https://archive.ics.uci.edu/static/public/45/heart+disease.zip"

# Define the data folder
data_folder = Path(__file__).resolve().parent.parent / "data"
data_folder.mkdir(exist_ok=True)

# Define the ZIP file location
zip_path = data_folder / "heart_disease.zip"

# Download the dataset
print("Downloading UCI Heart Disease Dataset...")

urllib.request.urlretrieve(url, zip_path)

print("Dataset downloaded successfully!")

# Four hospital dataset files
required_files = [
    "processed.cleveland.data",
    "processed.hungarian.data",
    "processed.switzerland.data",
    "processed.va.data"
]

# Extract the required files
with zipfile.ZipFile(zip_path, "r") as zip_file:
    for file in required_files:
        zip_file.extract(file, data_folder)
        print(f"Extracted: {file}")

print("All four datasets extracted successfully!")