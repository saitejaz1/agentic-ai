import pandas as pd


def yearly_total_agent(df, session, month_col=0):
    """
    Writes total % change into the '% Change' row
    under the correct year column.
    Detection is LIMITED to the current session block.
    """

    total_row = None
    pct_row = None

    # Session boundaries
    start_row = session["start_row"]
    end_row = session["end_row"]

    # Detect Total and % Change ONLY within session
    for r in range(start_row, end_row + 1):
        val = df.iloc[r, month_col]

        if isinstance(val, str):
            v = val.strip().lower()
            if v == "total":
                total_row = r
            elif v == "% change":
                pct_row = r

    # Safety check
    if total_row is None or pct_row is None:
        return

    # Read totals
    t23 = pd.to_numeric(df.iloc[total_row, session["y2023_col"]], errors="coerce")
    t24 = pd.to_numeric(df.iloc[total_row, session["y2024_col"]], errors="coerce")
    t25 = pd.to_numeric(df.iloc[total_row, session["y2025_col"]], errors="coerce")

    # ---- % Change for 2024 ----
    if pd.notna(t23) and t23 != 0 and pd.notna(t24):
        df.iloc[pct_row, session["y2024_col"]] = round(
            ((t24 - t23) / t23) * 100, 2
        )

    # ---- % Change for 2025 (YTD) ----
    if pd.notna(t24) and t24 != 0 and pd.notna(t25):
        df.iloc[pct_row, session["y2025_col"]] = round(
            ((t25 - t24) / t24) * 100, 2
        )
