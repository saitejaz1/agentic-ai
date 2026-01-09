from utils.serpapi_client import fetch_serp_results
from config.settings import TARGET_PAGE_DOMAIN


def get_organic_rank(keyword: str):
    data = fetch_serp_results(keyword)
    organic_results = data.get("organic_results", [])

    for result in organic_results:
        if not isinstance(result, dict):
            continue

        link = result.get("link", "")
        position = result.get("position")

        if TARGET_PAGE_DOMAIN in link:
            return position

    return None
