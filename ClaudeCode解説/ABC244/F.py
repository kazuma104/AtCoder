import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # 状態の番号は 集合 * N + 今の頂点
    seen = bytearray((1 << N) * N)
    answer = [-1] * (1 << N)
    answer[0] = 0
    now = []
    for v in range(N):
        seen[(1 << v) * N + v] = 1
        now.append((1 << v) * N + v)
    length = 0
    while now:
        length += 1
        following = []
        for state in now:
            s, v = divmod(state, N)
            if answer[s] < 0:
                answer[s] = length
            for w in graph[v]:
                to = (s ^ (1 << w)) * N + w
                if not seen[to]:
                    seen[to] = 1
                    following.append(to)
        now = following
    print(sum(answer))


main()
