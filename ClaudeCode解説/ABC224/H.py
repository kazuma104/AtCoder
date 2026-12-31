import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    L, R = data[0], data[1]
    A = data[2:2 + L]
    B = data[2 + L:2 + L + R]
    C = [data[2 + L + R + i * R:2 + L + R + (i + 1) * R] for i in range(L)]
    flow = [[0] * R for _ in range(L)]
    INF = 10**9
    # ポテンシャル：費用 -C が、どの辺でも 0 以上になるように決める
    left = [0] * L
    right = [min(-C[i][j] for i in range(L)) for j in range(R)]
    goal = min(right)
    ans = 0
    while True:
        dist_l = [0 if A[i] > 0 else INF for i in range(L)]
        # 出発点から左への費用 0 を、ポテンシャルで直す
        dist_l = [d - left[i] if d == 0 else INF for i, d in enumerate(dist_l)]
        dist_r = [INF] * R
        by_l = [-1] * L  # 1 つ前の頂点
        by_r = [-1] * R
        done_l = [False] * L
        done_r = [False] * R
        while True:
            # まだ決まっていない中で、一番近い頂点
            best, v, side = INF, -1, 0
            for i in range(L):
                if not done_l[i] and dist_l[i] < best:
                    best, v, side = dist_l[i], i, 0
            for j in range(R):
                if not done_r[j] and dist_r[j] < best:
                    best, v, side = dist_r[j], j, 1
            if v < 0:
                break
            if side == 0:
                done_l[v] = True
                base = best + left[v]
                for j in range(R):
                    d = base - C[v][j] - right[j]
                    if d < dist_r[j]:
                        dist_r[j] = d
                        by_r[j] = v
            else:
                done_r[v] = True
                base = best + right[v]
                for i in range(L):
                    if flow[i][v] > 0:  # 流したものを戻す
                        d = base + C[i][v] - left[i]
                        if d < dist_l[i]:
                            dist_l[i] = d
                            by_l[i] = v
        # 本当の費用に直す
        for i in range(L):
            left[i] = min(INF, dist_l[i] + left[i])
        for j in range(R):
            right[j] = min(INF, dist_r[j] + right[j])
        goal, last = min((right[j], j) if B[j] > 0 else (INF, j) for j in range(R))
        if goal >= 0:  # もう利益が出ない
            break
        # 道に沿って、流せる量を調べる
        path = []
        amount = B[last]
        j = last
        while True:
            i = by_r[j]
            path.append((i, j, 1))
            if by_l[i] < 0:
                amount = min(amount, A[i])
                break
            j = by_l[i]
            path.append((i, j, -1))
            amount = min(amount, flow[i][j])
        A[i] -= amount
        B[last] -= amount
        for i, j, sign in path:
            flow[i][j] += sign * amount
        ans -= goal * amount
    print(ans)


main()
