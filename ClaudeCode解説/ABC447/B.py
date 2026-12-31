S = input()
m = max(S.count(c) for c in S)
print("".join(c for c in S if S.count(c) != m))
