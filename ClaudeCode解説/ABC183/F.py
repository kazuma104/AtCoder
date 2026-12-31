import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
C = list(map(int, input().split()))
parent = list(range(N))
count = [{c: 1} for c in C]  # 集団ごとの、クラス → 人数


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        a, b = find(a - 1), find(b - 1)
        if a == b:
            continue
        if len(count[a]) < len(count[b]):
            a, b = b, a
        for c, n in count[b].items():  # 小さい方を大きい方へ
            count[a][c] = count[a].get(c, 0) + n
        count[b] = None
        parent[b] = a
    else:
        print(count[find(a - 1)].get(b, 0))
