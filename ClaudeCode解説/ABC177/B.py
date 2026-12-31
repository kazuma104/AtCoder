S = input()
T = input()
best = len(T)
for i in range(len(S) - len(T) + 1):
    best = min(best, sum(S[i + j] != T[j] for j in range(len(T))))
print(best)
