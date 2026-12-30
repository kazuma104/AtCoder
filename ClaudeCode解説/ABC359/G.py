import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    A = [0] + data[2 * N - 1:]
    T = [0] * (N + 1)
    for a in A[1:]:
        T[a] += 1
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    count = [{A[v]: 1} for v in range(N + 1)]
    F = [T[A[v]] - 1 for v in range(N + 1)]
    ans = 0
    for v in reversed(order):  # 子から順に
        ans += F[v]
        p = parent[v]
        if p == 0:
            break
        big, small, f = count[p], count[v], F[p]
        if len(big) < len(small):
            big, small, f = small, big, F[v]
        for c, k in small.items():
            old = big.get(c, 0)
            t = T[c]
            f += (old + k) * (t - old - k) - old * (t - old)
            big[c] = old + k
        count[p] = big
        F[p] = f
        count[v] = None
    print(ans)


main()
