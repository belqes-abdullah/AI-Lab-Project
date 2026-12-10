import itertools
import math
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt

CityCoords = Dict[int, Tuple[float, float]]


def euclidean_distance(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def calculate_route_cost(route: Tuple[int, ...], coords: CityCoords) -> float:
    cost = 0.0
    n = len(route)
    for i in range(n):
        cost += euclidean_distance(coords[route[i]], coords[route[(i + 1) % n]])
    return cost


def tsp_brute_force(coords: CityCoords) -> Tuple[List[int], float]:
    """Exact optimal solution for small numbers of cities (less than 10 cities)."""
    cities = list(coords.keys())
    start_city = cities[0]
    remaining_cities = cities[1:]
    min_distance = float('inf')
    best_route = None

    for perm in itertools.permutations(remaining_cities):
        current_route = (start_city,) + perm
        current_distance = calculate_route_cost(current_route, coords)

        if current_distance < min_distance:
            min_distance = current_distance
            best_route = current_route

    return list(best_route), min_distance


def tsp_nearest_neighbor(
    coords: CityCoords, start_city: int = 0
) -> Tuple[List[int], float]:
    """Fast approximate solution suitable for larger numbers of cities (such as 20 cities and above)."""
    unvisited = set(coords.keys())
    unvisited.remove(start_city)
    route = [start_city]
    total_cost = 0.0
    current_city = start_city

    while unvisited:
        nearest_city = min(
            unvisited,
            key=lambda city: euclidean_distance(coords[current_city], coords[city])
        )
        total_cost += euclidean_distance(coords[current_city], coords[nearest_city])
        current_city = nearest_city
        route.append(current_city)
        unvisited.remove(current_city)

    total_cost += euclidean_distance(coords[route[-1]], coords[route[0]])
    return route, total_cost


def plot_tsp_route(
    route: List[int],
    coords: CityCoords,
    title: str = "TSP Optimal Route",
    total_dist: float = 0.0
):
    """Function to draw and visualize the cities route and directions graphically."""
    # Close the route by returning to the starting point
    full_route = route + [route[0]]
    x_coords = [coords[city][0] for city in full_route]
    y_coords = [coords[city][1] for city in full_route]
    plt.figure(figsize=(9, 6))

    # Plot the main route line
    plt.plot(
        x_coords, y_coords, color='#2b5c8f',
        linestyle='--', linewidth=1.5, label='Route'
    )

    # Draw arrows to indicate the direction of movement along the route
    for i in range(len(full_route) - 1):
        c1, c2 = full_route[i], full_route[i + 1]
        x1, y1 = coords[c1]
        x2, y2 = coords[c2]
        dx, dy = x2 - x1, y2 - y1
        plt.annotate(
            '', xy=(x1 + dx * 0.55, y1 + dy * 0.55),
            xytext=(x1 + dx * 0.45, y1 + dy * 0.45),
            arrowprops=dict(
                arrowstyle="->", color='#d9534f', lw=2, mutation_scale=15
            )
        )

    # Plot the city points
    plt.scatter(
        [coords[c][0] for c in coords],
        [coords[c][1] for c in coords],
        color='#1b9e77', s=160, zorder=5, label='Cities'
    )

    # Highlight the starting city with a special color
    start_city = route[0]
    plt.scatter(
        coords[start_city][0], coords[start_city][1],
        color='#e7298a', s=200, zorder=6,
        label=f'Start (City {start_city})'
    )

    # Label each city name/number next to its point
    for city, (x, y) in coords.items():
        plt.text(
            x, y + 0.15, f'City {city}', fontsize=11,
            fontweight='bold', ha='center', va='bottom'
        )

    plt.title(f"{title}\nTotal Distance = {total_dist:.2f}", fontsize=13, pad=12)
    plt.xlabel("X Coordinate", fontsize=10)
    plt.ylabel("Y Coordinate", fontsize=10)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(loc='upper right')
    plt.tight_layout()
    plt.show()


# Code execution test
if __name__ == "__main__":
    coords_5 = {
        0: (0, 0),
        1: (2, 2),
        2: (4, 0),
        3: (6, 2),
        4: (8, 0)
    }

    route, dist = tsp_brute_force(coords_5)
    print("Brute Force Solution Results:")
    print(f"Route: {' -> '.join(map(str, route))} -> {route[0]}")
    print(f"Total Distance: {dist:.2f}")

    # Call the plotting function
    plot_tsp_route(
        route, coords_5,
        title="Brute Force TSP Solution",
        total_dist=dist
    )
