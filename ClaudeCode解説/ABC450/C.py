import sys


def main():
    data = sys.stdin.buffer.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 1
    # 上下と右に黒い枠を付けて、1 列に並べる
    grid = bytearray(b"#" * w + b"".join([row + b"#" for row in data[2:]]) + b"#" * w)

    def paint(v):
        grid[v] = 35
        stack = [v]
        while stack:
            v = stack.pop()
            for u in (v - 1, v + 1, v - w, v + w):
                if grid[u] == 46:
                    grid[u] = 35
                    stack.append(u)

    for i in range(1, H + 1):
        for j in range(W) if i in (1, H) else (0, W - 1):
            if grid[i * w + j] == 46:
                paint(i * w + j)
    ans = 0
    for v in range(w, (H + 1) * w):
        if grid[v] == 46:
            paint(v)
            ans += 1
    print(ans)


main()
