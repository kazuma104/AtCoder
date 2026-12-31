import sys


def main():
    data = sys.stdin.buffer.read().split()
    p = 1
    out = []
    for _ in range(int(data[0])):
        N, M = int(data[p]), int(data[p + 1])
        p += 2
        near = [[v] for v in range(N)]  # とどまる場合も入れる
        for i in range(p, p + 2 * M, 2):
            u, v = int(data[i]) - 1, int(data[i + 1]) - 1
            near[u].append(v)
            near[v].append(u)
        p += 2 * M
        W = int(data[p])
        S = data[p + 1:p + 1 + N]
        p += 1 + N
        # 頂点の番号は (都市) * W + (曜日)
        degree = [0] * (N * W)
        alive = 0
        stack = []
        for v in range(N):
            row = S[v]
            for w in range(W):
                if row[w] == 111:
                    alive += 1
                    t = w + 1 if w + 1 < W else 0
                    d = 0
                    for u in near[v]:
                        if S[u][t] == 111:
                            d += 1
                    degree[v * W + w] = d
                    if d == 0:
                        stack.append(v * W + w)
        while stack:
            x = stack.pop()
            alive -= 1
            v, w = x // W, x % W
            t = w - 1 if w > 0 else W - 1
            for u in near[v]:
                if S[u][t] == 111:
                    y = u * W + t
                    degree[y] -= 1
                    if degree[y] == 0:
                        stack.append(y)
        out.append("Yes" if alive > 0 else "No")
    print("\n".join(out))


main()
