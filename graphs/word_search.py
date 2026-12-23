board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"]
]

word = "ABCCED"

def exists(board, word):
    ROWS, COLS = len(board), len(board[0])
    visited = set()

    def dfs(row, col, idx):
        if (row < 0 or col < 0 or row >= ROWS or col >= COLS or board[row][col] != word[idx]):
            return False
        else:
            if idx == len(word) - 1:
                return True
            
            visited.add((row, col))
            found = (
                dfs(row + 1, col, idx + 1) or 
                dfs(row, col + 1, idx + 1) or 
                dfs(row - 1, col, idx + 1) or
                dfs(row, col - 1, idx + 1)
            )

            visited.remove((row, col))
            return found

    for row in range(ROWS):
        for col in range(COLS):
            if dfs(row, col, 0):
                return True
    return False

print(exists(board, word))  # True
