n, m = map(int, input().split())
s = [tuple(map(int, input().split())) for _ in range(n)]
t = {tuple(map(int, input().split())) for _ in range(m)}

sr, sc = min(s)
tr, tc = min(t)
first = (tr - sr, tc - sc)

sr, sc = max(s)
tr, tc = max(t)
last = (tr - sr, tc - sc)

moves = [first] if first == last else [first, last]
black = {(r + dr, c + dc) for dr, dc in moves for r, c in s}

if black != t:
    print(-1)
else:
    print(len(moves))
    for dr, dc in moves:
        print(dr, dc)
