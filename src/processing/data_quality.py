import pandas as pd

def calculate_null_percentage(df):
    return df.isnull().sum(axis=1) / len(df.columns)

def remove_high_null_rows(df, threshold=0.8):
    null_pct = calculate_null_percentage(df)
    return df[null_pct < threshold].copy()

def remove_null_essential_columns(df, essential_columns=("title",)):
    df2=df.copy()
    for c in essential_columns:
        if c in df2.columns:
            df2=df2[df2[c].notna()]
    return df2
