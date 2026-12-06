import sys

a, b = map(int, input().split())

diff = 2 * a - b

if diff <= 0:
    print(-1)
    sys.exit()

ans = 1
while diff < a:
    diff *= 2
    ans += 1

print(ans)
