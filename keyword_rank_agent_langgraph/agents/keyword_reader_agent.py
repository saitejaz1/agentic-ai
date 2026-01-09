import pandas as pd


def read_keywords(excel_path: str):
    df = pd.read_excel(excel_path)
    keywords = df.iloc[:, 0].dropna().astype(str).tolist()
    return keywords
