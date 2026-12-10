from typing import List, Tuple


# First implementation: recursive function
def tower_of_hanoi(n, source, target, auxiliary, moves):
    if n == 1:
        moves.append((source, target))
        return
    tower_of_hanoi(n - 1, source, auxiliary, target, moves)
    moves.append((source, target))
    tower_of_hanoi(n - 1, auxiliary, target, source, moves)


def solve_tower_of_hanoi(n):
    moves = []
    tower_of_hanoi(n, 'A', 'C', 'B', moves)
    return moves


# Example usage
if __name__ == "__main__":
    num_disks = 3  # You can change this number
    moves = solve_tower_of_hanoi(num_disks)

    print(f'Tower of Hanoi with {num_disks} disks:')
    for move in moves:
        print(f'Move disk from {move[0]} to {move[1]}')


# Second implementation from the lab sheet: class-based version
class TowerOfHanoi:
    def __init__(self, num_disks: int):
        self.num_disks = num_disks
        self.pegs = {
            'A': list(range(num_disks, 0, -1)),
            'B': [],
            'C': []
        }
        self.moves: List[Tuple[str, str]] = []

    def solve(self):
        print("Initial state of the pegs:")
        self._display()
        self._solve_recursive(self.num_disks, 'A', 'C', 'B')
        print(f"\nSolution completed successfully in {len(self.moves)} moves!")

    def _solve_recursive(self, n: int, source: str, target: str, auxiliary: str):
        if n == 1:
            self._move_disk(source, target)
            return
        self._solve_recursive(n - 1, source, auxiliary, target)
        self._move_disk(source, target)
        self._solve_recursive(n - 1, auxiliary, target, source)

    def _move_disk(self, src: str, dst: str):
        disk = self.pegs[src].pop()
        self.pegs[dst].append(disk)
        self.moves.append((src, dst))
        print(f"Move disk [{disk}] from peg {src} to peg {dst}:")
        self._display()

    def _display(self):
        for peg in ['A', 'B', 'C']:
            print(f"Peg {peg}: {self.pegs[peg]}")
        print("-" * 30)


# Test the class-based version
if __name__ == "__main__":
    hanoi = TowerOfHanoi(num_disks=3)
    hanoi.solve()
