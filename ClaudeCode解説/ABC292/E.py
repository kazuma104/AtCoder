import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
    ans = -M
    for s in range(N):
        seen = [False] * N
        seen[s] = True
        queue = [s]
        for v in queue:
            for u in graph[v]:
                if not seen[u]:
                    seen[u] = True
                    queue.append(u)
        ans += len(queue) - 1
    print(ans)


main()
