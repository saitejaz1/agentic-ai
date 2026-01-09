from agents.keyword_reader_agent import read_keywords
from agents.organic_rank_agent import get_organic_rank
from agents.place_rank_agent import get_place_rank
from agents.threshold_agent import apply_threshold
from agents.result_writer_agent import write_results


def main():
    # Step 1: Read keywords from Excel
    keywords = read_keywords("data/keywords.xlsx")

    organic_ranks = []
    place_ranks = []

    # Step 2: Process each keyword independently
    for keyword in keywords:
        print(f"Processing keyword: {keyword}")

        # Step 3: Get raw ranks (no business rules here)
        raw_organic_rank = get_organic_rank(keyword)
        raw_place_rank = get_place_rank(keyword)

        # Step 4: Apply threshold rules (≤10 or Not Found)
        final_organic_rank = apply_threshold(raw_organic_rank)
        final_place_rank = apply_threshold(raw_place_rank)

        organic_ranks.append(final_organic_rank)
        place_ranks.append(final_place_rank)

    # Step 5: Write final results to Excel
    write_results(
        keywords=keywords,
        organic_ranks=organic_ranks,
        place_ranks=place_ranks,
        output_path="data/final_rank_report.xlsx"
    )

    print("Rank tracking completed. Output saved to data/final_rank_report.xlsx")


if __name__ == "__main__":
    main()
