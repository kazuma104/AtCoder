import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    out = []

    def fits(slots, bad):  # 余りごとの順番の数と、だめな子の数から、割り当てられるか
        total = slots[0] + slots[1] + slots[2]
        return all(slots[t] >= 0 and bad[t] <= total - slots[t] for t in range(3))

    for _ in range(int(data[0])):
        N = int(data[p])
        color = ["RGB".index(c) for c in data[p + 1]]
        graph = [[] for _ in range(N)]
        for i in range(1, N):
            u, v = int(data[p + 2 * i]) - 1, int(data[p + 2 * i + 1]) - 1
            graph[u].append((v, i))
            graph[v].append((u, i))
        p += 2 * N
        parent = [-1] * N
        order = [0]
        for v in order:
            for u, i in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    order.append(u)
        can = [[] for _ in range(N)]
        ok = True
        for v in reversed(order):
            d = len(graph[v])
            slots = [(d + 2 - t) // 3 for t in range(3)]
            bad = [0, 0, 0]
            for u, i in graph[v]:
                if u != parent[v]:
                    if not can[u]:
                        ok = False
                    elif len(can[u]) == 1:
                        # color[u] + s と color[v] + t が同じになる t がだめ
                        bad[(color[u] + can[u][0] - color[v]) % 3] += 1
            if v == 0:
                if not fits(slots, bad):
                    ok = False
            else:
                for t in range(3):
                    slots[t] -= 1
                    if fits(slots, bad):
                        can[v].append(t)
                    slots[t] += 1
            if not ok:
                break
        if not ok:
            out.append("No")
            continue
        after = [[] for _ in range(N)]  # 辺 -> すぐ後に取る辺
        before = [0] * N  # 辺の前に取らなければならない辺の数
        fixed = [-1] * N  # 親への辺の、順番の余り
        for v in order:
            d = len(graph[v])
            slots = [(d + 2 - t) // 3 for t in range(3)]
            unused = [t for t in range(3)]  # 余り t の、次に使う順番
            line = [0] * d
            children = []
            bad = [0, 0, 0]
            for u, i in graph[v]:
                if u == parent[v]:
                    t = fixed[v]
                    line[t] = i
                    unused[t] += 3
                    slots[t] -= 1
                else:
                    f = -1
                    if len(can[u]) == 1:
                        f = (color[u] + can[u][0] - color[v]) % 3
                        bad[f] += 1
                    children.append((u, i, f))
            for u, i, f in children:
                if f >= 0:
                    bad[f] -= 1
                for t in range(3):
                    if t != f:
                        slots[t] -= 1
                        if fits(slots, bad):
                            break
                        slots[t] += 1
                line[unused[t]] = i
                unused[t] += 3
                for s in can[u]:
                    if (color[u] + s - color[v] - t) % 3 != 0:
                        fixed[u] = s
                        break
            for a, b in zip(line, line[1:]):
                after[a].append(b)
                before[b] += 1
        queue = [i for i in range(1, N) if before[i] == 0]
        for a in queue:
            for b in after[a]:
                before[b] -= 1
                if before[b] == 0:
                    queue.append(b)
        out.append("Yes")
        out.append(" ".join(map(str, queue)))
    print("\n".join(out))


main()
