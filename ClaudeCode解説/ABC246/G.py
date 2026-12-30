import sys
input = sys.stdin.readline


def main():
    N = int(input())
    A = [0, 0] + list(map(int, input().split()))
    graph = [[] for _ in range(N + 1)]
    for _ in range(N - 1):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for to in graph[v]:
            if to != parent[v]:
                parent[to] = v
                order.append(to)
    order.reverse()  # 葉から根へ

    def takahashi_wins(x):
        total = [0] * (N + 1)  # 子の need の合計
        for v in order:
            need = total[v] - 1 if total[v] > 0 else 0
            if A[v] >= x:
                need += 1
            total[parent[v]] += need
        return total[0] > 0  # 根の need

    values = [0] + sorted(set(A[2:]))
    ok, ng = 0, len(values)
    while ng - ok > 1:
        middle = (ok + ng) // 2
        if takahashi_wins(values[middle]):
            ok = middle
        else:
            ng = middle
    print(values[ok])


main()
