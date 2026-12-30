import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, C = data[:3]
    A = data[3:3 + C]
    by_color = [[] for _ in range(C)]
    p = 3 + C
    for i in range(p, p + 3 * M, 3):
        by_color[data[i + 2] - 1].append((data[i] - 1, data[i + 1] - 1))
    U, V, color, start = [], [], [], [0]
    for c in range(C):  # 色ごとに、輪のない辺だけを残す
        parent = list(range(N))
        for u, v in by_color[c]:
            x, y = u, v
            while parent[x] != x:
                x = parent[x]
            while parent[y] != y:
                y = parent[y]
            if x != y:
                parent[x] = y
                U.append(u)
                V.append(v)
                color.append(c)
        start.append(len(U))
    u_all, v_all = np.array(U, dtype=np.int64), np.array(V, dtype=np.int64)
    c_all = np.array(color, dtype=np.int64)
    used = [set() for _ in range(C)]  # 色ごとの、今使っている辺

    def augment(L, R):  # 色 L 〜 R で、1 本増やせるか
        graph = [[] for _ in range(N)]
        for c in range(L, R + 1):
            for e in used[c]:
                graph[U[e]].append((V[e], e))
                graph[V[e]].append((U[e], e))
        # 森に、深さ優先探索の順番を付ける
        enter = [-1] * N
        group = [0] * N
        below = {}  # 辺 -> その下の部分の、順番の範囲
        time = 0
        for s in range(N):
            if enter[s] >= 0:
                continue
            stack = [(s, -1, False)]
            while stack:
                v, e, done = stack.pop()
                if done:
                    below[e] = (enter[v], time)
                    continue
                enter[v] = time
                group[v] = s
                time += 1
                if e >= 0:
                    stack.append((v, e, True))
                for u, f in graph[v]:
                    if f != e:
                        stack.append((u, f, False))
        a, b = start[L], start[R + 1]
        enter = np.array(enter, dtype=np.int16)
        group = np.array(group)
        us, vs, cs = u_all[a:b], v_all[a:b], c_all[a:b]
        x, y = enter[us], enter[vs]
        number = np.arange(a, b)  # まだ調べる辺の番号
        reached = np.zeros(C, dtype=bool)
        came = {}  # 色 -> (その色に来た辺, その前に外した辺)
        queue = []
        found = np.flatnonzero(group[us] != group[vs])
        before = -1
        k = 0
        while True:
            # 色ごとに、辺を1本だけ選ぶ
            for c, e in dict(zip(cs[found].tolist(), number[found].tolist())).items():
                if c in came:
                    continue
                came[c] = (e, before)
                if len(used[c]) < A[c]:  # 余裕がある：入れかえを行う
                    while True:
                        e, f = came[c]
                        used[c].add(e)
                        if f < 0:
                            return True
                        c = color[f]
                        used[c].remove(f)
                queue.extend(used[c])
            if k == len(queue):
                return False
            before = queue[k]
            k += 1
            if len(found):  # もう来た色の辺は、調べなくてよい
                reached[cs[found]] = True
                left = np.flatnonzero(~reached[cs])
                x, y, cs, number = x[left], y[left], cs[left], number[left]
            low, high = below[before]
            cross = ((x >= low) & (x < high)) != ((y >= low) & (y < high))
            found = np.flatnonzero(cross)

    ans = 0
    size = 0
    R = -1
    for L in range(C):
        while size < N - 1 and R + 1 < C:
            R += 1
            while size < N - 1 and augment(L, R):
                size += 1
        if size < N - 1:
            break
        ans += C - R
        size -= len(used[L])
        used[L].clear()
        while size < N - 1 and L < R and augment(L + 1, R):
            size += 1
    print(ans)


main()
