import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    A = data[2:2 + H * W]
    P = data[2 + H * W:]
    INF = 1 << 60
    need = [INF] * (W + 1)  # 1 つ下の行の値
    for i in range(H - 1, -1, -1):
        for j in range(W - 1, -1, -1):
            after = min(need[j], need[j + 1])
            if i == H - 1 and j == W - 1:
                after = 0
            need[j] = max(0, after + P[i + j] - A[i * W + j])
        need[W] = INF
    print(need[0])


main()
