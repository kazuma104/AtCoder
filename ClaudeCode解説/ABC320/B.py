S = input()
best = 0
for i in range(len(S)):
    for j in range(i + 1, len(S) + 1):
        T = S[i:j]
        if T == T[::-1]:
            best = max(best, j - i)
print(best)
