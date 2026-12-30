from itertools import groupby

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
rank = {b: i for i, b in enumerate(sorted(set(B), reverse=True), 1)}  # 大きい順

tree = [0] * (len(rank) + 1)
ans = 0
for _, group in groupby(sorted(zip(A, B)), key=lambda x: x[0]):
    group = [rank[b] for _, b in group]
    for x in group:  # 先に全部入れる
        while x < len(tree):
            tree[x] += 1
            x += x & -x
    for x in group:  # B が同じか大きいものを数える
        while x > 0:
            ans += tree[x]
            x -= x & -x
print(ans)
