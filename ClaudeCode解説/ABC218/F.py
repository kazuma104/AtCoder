import sys


def main():
    input = sys.stdin.readline
    N, M = map(int, input().split())
    graph = [[] for _ in range(N + 1)]
    edges = []
    for _ in range(M):
        s, t = map(int, input().split())
        graph[s].append(t)
        edges.append((s, t))

    def search(ng):
        # 辺 ng を通らずに探索し、1つ前の頂点の表を返す
        before = [-1] * (N + 1)
        before[1] = 0
        queue = [1]
        for v in queue:
            for to in graph[v]:
                if before[to] < 0 and (v, to) != ng:
                    before[to] = v
                    if to == N:
                        return before
                    queue.append(to)
        return before

    def path(before):
        # N から 1 へ戻りながら、使った辺を集める
        used = []
        v = N
        while before[v] > 0:
            used.append((before[v], v))
            v = before[v]
        return used

    used = path(search((0, 0)))
    normal = len(used) or -1
    changed = {e: len(path(search(e))) or -1 for e in used}
    print("\n".join(str(changed.get(e, normal)) for e in edges))


main()
