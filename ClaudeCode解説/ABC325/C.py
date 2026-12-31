def main():
    H, W = map(int, input().split())
    S = [[False] * (W + 2)]  # まわりを空きマスで囲む
    for _ in range(H):
        S.append([False] + [c == "#" for c in input()] + [False])
    S.append([False] * (W + 2))
    count = 0
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            if S[i][j]:
                count += 1
                S[i][j] = False
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    for a in (x - 1, x, x + 1):
                        for b in (y - 1, y, y + 1):
                            if S[a][b]:
                                S[a][b] = False
                                stack.append((a, b))
    print(count)


main()
