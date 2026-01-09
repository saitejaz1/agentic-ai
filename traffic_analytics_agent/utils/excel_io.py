import pandas as pd


def load_excel(path: str) -> pd.DataFrame:
    return pd.read_excel(path, header=None)


def save_excel(df: pd.DataFrame, path: str):
    df.to_excel(path, index=False, header=False)
