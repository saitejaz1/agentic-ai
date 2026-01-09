import pandas as pd


def yoy_month_agent(df, session, month_rows):
    if "yoy_col" not in session:
        return

    for row in month_rows:
        v23 = pd.to_numeric(df.iloc[row, session["y2023_col"]], errors="coerce")
        v24 = pd.to_numeric(df.iloc[row, session["y2024_col"]], errors="coerce")

        if pd.notna(v23) and v23 != 0 and pd.notna(v24):
            df.iloc[row, session["yoy_col"]] = round(((v24 - v23) / v23) * 100, 2)
