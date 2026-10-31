n = int(input())
x = list(map(int, input().split()))

for k in range(n):
    l = x[k] - x[0]
    r = x[n - 1] - x[k]

    if n == 1:
        print(0)
        exit()

    ans = float("inf")

    if k > 0:
        temp = x[k] - x[k - 1]
        time = max(l // 2, (r + temp) // 2)
        ans = min(ans, time)

    if k < n - 1:
        temp = x[k + 1] - x[k]
        time = max((l + temp) // 2, r // 2)
        ans = min(ans, time)

    print(ans)
