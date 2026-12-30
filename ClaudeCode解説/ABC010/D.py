from collections import deque

N, G, E = map(int, input().split())
marked = list(map(int, input().split())) if G > 0 else []

T = N  # 追加したゴール
cap = [[0] * (N + 1) for _ in range(N + 1)]  # 残りの容量
for p in marked:
    cap[p][T] = 1

edges = []
while len(edges) < E:
    line = input().split()
    if line:  # G = 0 のときの空行を飛ばす
        edges.append(tuple(map(int, line)))
for a, b in edges:
    cap[a][b] = cap[b][a] = 1


def send_one():
    # 0 から T への道を1本探して流す。なければ False
    prev = [-1] * (N + 1)
    prev[0] = 0
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for u in range(N + 1):
            if prev[u] == -1 and cap[v][u] > 0:
                prev[u] = v
                queue.append(u)
    if prev[T] == -1:
        return False
    v = T
    while v != 0:
        cap[prev[v]][v] -= 1
        cap[v][prev[v]] += 1  # 取り消せるように逆向きを増やす
        v = prev[v]
    return True


ans = 0
while send_one():
    ans += 1
print(ans)
