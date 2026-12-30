import sys


def solve(A, W, C):
    INF = 10**18
    best = INF
    near = [INF] * W
    for row in A:
        left = INF
        for j in range(W):
            come = min(near[j], left) + C  # 1つ目の駅からここまで
            a = row[j]
            if come + a < best:
                best = come + a
            left = near[j] = min(a, come)
    return best


def main():
    input = sys.stdin.readline
    H, W, C = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(H)]
    flipped = [row[::-1] for row in A]  # 左右を反転
    print(min(solve(A, W, C), solve(flipped, W, C)))


main()
