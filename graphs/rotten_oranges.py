grid = [
    [2, 1, 1],
    [1, 1, 0],
    [0, 1, 1]
]

def rotten_oranges(grid):
    ROWS, COLS = len(grid), len(grid[0])
    EMPTY, FRESH, ROTTEN = 0, 1, 2
    fresh_oranges = 0
    queue = []

    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == ROTTEN:
                queue.append((row, col))
            elif grid[row][col] == FRESH:
                fresh_oranges += 1

    if fresh_oranges == 0:
        return 0

    num_minutes = -1
    while queue:
        qlen = len(queue)
        num_minutes += 1

        for _ in range(qlen):
            row, col = queue.pop(0)

            for row, col in [(row, col + 1), (row + 1, col), (row - 1, col), (row, col - 1)]:
                if (0 <= row < ROWS and 0 <= col < COLS and grid[row][col] == FRESH):
                    grid[row][col] = ROTTEN
                    fresh_oranges -= 1
                    queue.append((row, col))

    if fresh_oranges == 0:
        return num_minutes
    else:
        return -1
