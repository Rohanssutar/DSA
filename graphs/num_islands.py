grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "1"],
    ["0", "0", "1", "0", "1"],
    ["0", "0", "0", "1", "1"]
]

def num_islands(grid):
    ROWS, COLS = len(grid), len(grid[0])

    def dfs(row, col):
        if (row < 0 or
            col < 0 or
            row >= ROWS or
            col >= COLS or 
            grid[row][col] != '1'):
            return 
        else:
            # marked visited
            grid[row][col] = '0'
            
            dfs(row, col + 1)
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col - 1)

    islands = 0

    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == '1':
                islands += 1
                dfs(row, col)

    return islands

print(num_islands(grid))
