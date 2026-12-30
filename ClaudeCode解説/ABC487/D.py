import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    W = 1 << 22  # マスを（行 × W + 列）で表す
    S = [data[i] * W + data[i + 1] for i in range(2, 2 + 2 * N, 2)]
    T = {data[i] * W + data[i + 1] for i in range(2 + 2 * N, 2 + 2 * N + 2 * M, 2)}
    shifts = sorted({min(T) - min(S), max(T) - max(S)})
    made = {s + k for k in shifts for s in S}
    if made != T:
        print(-1)
        return
    print(len(shifts))
    for k in shifts:
        r = (k + W // 2) // W
        print(r, k - r * W)


main()
