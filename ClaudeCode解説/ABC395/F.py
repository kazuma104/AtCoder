import sys
input = sys.stdin.readline

N, X = map(int, input().split())
U, D = [], []
for _ in range(N):
    u, d = map(int, input().split())
    U.append(u)
    D.append(d)
total = sum(U) + sum(D)
for i in range(1, N):
    U[i] = min(U[i], U[i - 1] + X)
for i in range(N - 2, -1, -1):
    U[i] = min(U[i], U[i + 1] + X)
H = min(u + d for u, d in zip(U, D))
print(total - N * H)
