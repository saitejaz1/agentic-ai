from langgraph.graph import StateGraph
from graph.graph_state import RankState
from graph.nodes import (
    organic_rank_node,
    place_rank_node,
    threshold_node,
)

graph = StateGraph(RankState)

graph.add_node("organic", organic_rank_node)
graph.add_node("place", place_rank_node)
graph.add_node("threshold", threshold_node)

graph.set_entry_point("organic")

graph.add_edge("organic", "place")
graph.add_edge("place", "threshold")

rank_graph = graph.compile()
