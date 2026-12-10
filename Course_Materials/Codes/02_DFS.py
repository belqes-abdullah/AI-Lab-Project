from collections import deque
from typing import Dict, List, Set, Optional

Graph = Dict[str, List[str]]


class GraphSearch:
    def __init__(self, graph: Graph):
        self.graph = graph

    # Included as printed in the DFS lab section, which repeats the BFS method.
    def bfs(self, start: str, goal: Optional[str] = None) -> List[str]:
        """Breadth-First Search: Explores level by level evenly."""
        visited: Set[str] = set()
        queue = deque([start])
        order = []

        while queue:
            vertex = queue.popleft()
            if vertex not in visited:
                visited.add(vertex)
                order.append(vertex)
                if goal and vertex == goal:
                    break
                for neighbor in self.graph.get(vertex, []):
                    if neighbor not in visited:
                        queue.append(neighbor)
        return order

    def dfs(self, start: str, goal: Optional[str] = None) -> List[str]:
        """Depth-First Search (Iterative using Stack): Prevents recursion overflow at large depths."""
        visited: Set[str] = set()
        stack = [start]
        order = []

        while stack:
            vertex = stack.pop()
            if vertex not in visited:
                visited.add(vertex)
                order.append(vertex)
                if goal and vertex == goal:
                    break
                # Push neighbors in reverse order to maintain left-to-right (alphabetical) exploration
                for neighbor in reversed(self.graph.get(vertex, [])):
                    if neighbor not in visited:
                        stack.append(neighbor)
        return order


# Example usage
if __name__ == "__main__":
    graph_data = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

    solver = GraphSearch(graph_data)
    print("BFS traversal order:", " -> ".join(solver.bfs('A')))
    print("DFS traversal order:", " -> ".join(solver.dfs('A')))
