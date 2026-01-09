from config.settings import RANK_LIMIT


def apply_threshold(rank):
    """
    Applies ranking threshold logic.
    If rank is within limit, return rank.
    Otherwise, return 'Not Found'.
    """

    if isinstance(rank, int) and rank <= RANK_LIMIT:
        return rank

    return "Not Found"
