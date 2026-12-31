import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for x, y, z in zip(data[2::3], data[3::3], data[4::3]):
        graph[x].append((y, z))
        graph[y].append((x, z))
    A = [-1] * (N + 1)
    for s in range(1, N + 1):
        if A[s] >= 0:
            continue
        A[s] = 0
        group = [s]
        for v in group:
            for u, z in graph[v]:
                if A[u] < 0:
                    A[u] = A[v] ^ z
                    group.append(u)
                elif A[u] != A[v] ^ z:
                    print(-1)
                    return
        if len(group) == 1:
            continue
        flip = 0
        values = [A[v] for v in group]
        for b in range(30):
            ones = sum([x >> b & 1 for x in values])
            if 2 * ones > len(group):
                flip |= 1 << b
        for v in group:
            A[v] ^= flip
    print(*A[1:])


main()
