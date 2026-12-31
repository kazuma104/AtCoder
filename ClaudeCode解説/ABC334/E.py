import sys


def main():
    input = sys.stdin.readline
    H, W = map(int, input().split())
    w = W + 1  # 右と下を赤いマスで囲んで 1 列にする
    grid = []
    for _ in range(H):
        grid += [c == "#" for c in input().strip()] + [False]
    grid += [False] * w
    label = [0] * len(grid)
    c = 0
    for s in range(len(grid)):
        if grid[s] and not label[s]:
            c += 1
            label[s] = c
            stack = [s]
            while stack:
                v = stack.pop()
                for u in (v + 1, v - 1, v + w, v - w):
                    if grid[u] and not label[u]:
                        label[u] = c
                        stack.append(u)
    red = total = 0
    for i in range(H):
        for j in range(W):
            v = i * w + j
            if not grid[v]:
                near = {label[v + 1], label[v - 1], label[v + w], label[v - w]}
                near.discard(0)
                red += 1
                total += c - len(near) + 1
    MOD = 998244353
    print(total * pow(red, MOD - 2, MOD) % MOD)


main()
