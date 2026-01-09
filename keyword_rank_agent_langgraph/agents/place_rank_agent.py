from utils.serpapi_client import fetch_serp_results
from config.settings import BUSINESS_NAME


def get_place_rank(keyword: str):
    data = fetch_serp_results(keyword)
    local_results = data.get("local_results", [])

    if not isinstance(local_results, list):
        return None

    for place in local_results:
        if not isinstance(place, dict):
            continue

        title = place.get("title", "")
        position = place.get("position")

        if BUSINESS_NAME.lower() in title.lower():
            return position

    return None
