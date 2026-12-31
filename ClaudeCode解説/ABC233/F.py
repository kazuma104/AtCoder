import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    N = data[0]
    P = [0] + data[1:N + 1]
    M = data[N + 1]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    tree = [[] for _ in range(N + 1)]
    for i in range(M):
        a, b = data[N + 2 + 2 * i], data[N + 3 + 2 * i]
        x, y = find(a), find(b)
        if x != y:  # 木に使う辺
            parent[x] = y
            tree[a].append((b, i + 1))
            tree[b].append((a, i + 1))
    if any(find(i) != find(P[i]) for i in range(1, N + 1)):
        print(-1)
        return

    # 根から順に並べると、逆の順番では必ず葉から取り除ける
    order = []
    seen = [False] * (N + 1)
    for root in range(1, N + 1):
        if not seen[root]:
            seen[root] = True
            queue = [root]
            for v in queue:
                for to, _ in tree[v]:
                    if not seen[to]:
                        seen[to] = True
                        queue.append(to)
            order += queue

    removed = [False] * (N + 1)
    answer = []
    for v in reversed(order):
        # v から、数 v がある場所までの道を探す
        before = {v: (0, 0)}
        queue = [v]
        for u in queue:
            if P[u] == v:
                break
            for to, e in tree[u]:
                if not removed[to] and to not in before:
                    before[to] = (u, e)
                    queue.append(to)
        while u != v:  # 道に沿って運ぶ
            to, e = before[u]
            P[u], P[to] = P[to], P[u]
            answer.append(e)
            u = to
        removed[v] = True
    print(len(answer))
    print(*answer)


main()
