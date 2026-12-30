import sys


def main():
    H, W = map(int, input().split())
    w = W + 2
    grid = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    size = len(grid)
    # まわりの壁は「黒」にして、塗られないようにする（最後に数えない）
    black = [c == "#" for c in grid]
    count = [0] * size
    now = []
    for i in range(1, H + 1):
        for v in range(i * w + 1, i * w + 1 + W):
            if black[v]:
                now.append(v)
    ans = 0
    while now:
        ans += len(now)
        check = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w):
                if not black[u]:
                    count[u] += 1
                    check.append(u)
        now = []
        for u in check:
            if count[u] == 1:
                black[u] = True
                now.append(u)
    print(ans)


main()
