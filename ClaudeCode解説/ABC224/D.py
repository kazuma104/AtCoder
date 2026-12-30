def main():
    M = int(input())
    graph = [[] for _ in range(9)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    P = list(map(int, input().split()))

    start = ["9"] * 9
    for j, p in enumerate(P, 1):
        start[p - 1] = str(j)
    start = "".join(start)
    goal = "123456789"
    dist = {start: 0}
    queue = [start]
    for state in queue:
        if state == goal:
            break
        d = dist[state] + 1
        empty = state.index("9")
        for v in graph[empty]:
            piece = state[v]
            new = state.replace("9", "0").replace(piece, "9").replace("0", piece)
            if new not in dist:
                dist[new] = d
                queue.append(new)
    print(dist.get(goal, -1))


main()
