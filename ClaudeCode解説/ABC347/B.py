S = input()
n = len(S)
print(len({S[i:j] for i in range(n) for j in range(i + 1, n + 1)}))
