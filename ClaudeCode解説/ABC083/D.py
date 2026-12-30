S = input()
N = len(S)

K = N
for i in range(1, N):
    if S[i] != S[i - 1]:  # i 文字目の前に境目がある
        K = min(K, max(i, N - i))
print(K)
