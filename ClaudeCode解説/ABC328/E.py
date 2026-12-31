def main():
    N, M, K = map(int, input().split())
    edges = []
    for _ in range(M):
        u, v, w = map(int, input().split())
        edges.append((u - 1, v - 1, w))
    best = K

    def search(i, group, count, total):
        nonlocal best
        if count == N - 1:
            best = min(best, total % K)
            return
        if M - i < N - 1 - count:  # 辺が足りない
            return
        search(i + 1, group, count, total)
        u, v, w = edges[i]
        a, b = group[u], group[v]
        if a != b:
            search(i + 1, [a if g == b else g for g in group], count + 1, total + w)

    search(0, list(range(N)), 0, 0)
    print(best)


main()
