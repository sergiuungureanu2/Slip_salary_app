import csv
import os
from datetime import datetime

def generate_employee_summary_csv(manager_email: str, data: list[dict]) -> str:
    filename = f"{manager_email.replace('@', '_at_')}_summary.csv"
    folder = "reports"
    os.makedirs(folder, exist_ok=True)
    filepath = os.path.join(folder, filename)

    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    return filepath
