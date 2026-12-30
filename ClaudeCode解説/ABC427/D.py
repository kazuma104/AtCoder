import sys


def main():
    data = sys.stdin.buffer.read().split()
    p = 1
    for _ in range(int(data[0])):
        N, M, K = int(data[p]), int(data[p + 1]), int(data[p + 2])
        win = [c == 65 for c in data[p + 3]]
        go = [[] for _ in range(N)]
        for i in range(p + 4, p + 4 + 2 * M, 2):
            go[int(data[i]) - 1].append(int(data[i + 1]) - 1)
        p += 4 + 2 * M
        for _ in range(K):
            win = [all([win[u] for u in g]) for g in go]  # Bob の番
            win = [any([win[u] for u in g]) for g in go]  # Alice の番
        print("Alice" if win[0] else "Bob")


main()
