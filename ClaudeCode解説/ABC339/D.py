def main():
    N = int(input())
    S = "".join(input() for _ in range(N))
    size = N * N
    go = []  # go[方向][マス] = 行き先
    for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        table = []
        for i in range(N):
            for j in range(N):
                a, b = i + di, j + dj
                if 0 <= a < N and 0 <= b < N and S[a * N + b] != "#":
                    table.append(a * N + b)
                else:
                    table.append(i * N + j)
        go.append(table)
    p = S.index("P")
    q = S.index("P", p + 1)
    seen = bytearray(size * size)
    seen[p * size + q] = 1
    now = [p * size + q]
    step = 0
    while now:
        step += 1
        nxt = []
        for s in now:
            p, q = divmod(s, size)
            for table in go:
                a, b = table[p], table[q]
                if a == b:
                    print(step)
                    return
                t = a * size + b
                if not seen[t]:
                    seen[t] = 1
                    nxt.append(t)
        now = nxt
    print(-1)


main()
