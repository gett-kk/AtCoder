from collections import Counter

s = input()

print("even" if Counter(s)["o"] % 2 == 0 else "odd")
