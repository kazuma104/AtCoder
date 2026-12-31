import sys
from array import array


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    S, T, M = data[:3]
    graph = [[] for _ in range(S + 1)]
    for i in range(3, 3 + 2 * M, 2):
        graph[data[i]].append(data[i + 1] - S - 1)
    table = array("i", [0]) * (T * T)
    for u in range(1, S + 1):
        near = sorted(graph[u])
        for i in range(len(near)):
            line = near[i] * T
            for j in range(i + 1, len(near)):
                k = line + near[j]
                if table[k]:
                    print(table[k], u, near[i] + S + 1, near[j] + S + 1)
                    return
                table[k] = u
    print(-1)


main()
