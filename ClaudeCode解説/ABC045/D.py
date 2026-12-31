import sys
from collections import Counter
input = sys.stdin.readline

H, W, N = map(int, input().split())
black = Counter()  # black[左上のマス] = 黒の個数
for _ in range(N):
    a, b = map(int, input().split())
    # (a, b) を含む 3×3 の左上は、最大9通り
    for i in range(max(1, a - 2), min(H - 2, a) + 1):
        for j in range(max(1, b - 2), min(W - 2, b) + 1):
            black[(i, j)] += 1

ans = [0] * 10
for count in black.values():
    ans[count] += 1
ans[0] = (H - 2) * (W - 2) - len(black)
print("\n".join(map(str, ans)))
