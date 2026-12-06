from collections import deque

n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

dist = [[-1] * n for _ in range(n)]
dist[0][0] = 1
queue = deque([(0, 0)])
direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]

while queue:
    r, c = queue.popleft()

    for dr, dc in direction:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n):
            continue
        if dist[nr][nc] != -1:
            continue

        if (r + c) % 2 == 0:
            flag = a[nr][nc] < a[r][c]
        else:
            flag = a[nr][nc] > a[r][c]

        if flag:
            dist[nr][nc] = dist[r][c] + 1
            queue.append((nr, nc))

print(dist[n - 1][n - 1])
