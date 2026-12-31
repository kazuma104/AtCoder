import sys


def main():
    N, M, K = map(int, sys.stdin.readline().split())
    # G[W * (N + 1) + h]
    G = [0] * ((M + 1) * (N + 1))
    for W in range(1, M + 1):
        base = W * (N + 1)
        s = 0
        for t in range(1, N + 1):
            w = K // t
            if w > W:
                w = W
            s += w * (2 * W - w + 1) // 2
            G[base + t] = s
    height = [0] * (M + 1)  # 最後に、高さ 0 の番兵
    left = [0] * (M + 2)  # スタック：範囲の左はし
    tall = [0] * (M + 2)  # スタック：高さ
    ans = 0
    for _ in range(N):
        row = sys.stdin.readline()
        for j in range(M):
            if row[j] == ".":
                height[j] += 1
            else:
                height[j] = 0
        top = 0  # スタックの一番上（0 番は、高さ 0 の番兵）
        for j in range(M + 1):
            h = height[j]
            l = j
            while tall[top] > h:
                l = left[top]
                low = tall[top - 1]
                if low < h:
                    low = h
                base = (j - l) * (N + 1)
                ans += G[base + tall[top]] - G[base + low]
                top -= 1
            if tall[top] < h:
                top += 1
                tall[top] = h
                left[top] = l
    print(ans)


main()
