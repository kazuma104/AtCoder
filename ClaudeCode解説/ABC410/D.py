import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N)]
    for a, b, w in zip(data[2::3], data[3::3], data[4::3]):
        graph[a - 1].append((b - 1, w))
    seen = [False] * (N * 1024)  # 場所の番号 = 頂点 * 1024 + XOR
    seen[0] = True
    queue = [0]
    for s in queue:
        x = s % 1024
        for u, w in graph[s // 1024]:
            t = u * 1024 + (x ^ w)
            if not seen[t]:
                seen[t] = True
                queue.append(t)
    for x in range(1024):
        if seen[(N - 1) * 1024 + x]:
            print(x)
            return
    print(-1)


main()
