import sys
sys.setrecursionlimit(10000)

N = int(input())
S = [input() for _ in range(N)]
reach = []
for s in S:
    mask = 0
    for j, t in enumerate(S):
        if s[1] == t[0]:
            mask |= 1 << j
    reach.append(mask)
for k in range(N):
    for i in range(N):
        if reach[i] >> k & 1:
            reach[i] |= reach[k]
# 行き来できるもののうち、番号が一番小さいものを代表にする
leaders = []
for i in range(N):
    if not any(reach[i] >> j & 1 and reach[j] >> i & 1 for j in range(i)):
        leaders.append(i)
all_leaders = sum(1 << i for i in leaders)
partner = [-1] * N  # 右側の頂点の相手


def match(v):
    global rest
    while True:
        can = reach[v] & rest & ~(1 << v)
        if can == 0:
            return False
        low = can & -can
        rest ^= low
        u = low.bit_length() - 1
        if partner[u] < 0 or match(partner[u]):
            partner[u] = v
            return True


matching = 0
for v in leaders:
    rest = all_leaders
    if match(v):
        matching += 1
print(len(leaders) - matching)
