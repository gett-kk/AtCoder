n, m = map(int, input().split())
strs = [input().strip() for _ in range(n)]

for i in range(n):
    if all(s == "x" for s in strs[i]):
        print(f"Faucet {i + 1}")
        break
else:
    for j in range(m):
        if all(strs[i][j] == "x" for i in range(n)):
            print(f"Drain {j + 1}")
            break
