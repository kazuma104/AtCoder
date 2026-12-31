N = int(input())
info = [tuple(map(int, input().split())) for _ in range(N)]
info.sort(key=lambda t: -t[2])  # 高度の高い情報を先頭にする


def solve():
    x0, y0, h0 = info[0]
    for cx in range(101):
        for cy in range(101):
            H = h0 + abs(x0 - cx) + abs(y0 - cy)
            if all(max(H - abs(x - cx) - abs(y - cy), 0) == h for x, y, h in info):
                return cx, cy, H


print(*solve())
