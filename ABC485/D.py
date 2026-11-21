n = int(input())
s = input().strip()

first = [s.find(c) for c in "ABC"]

p = max(first) + 1
q = min(s.rfind(c) + 1 for c in "ABC")

last = [0, 0, 0]
ans = 0

for k in range(q - 1):
    last[ord(s[k]) - ord("A")] = k + 1
    ans += max(0, min(last) - p)

print(ans)
