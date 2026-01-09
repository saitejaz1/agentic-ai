from agents.keyword_reader_agent import read_keywords
from graph.rank_graph import rank_graph
from agents.results_writer_agent import write_results


def main():
    keywords = read_keywords("data/keywords.xlsx")

    organic_ranks = []
    place_ranks = []

    for keyword in keywords:
        print(f"Processing keyword: {keyword}")

        state = {
            "keyword": keyword,
            "organic_rank_raw": None,
            "place_rank_raw": None,
            "organic_rank_final": None,
            "place_rank_final": None,
        }

        final_state = rank_graph.invoke(state)

        organic_ranks.append(final_state["organic_rank_final"])
        place_ranks.append(final_state["place_rank_final"])

    write_results(
        keywords,
        organic_ranks,
        place_ranks,
        "data/final_rank_report.xlsx",
    )

    print("LangGraph rank tracking completed.")


if __name__ == "__main__":
    main()
