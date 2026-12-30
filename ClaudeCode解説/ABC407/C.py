S = [int(c) for c in input()] + [0]
ans = len(S) - 1
for a, b in zip(S, S[1:]):
    ans += (a - b) % 10
print(ans)
