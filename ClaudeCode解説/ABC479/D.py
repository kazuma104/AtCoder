import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    INF = 1 << 60
    L = [INF, INF] + data[2:1 + N]
    R = [INF] + data[1 + N:2 * N] + [INF]
    left = [INF] * (N + 2)  # 自分より左の R の最小
    for i in range(2, N + 1):
        left[i] = min(left[i - 1], R[i - 1])
    right = [INF] * (N + 2)  # 自分より右の L の最小
    for i in range(N - 1, 0, -1):
        right[i] = min(right[i + 1], L[i + 1])
    out = []
    for i in range(2 * N, 2 * N + 2 * Q, 2):
        s, t = data[i], data[i + 1]
        if s < t:
            out.append(min(R[s], L[s] + left[s]))
        else:
            out.append(min(L[s], R[s] + right[s]))
    print("\n".join(map(str, out)))


main()
