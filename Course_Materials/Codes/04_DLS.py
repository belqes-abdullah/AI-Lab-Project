def depth_limited_search(graph, node, goal, depth):
    # Base case: if the current node is the goal
    if node == goal:
        return [node]

    # If the depth limit is reached, return None
    if depth == 0:
        return None

    # Explore neighbors
    for neighbor in graph[node]:
        result = depth_limited_search(graph, neighbor, goal, depth - 1)
        if result is not None:
            return [node] + result #Return the path including the current node

    return None  # Return None if the goal is not found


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
    depth_limit = 2

    path = depth_limited_search(graph, start_node, goal_node, depth_limit)
    print("Path:", path)
