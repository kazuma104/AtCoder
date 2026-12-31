N, H = map(int, input().split())
A, B, C, D, E = map(int, input().split())

ans = float("inf")
for x in range(N + 1):  # x = 普通の食事の回数
    need = E * (N - x) - H - B * x
    if need < 0:
        y = 0
    else:
        y = need // (D + E) + 1  # 質素な食事の最小回数
    if x + y <= N:
        ans = min(ans, A * x + C * y)
print(ans)
