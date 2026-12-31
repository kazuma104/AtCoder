def main():
    H, W = map(int, input().split())
    w = W + 2
    S = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    start, goal = S.index("S"), S.index("G")
    # 0 なら次は縦、1 なら次は横
    free = [[c != "#" for c in S] for _ in range(2)]
    free[0][start] = free[1][start] = False
    now = [[start], [start]]
    steps = 0
    while now[0] or now[1]:
        steps += 1
        after = [[], []]
        for way, d in ((0, w), (1, 1)):
            can = free[1 - way]
            out = after[1 - way]
            for v in now[way]:
                for u in (v - d, v + d):
                    if can[u]:
                        can[u] = False
                        out.append(u)
        if not (free[0][goal] and free[1][goal]):
            print(steps)
            return
        now = after
    print(-1)


main()
