import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for u, v in zip(data[2::2], data[3::2]):
        graph[u].append(v)
        graph[v].append(u)
    if N % 2 == 1:
        print("Aoki" if M % 2 == 1 else "Takahashi")
        return
    color = [-1] * (N + 1)
    single = both_odd = odd = 0
    for s in range(1, N + 1):
        if color[s] >= 0:
            continue
        color[s] = 0
        group = [s]
        for v in group:
            for u in graph[v]:
                if color[u] < 0:
                    color[u] = 1 - color[v]
                    group.append(u)
        if len(group) == 1:
            single += 1
        elif len(group) % 2 == 1:
            odd += 1
        elif sum(color[v] for v in group) % 2 == 1:
            both_odd += 1
    if odd == 0:
        first = (M + both_odd + single // 2) % 2 == 1
    elif odd <= 2:
        first = True
    else:
        first = M % 2 == 1
    print("Aoki" if first else "Takahashi")


main()
