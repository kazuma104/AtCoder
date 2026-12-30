import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    count = [0] * (N + 1)
    change = [[] for _ in range(M + 1)]
    for i in range(2, 2 + 3 * N, 3):
        count[data[i]] += 1
        change[data[i + 1]].append(i)
    kinds = sum(c > 0 for c in count)
    for day in range(1, M + 1):
        for i in change[day]:
            a, b = data[i], data[i + 2]
            count[a] -= 1
            if count[a] == 0:
                kinds -= 1
            count[b] += 1
            if count[b] == 1:
                kinds += 1
        print(kinds)


main()
