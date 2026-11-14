n = int(input())
a = list(map(int, input().split()))

count = {}
ans = 1

for i in range(n):
    same = count.get(a[i], 0)

    if i > 0 and a[i] != a[i - 1]:
        ans += i - same

    count[a[i]] = same + 1

print(ans)
