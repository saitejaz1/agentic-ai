import pandas as pd


def read_keywords(excel_path):
    df = pd.read_excel(excel_path)

    # Use first column, skip header automatically
    keywords = df.iloc[:, 0].dropna().astype(str).tolist()

    return keywords
