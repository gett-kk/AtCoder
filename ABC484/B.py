k = int(input())
a = list(map(int, input().split()))

if 9 in a:
    print(min(a))
else:
    print(-1)
