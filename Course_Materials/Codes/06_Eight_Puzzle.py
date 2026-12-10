import heapq
from typing import List, Tuple, Optional


# The target goal state to reach
GOAL_STATE = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)


class PuzzleNode:
    def __init__(
        self,
        board: Tuple[Tuple[int, ...], ...],
        moves: int = 0,
        previous: Optional['PuzzleNode'] = None
    ):
        self.board = board
        self.moves = moves
        self.previous = previous
        self.blank_pos = self._find_blank()
        self.cost = self.moves + self._heuristic()

    def _find_blank(self) -> Tuple[int, int]:
        for r in range(3):
            for c in range(3):
                if self.board[r][c] == 0:
                    return r, c
        raise ValueError("The board does not contain an empty space (0)")

    def _heuristic(self) -> int:
        """Calculate the Manhattan Distance accurately."""
        distance = 0
        for r in range(3):
            for c in range(3):
                val = self.board[r][c]
                if val != 0:
                    target_r, target_c = divmod(val - 1, 3)
                    distance += abs(target_r - r) + abs(target_c - c)
        return distance

    def get_neighbors(self) -> List['PuzzleNode']:
        neighbors = []
        r, c = self.blank_pos

        # Possible movements: down, up, right, left
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                # Convert board to list to swap the blank space position
                new_board = [list(row) for row in self.board]
                new_board[r][c], new_board[nr][nc] = new_board[nr][nc], new_board[r][c]
                immutable_board = tuple(tuple(row) for row in new_board)
                neighbors.append(PuzzleNode(immutable_board, self.moves + 1, self))

        return neighbors

    def is_goal(self) -> bool:
        return self.board == GOAL_STATE

    def __lt__(self, other: 'PuzzleNode') -> bool:
        return self.cost < other.cost


def a_star_solver(
    initial_board: Tuple[Tuple[int, ...], ...]
) -> Optional[List[Tuple[Tuple[int, ...], ...]]]:
    start_node = PuzzleNode(initial_board)
    if start_node.is_goal():
        return [start_node.board]

    open_set: List[PuzzleNode] = []
    heapq.heappush(open_set, start_node)
    closed_set = set()

    while open_set:
        current = heapq.heappop(open_set)

        if current.is_goal():
            # Reconstruct the path
            path = []
            while current:
                path.append(current.board)
                current = current.previous
            return path[::-1]

        closed_set.add(current.board)

        for neighbor in current.get_neighbors():
            if neighbor.board in closed_set:
                continue
            heapq.heappush(open_set, neighbor)

    return None


def print_board(board: Tuple[Tuple[int, ...], ...]):
    for row in board:
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print("-" * 7)


# Code execution test
if __name__ == "__main__":
    initial = (
        (1, 2, 3),
        (6, 0, 4),
        (8, 5, 7)
    )

    solution = a_star_solver(initial)
    if solution:
        print(f"Solution found in {len(solution) - 1} steps:\n")
        for step_idx, step in enumerate(solution):
            print(f"Step {step_idx}:")
            print_board(step)
    else:
        print("No solution found for this state.")
