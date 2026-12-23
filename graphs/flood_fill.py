image = [
    [1, 1, 1],
    [1, 1, 0],
    [1, 0, 1]
]

sr = 1
sc = 1
color = 2

def flood_fill(image, sr, sc, color):
    ROWS, COLS = len(image), len(image[0])
    start_color = image[sr][sc]

    def dfs(row, col):
        if (row < 0 or
            col < 0 or
            row >= ROWS or
            col >= COLS or 
            image[row][col] != start_color
        ):
            return 
        else:
            image[row][col] = color

            dfs(row, col + 1)
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col - 1)

    dfs(sr, sc)
    return image

print(flood_fill(image, sr, sc, color))