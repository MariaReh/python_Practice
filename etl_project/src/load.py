def load(df, output_path):
    print(f"Loading data to {output_path}...")
    df.to_csv(output_path, index=False)