a, b = map(int, input().split())

print("Yes" if abs(a + b) >= max(abs(a), abs(b)) else "No")
