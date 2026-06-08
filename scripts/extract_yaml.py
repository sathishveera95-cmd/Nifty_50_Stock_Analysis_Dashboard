import os
import yaml
import pandas as pd

root_folder = "data/raw_yaml"

all_records = []

for month_folder in os.listdir(root_folder):

    month_path = os.path.join(root_folder, month_folder)

    if os.path.isdir(month_path):

        for file in os.listdir(month_path):

            if file.endswith(".yaml"):

                file_path = os.path.join(month_path, file)

                with open(file_path, "r") as f:
                    data = yaml.safe_load(f)

                    all_records.extend(data)

df = pd.DataFrame(all_records)

print(df.head())

df.to_csv("data/master_stock_data.csv", index=False)

print("Data Extraction Completed")
print("Total Records:", len(df))