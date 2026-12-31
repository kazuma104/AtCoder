import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, H = data[:3]
    damage = [0] * (M + 1)
    have = [False] * (M + 1)  # お守りがあるか
    top, rest = [], []  # 合計 * W + タイプ
    W = M + 1
    total = 0  # お守りのないタイプの合計
    K = 0
    ans = [0] * (M + 1)
    for i in range(N):
        a, b = data[3 + 2 * i], data[4 + 2 * i]
        damage[b] += a
        if have[b]:
            heappush(top, damage[b] * W + b)
        else:
            total += a
            heappush(rest, -(damage[b] * W + b))
        while True:
            # 古いものを捨てる
            while top and (not have[top[0] % W] or damage[top[0] % W] != top[0] // W):
                heappop(top)
            while rest and (have[-rest[0] % W] or damage[-rest[0] % W] != -rest[0] // W):
                heappop(rest)
            if top and rest and -rest[0] > top[0]:  # 入れかえる
                x, y = heappop(top), -heappop(rest)
                have[x % W], have[y % W] = False, True
                heappush(top, y)
                heappush(rest, -x)
                total += x // W - y // W
            elif total >= H:  # お守りを増やす
                y = -heappop(rest)
                have[y % W] = True
                heappush(top, y)
                total -= y // W
                K += 1
            else:
                break
        ans[K] = i + 1
    for k in range(1, M + 1):
        ans[k] = max(ans[k], ans[k - 1])
    print(*ans)


main()
