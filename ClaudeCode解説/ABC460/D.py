import sys


def main():
    data = sys.stdin.buffer.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 1
    grid = b" " * (w + 1) + b" ".join(data[2:]) + b" " * (w + 1)
    size = len(grid)
    around = (-w - 1, -w, -w + 1, -1, 1, w - 1, w, w + 1)
    distance = [-1] * size
    queue = []
    for v in range(size):
        if grid[v] == 32:
            distance[v] = 0  # 壁
        elif grid[v] == 46:
            for d in around:
                if grid[v + d] == 35:
                    distance[v] = 0
                    queue.append(v)
                    break
    for v in queue:
        for d in around:
            u = v + d
            if distance[u] < 0:
                distance[u] = distance[v] + 1
                queue.append(u)
    for i in range(H):
        p = (i + 1) * w + 1
        print("".join(["#" if distance[v] > 0 and distance[v] & 1 else "." for v in range(p, p + W)]))


main()
