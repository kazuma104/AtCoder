import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    C = data[3:]
    size = [0] * (N + 1)
    for c in C:
        size[c] += 1
    C2 = C + C
    count = [0] * (N + 1)  # 範囲 [r, x) の中の個数
    boxes = 0  # 使っている箱の数
    total = 0  # 箱に入る個数
    x = 0
    out = []
    for r in range(N):
        while x < r + N:
            c = C2[x]
            if count[c] % K == 0:  # 新しい箱が必要
                if boxes == M:
                    break
                boxes += 1
                total += min(K, size[c] - count[c])
            count[c] += 1
            x += 1
        out.append(total)
        c = C2[r]
        count[c] -= 1
        if count[c] % K == 0:  # 箱が 1 つ減る
            boxes -= 1
            total -= min(K, size[c] - count[c])
    print("\n".join(map(str, out)))


main()
