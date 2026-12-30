import sys
sys.setrecursionlimit(10**5)


def main():
    N, M, K = map(int, input().split())
    edges = [tuple(map(int, input().split())) for _ in range(M)]
    INF = 1 << 30

    def possible(d):  # K 本以下で、距離を d 以上にできるか
        # 頂点 v の高さ k は番号 v*(d+1)+k。始点側 = 「p_v >= k」
        # k = 0 は必ず始点側、k = d+1 は必ず終点側
        s, g = 0, 1

        def node(v, k):
            if k <= 0:
                return s
            if k > d:
                return g
            if v == N:
                return s  # p_N = d
            if v == 1:
                return g  # p_1 = 0
            return 2 + v * d + k - 1

        n = 2 + (N + 1) * d
        graph = [[] for _ in range(n)]
        to, cap = [], []

        def add(u, v, c):
            if u == v or u == g or v == s:
                return
            graph[u].append(len(to))
            to.append(v)
            cap.append(c)
            graph[v].append(len(to))
            to.append(u)
            cap.append(0)

        for v in range(2, N):
            for k in range(2, d + 1):
                add(node(v, k), node(v, k - 1), INF)  # p_v >= k なら p_v >= k-1
        for u, v in edges:
            for k in range(1, d + 1):
                add(node(v, k), node(u, k), 1)
                add(node(v, k + 1), node(u, k), INF)

        flow = 0
        while flow <= K:
            before = [-1] * n  # どの辺で来たか
            before[s] = -2
            queue = [s]
            for v in queue:
                if v == g:
                    break
                for e in graph[v]:
                    u = to[e]
                    if cap[e] and before[u] == -1:
                        before[u] = e
                        queue.append(u)
            if before[g] == -1:
                return True
            path = []
            v = g
            while v != s:
                path.append(before[v])
                v = to[before[v] ^ 1]
            f = min(cap[e] for e in path)
            for e in path:
                cap[e] -= f
                cap[e ^ 1] += f
            flow += f
        return False

    d = 0
    while d + 1 < N and possible(d + 1):
        d += 1
    print(d)


main()
