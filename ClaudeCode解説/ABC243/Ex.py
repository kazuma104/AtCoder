def main():
    H, W = map(int, input().split())
    MOD = 998244353
    C = [input() for _ in range(H)]

    def find(ch):
        for i in range(H):
            for j in range(W):
                if C[i][j] == ch:
                    return i, j

    # 向きをそろえる：S は左上側、G は右下側。
    # まっすぐな道が端にあるときは、左端か下端に来るようにする
    if find("S")[0] > find("G")[0]:
        C = C[::-1]
    if find("S")[1] > find("G")[1]:
        C = [row[::-1] for row in C]
    sx, sy = find("S")
    gx, gy = find("G")
    if sy == gy == W - 1:
        C = [row[::-1] for row in C]
    if sx == gx == 0:
        C = C[::-1]
    sx, sy = find("S")
    gx, gy = find("G")

    # 道 P：S から下へ進み、右へ曲がって G へ
    path = [(x, sy) for x in range(sx, gx + 1)] + [(gx, y) for y in range(sy + 1, gy + 1)]
    on_path = set(path)

    def upper(x, y):  # P の右上側か
        if sx == gx:
            return x < gx
        if sy == gy:
            return y > sy
        return x < gx and y > sy

    def edge(x, y):
        return x in (0, H - 1) or y in (0, W - 1)

    # 状態の番号は (マスの番号) * 2 + 偶奇
    V = 2 * H * W
    graph = [[] for _ in range(V)]
    border = [False] * V
    outside = [[], []]
    for x in range(H):
        for y in range(W):
            if C[x][y] != ".":
                continue
            v = (x * W + y) * 2
            if edge(x, y):
                border[v] = border[v + 1] = True
                outside[0].append(v)
                outside[1].append(v + 1)
            for a in range(max(0, x - 1), min(H, x + 2)):
                for b in range(max(0, y - 1), min(W, y + 2)):
                    if (a, b) == (x, y) or C[a][b] != ".":
                        continue
                    p, q = (x, y) in on_path, (a, b) in on_path
                    flip = int((p and not q and upper(a, b)) or (q and not p and upper(x, y)))
                    if not flip and edge(x, y) and edge(a, b):
                        continue  # 外側を通る方で数える
                    to = (a * W + b) * 2
                    graph[v].append(to + flip)
                    graph[v + 1].append(to + 1 - flip)

    best = 10**9
    ways = 0
    removed = [False] * V
    for x, y in path[1:-1]:
        if C[x][y] != ".":
            continue
        start = (x * W + y) * 2
        goal = start + 1
        dist = [-1] * V
        count = [0] * V
        dist[start] = 0
        count[start] = 1
        now = [start]
        d = 0
        used = [False, False]  # 外側をもう通ったか
        while now and d < best and dist[goal] < 0:
            d += 1
            following = []
            for v in now:
                c = count[v]
                for to in graph[v]:
                    if dist[to] < 0 and not removed[to]:
                        dist[to] = d
                        following.append(to)
                    if dist[to] == d:
                        count[to] = (count[to] + c) % MOD
            for k in (0, 1):
                if used[k]:
                    continue
                total = 0
                for v in now:
                    if border[v] and v & 1 == k:
                        total += count[v]
                        used[k] = True
                if used[k]:
                    for to in outside[k]:
                        if dist[to] < 0 and not removed[to]:
                            dist[to] = d
                            following.append(to)
                        if dist[to] == d:
                            count[to] = (count[to] + total) % MOD
            now = following
        if dist[goal] > 0:
            if dist[goal] < best:
                best = dist[goal]
                ways = 0
            if dist[goal] == best:
                ways += count[goal]
        removed[start] = removed[goal] = True

    if best == 10**9:
        print("No")
    else:
        print("Yes")
        print(best, ways * pow(2, MOD - 2, MOD) % MOD)


main()
