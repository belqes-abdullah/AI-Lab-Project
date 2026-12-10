
from collections import deque
from typing import Dict, List, Set, Optional
import heapq

Graph = Dict[str, List[str]]


class GraphSearch:

    def __init__(self, graph: Graph):
        self.graph = graph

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
        """Depth-First Search (Iterative using Stack): Prevents recursion overflow at
        large depths."""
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

                # Push neighbors in reverse order to maintain left-to-right
                # exploration.
                for neighbor in reversed(self.graph.get(vertex, [])):
                    if neighbor not in visited:
                        stack.append(neighbor)

        return order

    def dls(self, start: str, goal: str, limit: int):
        """Depth-Limited Search using Recursion."""

        def search(node, depth, current_path):

            # If the goal is found, return the path
            if node == goal:
                return [node]

            # Stop searching when the depth limit is reached
            if depth == 0:
                return None

            # Explore neighbors
            for neighbor in self.graph.get(node, []):

                # Avoid revisiting a node in the current path
                if neighbor in current_path:
                    continue

                result = search(
                    neighbor,
                    depth - 1,
                    current_path | {neighbor}
                )

                if result is not None:
                    return [node] + result

            return None

        return search(start, limit, {start})

    def ids(self, start: str, goal: str):
        """Iterative Deepening Search."""

        for depth in range(len(self.graph)):
            result = self.dls(start, goal, depth)

            if result is not None:
                return result

        return None

    def ucs(self, start: str, goal: str):
        priority_queue = [(0, start)]
        visited = set()
        distances = {start: 0}
        parents = {}

        while priority_queue:

            cost, vertex = heapq.heappop(priority_queue)

            if vertex in visited:
                continue

            visited.add(vertex)

            if vertex == goal:

                path = []
                current = goal

                while current is not None:
                    path.append(current)
                    current = parents.get(current)

                path.reverse()

                return path, cost

            for neighbor, edge_cost in self.graph.get(vertex, []):

                new_cost = cost + edge_cost

                if (
                    neighbor not in distances
                    or new_cost < distances[neighbor]
                ):

                    distances[neighbor] = new_cost
                    parents[neighbor] = vertex

                    heapq.heappush(
                        priority_queue,
                        (new_cost, neighbor)
                    )

        return None, float("inf")

