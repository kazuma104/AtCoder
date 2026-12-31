from functools import lru_cache

W, H = map(int, input().split())
N = int(input())
machines = [tuple(map(int, input().split())) for _ in range(N)]


@lru_cache(maxsize=None)
def solve(x1, y1, x2, y2):
    # x1~x2 列、y1~y2 行の長方形で得られる最大の個数
    best = 0
    for x, y in machines:
        if x1 <= x <= x2 and y1 <= y <= y2:
            total = (x2 - x1 + 1) + (y2 - y1 + 1) - 1  # 十字の部分
            total += solve(x1, y1, x - 1, y - 1)
            total += solve(x1, y + 1, x - 1, y2)
            total += solve(x + 1, y1, x2, y - 1)
            total += solve(x + 1, y + 1, x2, y2)
            best = max(best, total)
    return best


print(solve(1, 1, W, H))
