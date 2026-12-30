import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    x = data[2:2 + N]
    size = 1
    while size < N:
        size *= 2
    x_all = x + [x[-1]] * (size - N)
    # 区間の左はしと右はしの座標
    low = [0] * size + x_all
    high = [0] * size + x_all
    for v in range(size - 1, 0, -1):
        low[v] = low[2 * v]
        high[v] = high[2 * v + 1]
    # 頂点の番号
    # A: 乗る木（右へ） 0 〜、B: 乗る木（左へ） S 〜、C: 降りる木（右へ） 2S 〜、
    # D: 降りる木（左へ） 3S 〜、特急 4S 〜
    # 駅そのものは、C の葉で表す（C と D の葉は同じもの、とする）
    S = 2 * size
    board = [[] for _ in range(2 * S)]  # 乗る木の区間 -> 特急
    p = 2 + N
    for i in range(M):
        l, r, L = data[p + 5 * i] - 1 + size, data[p + 5 * i + 1] + size, data[p + 5 * i + 2]
        base = 0 if r - size < L else S
        while l < r:
            if l & 1:
                board[base + l].append(i)
                l += 1
            if r & 1:
                r -= 1
                board[base + r].append(i)
            l >>= 1
            r >>= 1
    INF = 1 << 60
    dist = [INF] * (4 * S + M)
    start = 2 * S + size
    dist[start] = 0
    heap = [(0, start)]

    def push(v, d):
        if d < dist[v]:
            dist[v] = d
            heappush(heap, (d, v))

    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        if v < 2 * S:  # 乗る木
            if v < S:
                k = v
                here = high[k]
                if k > 1:
                    push(k >> 1, d + high[k >> 1] - here)
                for i in board[v]:
                    j = p + 5 * i
                    push(4 * S + i, d + data[j + 4] + x[data[j + 2] - 1] - here)
            else:
                k = v - S
                here = low[k]
                if k > 1:
                    push(S + (k >> 1), d + here - low[k >> 1])
                for i in board[v]:
                    j = p + 5 * i
                    push(4 * S + i, d + data[j + 4] + here - x[data[j + 3] - 1])
        elif v < 3 * S:  # 降りる木（右へ）、または駅
            k = v - 2 * S
            if k >= size:  # 駅に着いた：乗る木の葉へ
                push(k, d)
                push(S + k, d)
            else:
                push(2 * S + 2 * k, d)
                push(2 * S + 2 * k + 1, d + low[2 * k + 1] - low[k])
        elif v < 4 * S:  # 降りる木（左へ）
            k = v - 3 * S
            if k >= size:
                push(2 * S + k, d)
            else:
                push(3 * S + 2 * k + 1, d)
                push(3 * S + 2 * k, d + high[k] - high[2 * k])
        else:  # 特急に乗った
            j = p + 5 * (v - 4 * S)
            L, R = data[j + 2] - 1, data[j + 3]
            l, r = L + size, R + size
            if data[j + 1] <= L:  # 右へ：L に立っている
                here = x[L]
                while l < r:
                    if l & 1:
                        push(2 * S + l, d + low[l] - here)
                        l += 1
                    if r & 1:
                        r -= 1
                        push(2 * S + r, d + low[r] - here)
                    l >>= 1
                    r >>= 1
            else:  # 左へ：R に立っている
                here = x[R - 1]
                while l < r:
                    if l & 1:
                        push(3 * S + l, d + here - high[l])
                        l += 1
                    if r & 1:
                        r -= 1
                        push(3 * S + r, d + here - high[r])
                    l >>= 1
                    r >>= 1
    print(*[-1 if d >= INF else d for d in dist[start + 1:start + N]])


main()
