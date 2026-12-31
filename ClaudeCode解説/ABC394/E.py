def main():
    N = int(input())
    C = [input() for _ in range(N)]
    inside = [[] for _ in range(N)]  # inside[i] = (p, 文字)、辺 p → i
    after = [{} for _ in range(N)]  # after[j][文字] = 行ける頂点の集合（ビット）
    for i in range(N):
        for j in range(N):
            c = C[i][j]
            if c != "-":
                inside[j].append((i, c))
                after[i][c] = after[i].get(c, 0) | 1 << j
    dist = [[-1] * N for _ in range(N)]
    rest = [(1 << N) - 1] * N  # rest[p] = まだ見つかっていない q の集合
    queue = []
    for i in range(N):
        dist[i][i] = 0
        rest[i] ^= 1 << i
        queue.append((i, i))
    for i in range(N):
        for j in range(N):
            if i != j and C[i][j] != "-":
                dist[i][j] = 1
                rest[i] ^= 1 << j
                queue.append((i, j))
    for i, j in queue:
        d = dist[i][j] + 2
        out = after[j]
        for p, c in inside[i]:
            new = out.get(c, 0) & rest[p]
            if new:
                rest[p] ^= new
                while new:
                    low = new & -new
                    new ^= low
                    q = low.bit_length() - 1
                    dist[p][q] = d
                    queue.append((p, q))
    for row in dist:
        print(*row)


main()
