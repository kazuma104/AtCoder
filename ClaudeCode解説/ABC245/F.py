import sys
input = sys.stdin.readline

N, M = map(int, input().split())
back = [[] for _ in range(N + 1)]  # 逆向きの辺
out = [0] * (N + 1)  # 出ていく辺の数
for _ in range(M):
    u, v = map(int, input().split())
    back[v].append(u)
    out[u] += 1
removed = [v for v in range(1, N + 1) if out[v] == 0]
for v in removed:
    for u in back[v]:
        out[u] -= 1
        if out[u] == 0:
            removed.append(u)
print(N - len(removed))
