S = input()
n = len(S)
print(sum(min(i, n - 1 - i) + 1 for i in range(n) if S[i] == "C"))
