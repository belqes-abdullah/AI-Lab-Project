import heapq
from typing import Dict, List, Tuple, Optional

WeightedGraph = Dict[str, Dict[str, float]]


def uniform_cost_search(
    graph: WeightedGraph, start: str, goal: str
) -> Tuple[Optional[List[str]], float]:
    """Find the lowest-cost path between two nodes in a weighted graph."""

    # Priority Queue: (current_cost, current_node, path)
    pq: List[Tuple[float, str, List[str]]] = [(0.0, start, [start])]
    visited_costs: Dict[str, float] = {}

    while pq:
        cost, current, path = heapq.heappop(pq)

        if current == goal:
            return path, cost

        # Ignore the path if we have previously found a lower cost for the same node
        if current in visited_costs and visited_costs[current] <= cost:
            continue

        visited_costs[current] = cost

        for neighbor, weight in graph.get(current, {}).items():
            new_cost = cost + weight
            if neighbor not in visited_costs or new_cost < visited_costs[neighbor]:
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))

    return None, float('inf')


# Code execution test
if __name__ == "__main__":
    weighted_graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'D': 2, 'E': 5},
        'C': {'E': 1},
        'D': {'F': 3},
        'E': {'F': 2},
        'F': {}
    }

    best_path, total_cost = uniform_cost_search(weighted_graph, 'A', 'F')
    print("Lowest cost path:", " -> ".join(best_path) if best_path else "None")
    print(f"Total cost: {total_cost}")


# Note: The PDF also contains the fragment below, but its variables
# (graph, start_node, goal_node) are not defined in the supplied example:
# path, total_cost = uniform_cost_search(graph, start_node, goal_node)
# print("Path:", path)
# print("Total Cost:", total_cost)

    graph = weighted_graph
    start_node = 'A'
    goal_node = 'F'

    path, total_cost = uniform_cost_search(graph, start_node, goal_node)

    print("Path:", path)
    print("Total Cost:", total_cost)
