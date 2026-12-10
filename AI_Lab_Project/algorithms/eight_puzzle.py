
import heapq

GOAL_STATE = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)


class PuzzleNode:
    def __init__(self, board, moves=0, previous=None):
        self.board = board
        self.moves = moves
        self.previous = previous
        self.blank_pos = self._find_blank()
        self.cost = self.moves + self._heuristic()

    def _find_blank(self):
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return i, j

    def _heuristic(self):
        distance = 0

        for i in range(3):
            for j in range(3):
                value = self.board[i][j]

                if value != 0:
                    goal_i = (value - 1) // 3
                    goal_j = (value - 1) % 3

                    distance += abs(i - goal_i) + abs(j - goal_j)

        return distance

    def get_neighbors(self):
        neighbors = []
        row, col = self.blank_pos

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc

            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_board = [list(r) for r in self.board]

                new_board[row][col], new_board[new_row][new_col] = (
                    new_board[new_row][new_col],
                    new_board[row][col]
                )

                neighbors.append(
                    PuzzleNode(
                        tuple(tuple(r) for r in new_board),
                        self.moves + 1,
                        self
                    )
                )

        return neighbors

    def is_goal(self):
        return self.board == GOAL_STATE

    def __lt__(self, other):
        return self.cost < other.cost


def a_star_solver(initial_board):
    start_node = PuzzleNode(initial_board)

    priority_queue = []
    heapq.heappush(priority_queue, start_node)

    visited = set()

    while priority_queue:
        current_node = heapq.heappop(priority_queue)

        if current_node.is_goal():
            path = []

            while current_node:
                path.append(current_node.board)
                current_node = current_node.previous

            return path[::-1]

        if current_node.board in visited:
            continue

        visited.add(current_node.board)

        for neighbor in current_node.get_neighbors():
            if neighbor.board not in visited:
                heapq.heappush(priority_queue, neighbor)

    return None


def print_board(board):
    for row in board:
        print(" ".join("_" if x == 0 else str(x) for x in row))
    print()
