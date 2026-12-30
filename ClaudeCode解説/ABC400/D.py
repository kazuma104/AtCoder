def main():
    H, W = map(int, input().split())
    w = W + 4  # まわりを 2 マスずつ広げておく
    S = [""] * H
    for i in range(H):
        S[i] = input()
    size = (H + 4) * w
    road = [False] * size
    seen = [True] * size  # まわりは、行けないので「見た」ことにする
    for i in range(H):
        for j in range(W):
            v = (i + 2) * w + j + 2
            road[v] = S[i][j] == "."
            seen[v] = False
    a, b, c, d = map(int, input().split())
    start, goal = (a + 1) * w + b + 1, (c + 1) * w + d + 1
    seen[start] = True
    now = [start]
    kicks = 0
    while True:
        for v in now:  # コスト 0 で行ける所を、後ろに加えていく
            for u in (v - 1, v + 1, v - w, v + w):
                if road[u] and not seen[u]:
                    seen[u] = True
                    now.append(u)
        if seen[goal]:
            print(kicks)
            return
        after = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w, v - 2, v + 2, v - 2 * w, v + 2 * w):
                if not seen[u]:
                    seen[u] = True
                    after.append(u)
        now = after
        kicks += 1


main()
