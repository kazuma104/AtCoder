import sys
from itertools import accumulate


def main():
    data = sys.stdin.read().split()
    for t in range(int(data[0])):
        N, S = int(data[1 + 2 * t]), data[2 + 2 * t]
        left = [0] * N  # 必ず左にある数の個数
        right = [0] * N
        l = r = 0  # 前に続く L、R の個数
        for v in range(1, N):
            if S[v - 1] == "L":
                l, r = l + 1, 0
            else:
                l, r = 0, r + 1
            left[v] += r
            right[v] += l
        l = r = 0  # 後に続く L、R の個数
        for v in range(N - 2, -1, -1):
            if S[v] == "L":
                l, r = l + 1, 0
            else:
                l, r = 0, r + 1
            left[v] += l
            right[v] += r
        change = [0] * (N + 1)
        for x, y in zip(left, right):
            change[x] += 1
            change[N - y] -= 1
        print(*list(accumulate(change))[:N])


main()
