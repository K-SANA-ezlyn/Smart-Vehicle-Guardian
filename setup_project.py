import os

folders = [
    "data",
    "dashboard",
    "dashboard/pages",
    "dashboard/assets",
    "simulation",
    "tracking",
    "reports",
    "reports/csv",
    "reports/pdf",
    "outputs",
    "outputs/screenshots",
    "outputs/charts",
    "outputs/maps",
    "outputs/logs",
    "images",
    "docs",
    "arduino_code"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

print("Project Structure Created Successfully!")