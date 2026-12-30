import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U, V, W = data[2:2 + 3 * M:3], data[3:2 + 3 * M:3], data[4:2 + 3 * M:3]
    pos = 2 + 3 * M
    Q = data[pos]
    edges = [[] for _ in range(M + 1)]  # 重さごとの辺
    for i in range(M):
        edges[W[i]].append(i)
    ask = [[] for _ in range(M + 1)]
    for q in range(Q):
        a, s, t = data[pos + 1 + 3 * q:pos + 4 + 3 * q]
        ask[W[a - 1]].append((q, a - 1, s, t))
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    ans = [0] * Q
    for w in range(1, M + 1):
        if ask[w]:
            graph = {}
            for i in edges[w]:
                a, b = find(U[i]), find(V[i])
                if a != b:
                    graph.setdefault(a, []).append((b, i))
                    graph.setdefault(b, []).append((a, i))
            number, low, last, tree = {}, {}, {}, {}
            lower = {}  # 辺 → 下側の頂点
            for r in graph:
                if r in number:
                    continue
                number[r] = low[r] = len(number)
                tree[r] = r  # どの連結成分か
                stack = [(r, -1, iter(graph[r]))]
                while stack:
                    v, e, it = stack[-1]
                    for u, i in it:
                        if i == e:
                            continue
                        if u in number:
                            if number[u] < low[v]:
                                low[v] = number[u]
                        else:
                            number[u] = low[u] = len(number)
                            tree[u] = r
                            lower[i] = u
                            stack.append((u, i, iter(graph[u])))
                            break
                    else:
                        stack.pop()
                        last[v] = len(number)
                        if stack:
                            p = stack[-1][0]
                            if low[v] < low[p]:
                                low[p] = low[v]
            for q, i, s, t in ask[w]:
                if i not in lower:
                    continue
                c = lower[i]
                if low[c] != number[c]:  # 橋ではない
                    continue
                s, t = find(s), find(t)
                if s not in number or t not in number or tree[s] != tree[t]:
                    continue
                inside_s = number[c] <= number[s] < last[c]
                inside_t = number[c] <= number[t] < last[c]
                if inside_s != inside_t:
                    ans[q] = 1
        for i in edges[w]:
            parent[find(U[i])] = find(V[i])
    print("\n".join(map(str, ans)))


main()
