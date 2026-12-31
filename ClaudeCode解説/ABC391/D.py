import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, W = data[0], data[1]
    X, Y = data[2:2 + 2 * N:2], data[3:2 + 2 * N:2]
    INF = 1 << 60
    height = [0] * (W + 1)  # 列ごとの、今までに見たブロックの数
    order = [0] * N  # 列の下から何番目か
    vanish = [0] * N  # k 番目が消える時刻
    count = [0] * N  # k 番目のブロックの個数
    for i in sorted(range(N), key=Y.__getitem__):
        k = height[X[i]]
        height[X[i]] += 1
        order[i] = k
        vanish[k] = Y[i]  # Y の小さい順なので、最後に入るのが最大
        count[k] += 1
    for k in range(N):
        if count[k] < W:
            vanish[k] = INF
    q = 2 + 2 * N
    out = []
    for i in range(q + 1, q + 1 + 2 * data[q], 2):
        t, a = data[i], data[i + 1] - 1
        out.append("Yes" if vanish[order[a]] > t else "No")
    print("\n".join(out))


main()
