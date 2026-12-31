S = input()
n = len(S)
best = 0
for i in range(n):
    for j in range(i + 2, n):
        if S[i] == S[j] == "t":
            T = S[i:j + 1]
            best = max(best, (T.count("t") - 2) / (len(T) - 2))
print(best)
