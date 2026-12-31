def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    best = [-1] * N  # 今の木とつなぐ辺の、最大の重み
    best[0] = 0
    done = [False] * N
    ans = 0
    for _ in range(N):
        v = -1
        for u in range(N):
            if not done[u] and (v < 0 or best[u] > best[v]):
                v = u
        done[v] = True
        ans += best[v]
        x = A[v]
        for u in range(N):
            if not done[u]:
                y = A[u]
                w = (pow(x, y, M) + pow(y, x, M)) % M
                if w > best[u]:
                    best[u] = w
    print(ans)


main()
