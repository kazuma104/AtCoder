import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    lo = [0] * N
    hi = [M] * N
    graph = [[] for _ in range(N)]
    for i in range(Q):
        a, b, L, R = data[3 + 4 * i:7 + 4 * i]
        a -= 1
        b -= 1
        if a == b:  # 2X が L 以上 R 以下
            lo[a] = max(lo[a], (L + 1) // 2)
            hi[a] = min(hi[a], R // 2)
        else:
            graph[a].append((b, L, R))
            graph[b].append((a, L, R))

    # changed（頂点 → 範囲）から広げる。途中は 0、矛盾は -1、終わったら範囲の辞書を返す
    def spread(changed):
        stack = list(changed)
        while stack:
            v = stack.pop()
            low, high = changed[v]
            if low > high:
                yield -1
                return
            for u, L, R in graph[v]:
                a, b = changed[u] if u in changed else (lo[u], hi[u])
                c = L - high if L - high > a else a
                d = R - low if R - low < b else b
                if c > d:
                    yield -1
                    return
                if c != a or d != b:
                    changed[u] = (c, d)
                    stack.append(u)
                yield 0
        yield changed

    def fix(changed):
        for v, (low, high) in changed.items():
            lo[v] = low
            hi[v] = high

    for result in spread({v: (lo[v], hi[v]) for v in range(N)}):
        pass
    if result == -1:
        print(-1)
        return
    fix(result)

    for v in range(N):
        while lo[v] < hi[v]:
            mid = (lo[v] + hi[v]) // 2
            tasks = [spread({v: (lo[v], mid)}), spread({v: (mid + 1, hi[v])})]
            done = False
            while not done:  # 2 つを 1 歩ずつ進める
                for task in list(tasks):
                    result = next(task)
                    if result == -1:
                        tasks.remove(task)
                    elif result != 0:
                        fix(result)
                        done = True
                        break
                if not tasks:
                    print(-1)
                    return
    print(*lo)


main()
