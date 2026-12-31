import sys
sys.setrecursionlimit(10000)


def solve(H, W, a, b):
    # (1,1) から (a,b) までの道を返す
    if H == 2:
        path = []
        for j in range(1, b):
            path += [(1, j), (2, j)]
        path += [(3 - a, j) for j in range(b, W + 1)]
        path += [(a, j) for j in range(W, b - 1, -1)]
        return path
    if W == 2 or b == 1 or (a, b) == (H, 2):
        return [(i, j) for j, i in solve(W, H, b, a)]  # 縦と横を入れ替える
    path = [(i, 1) for i in range(1, H + 1)]
    # 残りは、上下を逆にした H×(W-1)
    for i, j in solve(H, W - 1, H + 1 - a, b - 1):
        path.append((H + 1 - i, j + 1))
    return path


H, W, a, b = map(int, input().split())
for i, j in solve(H, W, a, b):
    print(i, j)
