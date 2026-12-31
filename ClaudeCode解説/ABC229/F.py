N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
INF = 10**18
best = INF
for first in range(2):  # 頂点 1 の色（0 が白）
    white, black = (A[0], INF) if first == 0 else (INF, 0)
    for i in range(1, N):
        b = B[i - 1]
        white, black = min(white + b, black) + A[i], min(white, black + b)
    if first == 0:
        white += B[-1]
    else:
        black += B[-1]
    best = min(best, white, black)
print(best)
