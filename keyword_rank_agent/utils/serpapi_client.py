import requests
from config.settings import SERP_API_KEY, LOCATION


def fetch_serp_results(query):
    params = {
        "engine": "google",
        "q": query,
        "location": LOCATION,
        "hl": "en",
        "gl": "in",
        "google_domain": "google.co.in",
        "num": 10,
        "api_key": SERP_API_KEY,
    }

    response = requests.get(
        "https://serpapi.com/search",
        params=params,
        timeout=30
    )
    response.raise_for_status()
    return response.json()
