def transform(df):
    print("Transforming data...")
    df['Cleaned_Column'] = df['Column B'].fillna(0)  
    return df