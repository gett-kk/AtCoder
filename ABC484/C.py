import sys

n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

if a == b:
    print("Yes")
    sys.exit()

left = 0
right = 0

for i in range(n):
    if a[i] != b[i]:
        left = i
        break

for i in range(1, n + 1):
    if a[-i] != b[-i]:
        right = n - i
        break

move_right = a[left] == b[right] and all(a[i + 1] == b[i] for i in range(left, right))
move_left = a[right] == b[left] and all(a[i] == b[i + 1] for i in range(left, right))

if move_right or move_left:
    print("Yes")
else:
    print("No")
