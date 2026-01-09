from langchain_ollama import OllamaLLM


def summary_agent(session_name, yoy_total, ytd_total, best_month, worst_month):
    llm = OllamaLLM(model="llama3")

    prompt = f"""
Create a crisp analytical summary.

Session: {session_name}
YoY Total Change (2023→2024): {yoy_total}%
YTD Change (2025 vs 2024): {ytd_total}%
Highest Growth Month: {best_month}
Lowest Growth Month: {worst_month}

Rules:
- No assumptions
- No reasons
- No filler text
"""

    return llm.invoke(prompt).strip()
