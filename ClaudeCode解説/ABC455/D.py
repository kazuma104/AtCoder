import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    below = [0] * (N + 1)
    for i in range(2, 2 + 2 * Q, 2):
        below[data[i]] = data[i + 1]
    bottom = [0] * (N + 1)
    count = [0] * (N + 1)
    for v in range(1, N + 1):
        path = []
        while bottom[v] == 0 and below[v] != 0:
            path.append(v)
            v = below[v]
        b = bottom[v] or v
        bottom[v] = b
        for u in path:
            bottom[u] = b
    for v in range(1, N + 1):
        count[bottom[v]] += 1
    print(*count[1:])


main()
