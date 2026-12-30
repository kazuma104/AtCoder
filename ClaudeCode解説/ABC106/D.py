import sys
input = sys.stdin.readline

N, M, Q = map(int, input().split())
T = [[0] * (N + 1) for _ in range(N + 1)]
for _ in range(M):
    L, R = map(int, input().split())
    T[L][R] += 1

# 二次元累積和にする
for i in range(1, N + 1):
    for j in range(1, N + 1):
        T[i][j] += T[i - 1][j] + T[i][j - 1] - T[i - 1][j - 1]

for _ in range(Q):
    p, q = map(int, input().split())
    print(T[q][q] - T[p - 1][q])
