import sys


def main():
    data = sys.stdin.read().split()
    H, W, K = int(data[0]), int(data[1]), int(data[2])
    S = data[3:]
    rows = [i for i in range(H) if "#" not in S[i]]
    bad = [False] * W
    for s in S:
        j = s.find("#")
        while j >= 0:
            bad[j] = True
            j = s.find("#", j + 1)
    columns = [j for j in range(W) if not bad[j]]
    w = W + 1
    # まわりを # で囲んで、1 列に並べる
    grid = "#" * (w + 1) + "#".join(S) + "#" * (w + 1)
    distance = [-1] * len(grid)
    queue = []
    for i in rows:
        for j in columns:
            v = (i + 1) * w + 1 + j
            distance[v] = 0
            queue.append(v)
    for v in queue:
        d = distance[v] + 1
        if d > K:
            break
        for u in (v - w, v - 1, v + 1, v + w):
            if distance[u] < 0 and grid[u] == ".":
                distance[u] = d
                queue.append(u)
    print(len(queue))


main()
