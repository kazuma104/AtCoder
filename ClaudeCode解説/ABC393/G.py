import sys
from fractions import Fraction


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, P, Q = data[:3]
    A = data[3:]
    n = N * N
    pairs = []
    for i in range(N):
        for j in range(N):
            if j + 1 < N:
                pairs.append((i * N + j, i * N + j + 1))
            if i + 1 < N:
                pairs.append((i * N + j, i * N + j + N))

    def point(B):  # (コスト, U)
        return sum(abs(a - b) for a, b in zip(A, B)), sum(abs(B[u] - B[v]) for u, v in pairs)

    def cut(t, edge, move):  # 隣が違うと edge、元と違うと move。値が t 以上の組を返す
        s, g = n, n + 1
        to, cap = [], []
        graph = [[] for _ in range(n + 2)]

        def add(u, v, c, d):
            graph[u].append(len(to))
            to.append(v)
            cap.append(c)
            graph[v].append(len(to))
            to.append(u)
            cap.append(d)

        for u, v in pairs:
            add(u, v, edge, edge)
        for v in range(n):
            if A[v] >= t:
                add(s, v, move, 0)
            else:
                add(v, g, move, 0)
        while True:  # Dinic 法
            level = [-1] * (n + 2)
            level[s] = 0
            queue = [s]
            for v in queue:
                for e in graph[v]:
                    if cap[e] and level[to[e]] < 0:
                        level[to[e]] = level[v] + 1
                        queue.append(to[e])
            if level[g] < 0:
                return [level[v] >= 0 for v in range(n)]
            pointer = [0] * (n + 2)
            path = []
            v = s
            while True:
                if v == g:
                    f = min(cap[e] for e in path)
                    for e in path:
                        cap[e] -= f
                        cap[e ^ 1] += f
                    path = []
                    v = s
                    continue
                while pointer[v] < len(graph[v]):
                    e = graph[v][pointer[v]]
                    if cap[e] and level[to[e]] == level[v] + 1:
                        break
                    pointer[v] += 1
                else:
                    if v == s:
                        break
                    level[v] = -1
                    v = to[path.pop() ^ 1]
                    continue
                path.append(e)
                v = to[e]

    left = A
    right = [sorted(A)[n // 2]] * n
    if point(right)[0] * Q <= P:
        x, answer = Fraction(0), right
        value = Fraction(0)
    else:
        while True:
            c1, u1 = point(left)
            c2, u2 = point(right)
            # λ = (u1 - u2) / (c2 - c1)。両方に c2 - c1 を掛けて整数にする
            edge, move = c2 - c1, u1 - u2
            if move == 0:
                break
            B = [0] * n
            for t in range(1, 11):
                for v, inside in enumerate(cut(t, edge, move)):
                    B[v] += inside
            c, u = point(B)
            if u * edge + c * move >= u1 * edge + c1 * move:
                break
            if c * Q <= P:
                left = B
            else:
                right = B
        x = (Fraction(P, Q) - c1) / (c2 - c1)
        value = u1 + (u2 - u1) * x
        answer = [a + (b - a) * x for a, b in zip(left, right)]

    def show(x):  # 分数を、小数点の下 30 桁まで書く
        x = Fraction(x)
        whole = x.numerator * 10**30 // x.denominator
        return f"{whole // 10**30}.{whole % 10**30:030d}"

    print(show(value))
    for i in range(N):
        print(*map(show, answer[i * N:(i + 1) * N]))


main()
