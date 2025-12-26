# In etl_project/src/extract.py
import pandas as pd

def extract(input_path):
    # This fix ensures it works both locally and inside the Docker container
    df = pd.read_csv(input_path, encoding='cp1252')
    return df