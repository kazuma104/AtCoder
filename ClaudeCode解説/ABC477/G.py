import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    X = data[2:2 + N]
    graph = [[] for _ in range(N)]
    p = 2 + N
    for i in range(p, p + 2 * N - 2, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
    p += 2 * N - 2
    parent = [-1] * N
    order = [0]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * N
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
    # 入る場所と出る場所、重い道の一番上（共通の先祖を求めるため）
    enter = [0] * N
    leave = [0] * N
    top = [0] * N
    tour = [0] * (2 * N)
    for v in order:
        leave[v] = enter[v] + 2 * size[v] - 1
        tour[enter[v]] = tour[leave[v]] = v
        k = enter[v] + 1
        big = -1
        for u in graph[v]:
            if u != parent[v]:
                enter[u] = k
                k += 2 * size[u]
                top[u] = u
                if big < 0 or size[u] > size[big]:
                    big = u
        if big >= 0:
            top[big] = top[v]

    B = max(1, int(2 * N * (3 / Q) ** 0.5))
    left, right, common = [0] * Q, [0] * Q, [0] * Q
    keys = []
    for q in range(Q):
        s, t = data[p + 4 * q] - 1, data[p + 4 * q + 1] - 1
        if enter[s] > enter[t]:
            s, t = t, s
        r = enter[t] + 1
        l = leave[s] if leave[s] < enter[t] else enter[s] + 1
        while top[s] != top[t]:
            if enter[top[s]] > enter[top[t]]:
                s = parent[top[s]]
            else:
                t = parent[top[t]]
        common[q] = s if enter[s] < enter[t] else t
        left[q], right[q] = l, r
        k = l // B
        keys.append((k << 20 | (r if k % 2 == 0 else 1048575 - r)) << 20 | q)
    keys.sort()

    number = [X[v] for v in tour]
    on = [0] * N
    f = [0] * (N + 1)
    G = [0] * (N + 3)
    ans = [0] * Q
    l = r = 0
    for key in keys:
        q = key & 1048575
        a, b = left[q], right[q]
        while l > a:
            l -= 1
            v = tour[l]
            x = number[l]
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        while r < b:
            v = tour[r]
            x = number[r]
            r += 1
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        while l < a:
            v = tour[l]
            x = number[l]
            l += 1
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        while r > b:
            r -= 1
            v = tour[r]
            x = number[r]
            o = on[v]
            on[v] = 1 - o
            c = f[x]
            f[x] = c + 1 - 2 * o
            G[c + 1 - o] += 1 - 2 * o
        # 共通の先祖の分を足して答える
        c = f[X[common[q]]] + 1
        low, high = data[p + 4 * q + 2], data[p + 4 * q + 3] + 1
        ans[q] = G[low] - G[high] + (c == low) - (c == high)
    print("\n".join(map(str, ans)))


main()
