n, q = map(int, input().split())
k = list(map(int, input().split()))

cards = [i for i in range(1, n + 1)]

for i in range(q):
    cards[: k[i]] = [-x for x in cards[: k[i]]][::-1]

print(*cards, sep="\n")
