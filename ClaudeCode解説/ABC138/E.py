from bisect import bisect_right

s = input()
t = input()
positions = {c: [] for c in set(s)}
for i, c in enumerate(s):
    positions[c].append(i)

if not set(t) <= set(s):
    print(-1)
else:
    loops = 0  # s を使い切った回数
    now = -1  # 今の s の中での位置
    for c in t:
        p = positions[c]
        k = bisect_right(p, now)
        if k == len(p):  # 次の繰り返しへ
            loops += 1
            k = 0
        now = p[k]
    print(loops * len(s) + now + 1)
