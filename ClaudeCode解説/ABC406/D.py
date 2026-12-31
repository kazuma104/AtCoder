import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[:3]
    lines = [None, [[] for _ in range(H + 1)], [[] for _ in range(W + 1)]]
    for i in range(N):
        lines[1][data[3 + 2 * i]].append(i)
        lines[2][data[4 + 2 * i]].append(i)
    gone = [False] * N
    out = []
    p = 3 + 2 * N
    for j in range(p + 1, p + 1 + 2 * data[p], 2):
        kind, x = data[j], data[j + 1]
        count = 0
        for i in lines[kind][x]:
            if not gone[i]:
                gone[i] = True
                count += 1
        lines[kind][x] = []
        out.append(count)
    print("\n".join(map(str, out)))


main()
