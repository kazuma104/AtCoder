import sys


def main():
    data = sys.stdin.buffer.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 1
    grid = b"#" * w + b"".join([row + b"#" for row in data[2:]]) + b"#" * w
    start, goal = grid.index(b"S"), grid.index(b"G")
    move = (-w, w, -1, 1)
    # before[4 * マス + 向き] = 直前の状態の向き（-1 はまだ、4 は出発点）
    before = [-1] * (4 * len(grid))
    queue = []
    for d in range(4):
        v = start + move[d]
        if grid[v] != 35:
            before[4 * v + d] = 4
            queue.append(4 * v + d)
    for s in queue:
        v, d = s >> 2, s & 3
        if v == goal:
            ans = []
            while d != 4:
                ans.append("UDLR"[d])
                d, v = before[4 * v + d], v - move[d]
            print("Yes")
            print("".join(reversed(ans)))
            return
        c = grid[v]
        for e in range(4):
            if (c == 111 and e != d) or (c == 120 and e == d):
                continue
            u = v + move[e]
            if grid[u] != 35 and before[4 * u + e] < 0:
                before[4 * u + e] = d
                queue.append(4 * u + e)
    print("No")


main()
