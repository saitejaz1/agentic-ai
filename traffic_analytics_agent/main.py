import pandas as pd

from utils.excel_io import load_excel, save_excel
from agents.session_detector_agent import detect_sessions
from agents.yoy_month_agent import yoy_month_agent
from agents.mom_2025_agent import mom_2025_agent
from agents.yearly_total_agent import yearly_total_agent
from agents.summary_agent import summary_agent


INPUT_EXCEL = "data/traffic.xlsx"
OUTPUT_EXCEL = "data/traffic_output.xlsx"


def main():
    df = load_excel(INPUT_EXCEL)

    sessions = detect_sessions(df)

    summary_rows = []

    for s in sessions:
        # ---- Calculations ----
        yoy_month_agent(df, s, s["month_rows"])
        mom_2025_agent(df, s, s["month_rows"])
        yearly_total_agent(df, s, month_col=0)

        # ---- Prepare summary inputs ----
        if "yoy_col" in s:
            yoy_series = df.iloc[s["month_rows"], s["yoy_col"]].dropna()
        else:
            yoy_series = pd.Series(dtype=float)

        if not yoy_series.empty:
            best_row = yoy_series.idxmax()
            worst_row = yoy_series.idxmin()
            best_month = df.iloc[best_row, 0]   # Month column = 0
            worst_month = df.iloc[worst_row, 0]
        else:
            best_month = "N/A"
            worst_month = "N/A"

        if isinstance(s.get("pct_row"), int):
            yoy_total = df.iloc[s["pct_row"], s["y2024_col"]]
            ytd_total = df.iloc[s["pct_row"], s["y2025_col"]]
        else:
            yoy_total = "N/A"
            ytd_total = "N/A"

        # ---- DETAILED SUMMARY ----
        summary_text = summary_agent(
            session_name=s["name"],
            yoy_total=yoy_total,
            ytd_total=ytd_total,
            best_month=best_month,
            worst_month=worst_month,
        )

        summary_rows.append({
            "Session Name": s["name"],
            "Summary": summary_text
        })

    # ================= APPEND SUMMARY TABLE =================
    summary_df = pd.DataFrame(summary_rows)

    # Blank spacer rows
    spacer = pd.DataFrame([["", ""]], columns=summary_df.columns)

    df_final = pd.concat(
        [df, spacer, summary_df],
        ignore_index=True
    )

    save_excel(df_final, OUTPUT_EXCEL)
    print("✅ Final output saved with separate summary table")


if __name__ == "__main__":
    main()
