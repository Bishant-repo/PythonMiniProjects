def hanoi_solver(n):
    # Initialize rods
    A = list(range(n, 0, -1))  # [n, ..., 1]
    B = []
    C = []

    states = []

    # Helper to record current state
    def record():
        states.append(f"{A} {B} {C}")

    # Recursive function
    def solve(num, source, auxiliary, target):
        if num == 1:
            target.append(source.pop())
            record()
        else:
            solve(num - 1, source, target, auxiliary)
            target.append(source.pop())
            record()
            solve(num - 1, auxiliary, source, target)

    # Record initial state
    record()

    # Solve the puzzle
    solve(n, A, B, C)

    # Return all states as string
    return "\n".join(states)