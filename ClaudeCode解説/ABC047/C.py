S = input()
print(sum(1 for x, y in zip(S, S[1:]) if x != y))
