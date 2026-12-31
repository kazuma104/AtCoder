from itertools import groupby

groups = [(int(c), len(list(g))) for c, g in groupby(input())]
ans = 0
for (a, x), (b, y) in zip(groups, groups[1:]):
    if a + 1 == b:
        ans += min(x, y)
print(ans)
