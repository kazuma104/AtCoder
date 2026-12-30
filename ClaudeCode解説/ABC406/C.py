from itertools import groupby

N = int(input())
P = list(map(int, input().split()))
up = [a < b for a, b in zip(P, P[1:])]
runs = [(key, len(list(group))) for key, group in groupby(up)]
ans = 0
for i in range(1, len(runs) - 1):
    if not runs[i][0]:  # 下がるかたまり
        ans += runs[i - 1][1] * runs[i + 1][1]
print(ans)
