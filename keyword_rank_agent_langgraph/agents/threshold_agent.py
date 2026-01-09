from config.settings import RANK_LIMIT


def apply_threshold(rank):
    if isinstance(rank, int) and rank <= RANK_LIMIT:
        return rank
    return "Not Found"
