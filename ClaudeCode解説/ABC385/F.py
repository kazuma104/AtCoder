import sys
input = sys.stdin.readline

N = int(input())
best = -1
px, ph = map(int, input().split())
for _ in range(N - 1):
    x, h = map(int, input().split())
    top = ph * x - h * px  # 10^18 くらい。整数のまま計算する
    if top >= 0:
        best = max(best, top / (x - px))
    px, ph = x, h
print(best)
