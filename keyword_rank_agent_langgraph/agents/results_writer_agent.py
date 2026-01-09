import pandas as pd


def write_results(keywords, organic_ranks, place_ranks, output_path):
    df = pd.DataFrame({
        "Keyword": keywords,
        "Google Organic Rank": organic_ranks,
        "Google Place Rank": place_ranks,
    })

    df.to_excel(output_path, index=False)
