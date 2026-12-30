def main():
    N, M = map(int, input().split())
    win = [[0] * N for _ in range(N)]  # 終わった試合
    for _ in range(M):
        w, l = map(int, input().split())
        win[w - 1][l - 1] = 1

    def possible(p):
        count = [sum(row) for row in win]
        limit = N - 1 - sum(win[i][p] for i in range(N)) - 1
        free = [[0] * N for _ in range(N)]  # 仮の結果（変えてよい試合）
        for i in range(N):
            for j in range(i):
                if i != p and j != p and not win[i][j] and not win[j][i]:
                    a, b = (i, j) if count[i] <= count[j] else (j, i)
                    free[a][b] = 1
                    count[a] += 1
        for i in range(N):
            while i != p and count[i] > limit:
                # 余裕のある人を探す
                before = [-1] * N
                before[i] = i
                queue = [i]
                goal = -1
                for v in queue:
                    if count[v] < limit:
                        goal = v
                        break
                    for to in range(N):
                        if free[v][to] and before[to] < 0:
                            before[to] = v
                            queue.append(to)
                if goal < 0:
                    return False
                count[i] -= 1
                count[goal] += 1
                v = goal
                while v != i:  # 道の試合の結果を入れかえる
                    u = before[v]
                    free[u][v] = 0
                    free[v][u] = 1
                    v = u
        return True

    print(*[p + 1 for p in range(N) if possible(p)])


main()
