import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    out = []
    for _ in range(data[0]):
        N, K = data[pos], data[pos + 1]
        pos += 2
        graph = [[] for _ in range(N)]
        for i in range(pos, pos + 2 * N - 2, 2):
            u, v = data[i] - 1, data[i + 1] - 1
            graph[u].append(v)
            graph[v].append(u)
        pos += 2 * N - 2
        ans = [-1] * N
        ans[0] = 0
        # first[j * N + v]: -1 = まだ、-2 = 全部の向きに進んだ、それ以外 = 1 回目に来た向き
        first = [-1] * (N * K)
        now = [0]  # K 歩目が終わった頂点
        turn = 0
        while now:
            turn += 1
            # 1 歩目
            vs, ps = [], []
            for v in now:
                for u in graph[v]:
                    vs.append(u)
                    ps.append(v)
            for j in range(1, K):
                new_vs, new_ps = [], []
                base = j * N
                for i in range(len(vs)):
                    v, p = vs[i], ps[i]
                    f = first[base + v]
                    if f == -1:
                        first[base + v] = p
                        for u in graph[v]:
                            if u != p:
                                new_vs.append(u)
                                new_ps.append(v)
                    elif f >= 0 and f != p:
                        first[base + v] = -2
                        new_vs.append(f)
                        new_ps.append(v)
                vs, ps = new_vs, new_ps
            now = []
            for v in vs:
                if ans[v] < 0:
                    ans[v] = turn
                    now.append(v)
        out.append(" ".join(map(str, ans[1:])))
    print("\n".join(out))


main()
