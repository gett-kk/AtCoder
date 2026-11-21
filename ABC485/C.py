n = int(input())
c = list(map(int, input().split()))

inf = n + 1
ans = [inf] * n

d = inf
for i in range(1, n):
    if c[i] != c[i - 1]:
        d = 1
    else:
        d = min(d + 1, inf)
    ans[i] = d

d = inf
for i in range(n - 2, -1, -1):
    if c[i] != c[i + 1]:
        d = 1
    else:
        d = min(d + 1, inf)
    ans[i] = min(ans[i], d)

print(*ans)
