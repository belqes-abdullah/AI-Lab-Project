
def tower_of_hanoi(n, source, auxiliary, destination):
    moves = []

    def solve(disks, start, helper, end):
        if disks == 1:
            moves.append((start, end))
            return

        solve(disks - 1, start, end, helper)
        moves.append((start, end))
        solve(disks - 1, helper, start, end)

    solve(n, source, auxiliary, destination)
    return moves
