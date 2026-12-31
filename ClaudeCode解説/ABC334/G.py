import sys


def main():
    input = sys.stdin.readline
    H, W = map(int, input().split())
    w = W + 1  # 右と下を赤いマスで囲んで 1 列にする
    grid = []
    for _ in range(H):
        grid += [c == "#" for c in input().strip()] + [False]
    grid += [False] * w
    n = len(grid)
    step = (1, -1, w, -w)
    order = [0] * n  # 0 は、まだ訪れていないこと
    low = [0] * n
    parent = [-1] * n
    index = bytearray(n)  # 次に調べる方向
    time = 0
    green = total = c = 0
    parts = [0] * n  # 取り除いたときに、上と切れる子の個数
    for s in range(n):
        if not grid[s]:
            continue
        green += 1
        if order[s]:
            continue
        c += 1
        time += 1
        order[s] = low[s] = time
        v = s
        while v >= 0:
            if index[v] < 4:
                u = v + step[index[v]]
                index[v] += 1
                if grid[u]:
                    if not order[u]:
                        time += 1
                        order[u] = low[u] = time
                        parent[u] = v
                        v = u
                    elif u != parent[v] and order[u] < low[v]:
                        low[v] = order[u]
            else:
                p = parent[v]
                if p >= 0:
                    if low[v] < low[p]:
                        low[p] = low[v]
                    if low[v] >= order[p]:
                        parts[p] += 1
                v = p
    for v in range(n):
        if grid[v]:
            total += c - 1 + parts[v] + (1 if parent[v] >= 0 else 0)
    MOD = 998244353
    print(total * pow(green, MOD - 2, MOD) % MOD)


main()
