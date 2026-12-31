S = input()
c = sum(1 for i, x in enumerate(S) if int(x) != i % 2)
print(min(c, len(S) - c))
