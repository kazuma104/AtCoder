import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    moves = [(0, 0), (2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]
    bad = set()
    for a, b in zip(data[2::2], data[3::2]):
        for da, db in moves:
            x, y = a + da, b + db
            if 1 <= x <= N and 1 <= y <= N:
                bad.add(x * (N + 1) + y)
    print(N * N - len(bad))


main()
