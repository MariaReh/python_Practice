import json
import pandas as pd
from src.extract import extract
from src.transform import transform
from src.load import load

# Load config
with open("etl_project/config/settings.json") as f:
    config = json.load(f)

input_path = config["input_path"]
output_path = config["output_path"]

# Run ETL Pipeline
df = extract(input_path)
df_transformed = transform(df)
load(df_transformed, output_path)

print("ETL pipeline completed successfully!")
