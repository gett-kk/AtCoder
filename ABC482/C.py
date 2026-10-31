from bisect import bisect_left, bisect_right

h, w, n, q = map(int, input().split())

rows = []
cols = []

for _ in range(n):
    r, c = map(int, input().split())
    rows.append(r)
    cols.append(c)

rows.sort()
cols.sort()

for _ in range(q):
    t, x, y = map(int, input().split())
    if t == 1:
        pos = rows
    else:
        pos = cols

    ans = bisect_right(pos, y) - bisect_left(pos, x)
    print(ans)
