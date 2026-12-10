def depth_limited_search(graph, node, goal, depth):
    if depth == 0 and node == goal:
        return [node]
    elif depth > 0:
        for neighbor in graph[node]:
            result = depth_limited_search(graph, neighbor, goal, depth - 1)
            if result is not None:
                return [node] + result
    return None


def iterative_deepening_search(graph, start, goal):
    depth = 0
    while True:
        print(f"Searching at depth: {depth}")
        result = depth_limited_search(graph, start, goal, depth)
        if result is not None:
            return result
        depth += 1


# Example usage
if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': [],
        'F': []
    }

    start_node = 'A'
    goal_node = 'F'

    path = iterative_deepening_search(graph, start_node, goal_node)
    print("Path:", path)
