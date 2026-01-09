from typing import TypedDict, Any


class RankState(TypedDict):
    keyword: str
    organic_rank_raw: Any
    place_rank_raw: Any
    organic_rank_final: Any
    place_rank_final: Any
