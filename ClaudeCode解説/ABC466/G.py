from math import comb


def main():
    MOD = 998244353
    N, M = map(int, input().split())
    INF = 1 << 60
    # D[i][j] = P_j - P_i の、分かっている最小
    D = [[-INF] * (N + 1) for _ in range(N + 1)]
    for i in range(N + 1):
        D[i][i] = 0
        if i < N:
            D[i][i + 1] = 1
    group = list(range(N + 1))
    for _ in range(M):
        l, r, s = map(int, input().split())
        D[l - 1][r] = max(D[l - 1][r], s)
        D[r][l - 1] = max(D[r][l - 1], -s)
        a, b = group[l - 1], group[r]
        group = [min(a, b) if g == a or g == b else g for g in group]
    for k in range(N + 1):
        for i in range(N + 1):
            for j in range(N + 1):
                D[i][j] = max(D[i][j], D[i][k] + D[k][j])
    if any(D[i][i] > 0 for i in range(N + 1)):
        print(0)
        return
    for i in range(N):
        if not any(group[a] == group[b] for a in range(i + 1) for b in range(i + 1, N + 1)):
            print("Infinity")
            return
    # グループの番号は、一番小さい番号。場所は、その点の P で表す
    heads = [g for g in range(N + 1) if group[g] == g and group.count(g) > 1]
    points = [i for i in range(N + 1) if group.count(group[i]) > 1]
    H = len(heads)

    def finish(place):  # 2 つ以上のグループの場所が、全部決まったとき
        result = 1
        for a, b in zip(points, points[1:]):
            g = place[group[b]] + D[group[b]][b] - place[group[a]] - D[group[a]][a]
            result *= comb(g - 1, b - a - 1)
        return result

    def critical(k, x):  # グループ k の場所の区切り（グループ x の場所からの差）
        e = heads[k]
        result = {D[x][e], -D[e][x]}
        for f in heads[k + 1:]:
            result |= {D[x][f] - D[e][f], D[f][e] - D[f][x]}
        return result

    def solve(k, place):
        if k == H:
            return finish(place)
        c = heads[k]
        low = max(t + D[x][c] for x, t in place.items())
        high = min(t - D[c][x] for x, t in place.items())
        cuts = {low, high + 1}
        for x, t in place.items():
            for w in critical(k, x):
                cuts |= {t + w, t + w + 1}
            for e in range(k + 1, H):  # 後のグループの区切りが入れかわる場所
                for v in critical(e, x):
                    for w in critical(e, c):
                        cuts |= {t + v - w, t + v - w + 1}
        cuts = sorted(x for x in cuts if low <= x <= high + 1)
        total = 0
        for l, r in zip(cuts, cuts[1:]):
            n = r - l
            values = [solve(k + 1, {**place, c: l + i}) for i in range(min(n, 10))]
            if n <= 10:
                total += sum(values)
                continue
            for j in range(10):
                total += values[0] * comb(n, j + 1)
                values = [b - a for a, b in zip(values, values[1:])]
        return total

    print(solve(1, {0: 0}) % MOD)


main()
