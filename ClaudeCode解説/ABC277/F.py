import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    ranges = []
    graph = [[] for _ in range(W)]
    indegree = [0] * W
    for i in range(H):
        row = data[2 + i * W:2 + (i + 1) * W]
        items = sorted((a, j) for j, a in enumerate(row) if a > 0)
        if not items:
            continue
        ranges.append((items[0][0], items[-1][0]))
        before = -1  # 1 つ前の区切り
        last = items[0][0]
        group = []
        for a, j in items:
            if a != last:
                # 新しい区切りの頂点を作る
                v = len(graph)
                graph.append([])
                indegree.append(len(group))
                for c in group:
                    graph[c].append(v)
                before = v
                group = []
                last = a
            if before >= 0:
                graph[before].append(j)
                indegree[j] += 1
            group.append(j)

    ranges.sort()
    for (_, big), (small, _) in zip(ranges, ranges[1:]):
        if big > small:
            print("No")
            return
    # 輪がなければ、全部の頂点を取り出せる
    queue = [v for v in range(len(graph)) if indegree[v] == 0]
    for v in queue:
        for u in graph[v]:
            indegree[u] -= 1
            if indegree[u] == 0:
                queue.append(u)
    print("Yes" if len(queue) == len(graph) else "No")


main()
