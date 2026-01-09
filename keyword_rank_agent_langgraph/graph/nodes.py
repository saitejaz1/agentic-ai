from agents.organic_rank_agent import get_organic_rank
from agents.place_rank_agent import get_place_rank
from agents.threshold_agent import apply_threshold


def organic_rank_node(state):
    state["organic_rank_raw"] = get_organic_rank(state["keyword"])
    return state


def place_rank_node(state):
    state["place_rank_raw"] = get_place_rank(state["keyword"])
    return state


def threshold_node(state):
    state["organic_rank_final"] = apply_threshold(state["organic_rank_raw"])
    state["place_rank_final"] = apply_threshold(state["place_rank_raw"])
    return state
