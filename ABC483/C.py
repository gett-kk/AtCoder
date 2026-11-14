n, m = map(int, input().split())
cnt = [0] * n
second = [[] for _ in range(n)]

for _ in range(m):
    a, v = map(int, input().split())
    a -= 1
    v -= 1
    cnt[a] += 1
    second[a].append(v)

rank = sorted(range(n), key=lambda x: (-cnt[x], x))

for k in range(n):
    ans = rank[0]

    if ans == k:
        ans = rank[1]

    for v in second[k]:
        cnt[v] += 1
        if cnt[v] > cnt[ans] or (cnt[v] == cnt[ans] and v < ans):
            ans = v

    print(ans + 1)

    for v in second[k]:
        cnt[v] -= 1
