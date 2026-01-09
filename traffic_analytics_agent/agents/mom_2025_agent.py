import pandas as pd


def mom_2025_agent(df, session, month_rows):
    if "mom_col" not in session:
        return

    prev = None
    for row in month_rows:
        curr = pd.to_numeric(df.iloc[row, session["y2025_col"]], errors="coerce")

        if pd.notna(prev) and prev != 0 and pd.notna(curr):
            df.iloc[row, session["mom_col"]] = round(((curr - prev) / prev) * 100, 2)

        prev = curr
