import sys
from math import hypot
input = sys.stdin.readline


def farthest(points):
    # 重心から一番遠い点までの距離
    n = len(points)
    gx = sum(x for x, y in points) / n
    gy = sum(y for x, y in points) / n
    return max(hypot(x - gx, y - gy) for x, y in points)


N = int(input())
A = [tuple(map(int, input().split())) for _ in range(N)]
B = [tuple(map(int, input().split())) for _ in range(N)]
print(farthest(B) / farthest(A))
