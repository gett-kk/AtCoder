board = [input() for _ in range(5)]

counts = []

for row in board:
    counts.append(row.count("."))

for j in range(5):
    counts.append(sum(board[i][j] == "." for i in range(5)))

counts.append(sum(board[i][i] == "." for i in range(5)))
counts.append(sum(board[i][4 - i] == "." for i in range(5)))

print(min(counts))
