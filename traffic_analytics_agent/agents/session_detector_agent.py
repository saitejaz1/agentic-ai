import pandas as pd


def detect_sessions(df):
    """
    Detect each session with its own column block.
    Row labels (Month, Total, % Change) are in column 0.
    """
    header = df.iloc[0]
    sessions = []

    MONTH_COL = 0
    col_idx = 0

    while col_idx < df.shape[1]:
        col_name = header[col_idx]

        if not isinstance(col_name, str) or "Year-2023" not in col_name:
            col_idx += 1
            continue

        session_name = col_name.replace("Year-2023", "").strip()

        # column mapping
        y2023 = col_idx
        y2024 = col_idx + 1
        y2025 = col_idx + 2
        yoy = col_idx + 3
        mom = col_idx + 4

        total_row = None
        pct_row = None
        month_rows = []

        for r in range(1, df.shape[0]):
            label = df.iloc[r, MONTH_COL]

            if isinstance(label, str):
                l = label.strip().lower()
                if l == "total":
                    total_row = r
                elif l == "% change":
                    pct_row = r
            else:
                val = df.iloc[r, y2023]
                if pd.notna(val):
                    month_rows.append(r)

        # ---- SESSION BOUNDARIES ----
        if month_rows:
            start_row = min(month_rows)
            end_row = max(month_rows)
            if total_row is not None:
                end_row = max(end_row, total_row)
            if pct_row is not None:
                end_row = max(end_row, pct_row)
        else:
            start_row = None
            end_row = None

        sessions.append({
            "name": session_name,
            "y2023_col": y2023,
            "y2024_col": y2024,
            "y2025_col": y2025,
            "yoy_col": yoy,
            "mom_col": mom,
            "month_rows": month_rows,
            "total_row": total_row,
            "pct_row": pct_row,
            "start_row": start_row,
            "end_row": end_row,
        })

        col_idx += 5  # move to next session block

    return sessions
