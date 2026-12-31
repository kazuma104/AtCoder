S = list(input())
T = input()
N = len(T)
X = []
for i in range(N):
    if S[i] > T[i]:
        S[i] = T[i]
        X.append("".join(S))
for i in range(N - 1, -1, -1):
    if S[i] < T[i]:
        S[i] = T[i]
        X.append("".join(S))
print(len(X))
for x in X:
    print(x)
