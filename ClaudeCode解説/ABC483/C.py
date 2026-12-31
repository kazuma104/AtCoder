import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    count = [0] * (N + 1)
    second = [[] for _ in range(N + 1)]
    for a, b in zip(data[2::2], data[3::2]):
        count[a] += 1
        second[a].append(b)
    order = sorted(range(1, N + 1), key=lambda i: (-count[i], i))
    for k in range(1, N + 1):
        i = order[1] if order[0] == k else order[0]
        best = (-count[i], i)
        for b in second[k]:
            count[b] += 1
        for b in second[k]:
            best = min(best, (-count[b], b))
        for b in second[k]:
            count[b] -= 1
        print(best[1])


main()
